import streamlit as st
import requests
import os
from datetime import datetime, date, time, timedelta
from calendar import monthrange

# API Configuration
API_URL = os.getenv("API_URL", "http://localhost:8000")

# Page config
st.set_page_config(
    page_title="Task Manager",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Session state
if "token" not in st.session_state:
    st.session_state["token"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None
if "calendar_month" not in st.session_state:
    st.session_state["calendar_month"] = date.today().month
if "calendar_year" not in st.session_state:
    st.session_state["calendar_year"] = date.today().year
if "registration_success" not in st.session_state:
    st.session_state["registration_success"] = False
if "task_to_edit" not in st.session_state:
    st.session_state["task_to_edit"] = None

def get_headers():
    """Get authorization headers"""
    if st.session_state["token"]:
        return {"Authorization": f"Bearer {st.session_state['token']}"}
    return {}

# Custom CSS
st.markdown("""
    <style>
    /* Dark Theme */
    .stApp {
        background-color: #0e1117;
    }
    
    /* Header */
    .header {
        background: transparent;
        padding: 1.5rem;
        border-radius: 0;
        color: white;
        margin-bottom: 2rem;
        border-bottom: 2px solid #a78bfa;
    }
    
    .header h1 {
        margin: 0;
        font-size: 2rem;
        color: #e2e8f0;
    }
    
    .header p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        color: #cbd5e1;
    }
    
    /* Left column */
    .add-task-section {
        background: #1a1d29;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        border: 1px solid #2d3748;
        position: sticky;
        top: 1rem;
    }
    
    .add-task-section h2 {
        color: #a78bfa;
        margin-top: 0;
        font-size: 1.5rem;
        border-bottom: 2px solid #7c3aed;
        padding-bottom: 0.5rem;
    }
    
    /* Task Cards */
    .task-card {
        background: #1a1d29;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #3b82f6;
        box-shadow: 0 2px 8px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
        border: 1px solid #2d3748;
    }
    
    .task-card:hover {
        box-shadow: 0 4px 16px rgba(59,130,246,0.3);
        transform: translateY(-2px);
        border-left-color: #60a5fa;
    }
    
    .task-card.completed {
        border-left-color: #10b981;
        opacity: 0.7;
    }
    
    .task-title {
        color: #e2e8f0;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .task-description {
        color: #94a3b8;
        font-size: 0.9rem;
        margin-bottom: 0.75rem;
    }
    
    .task-meta {
        display: flex;
        gap: 1rem;
        font-size: 0.85rem;
        color: #64748b;
        margin-top: 0.75rem;
    }
    
    .task-time {
        color: #a78bfa;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #e2e8f0;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #374151;
    }
    
    /* Calendar */
    .calendar-header {
        font-size: 1.3rem;
        font-weight: 600;
        color: #e2e8f0;
        text-align: center;
        margin: 2rem 0 1rem 0;
    }
    
    /* Empty state */
    .empty-state {
        text-align: center;
        padding: 3rem;
        color: #64748b;
        background: #1a1d29;
        border-radius: 10px;
        border: 1px dashed #374151;
    }
    
    .empty-state h3 {
        color: #94a3b8;
    }
    
    /* Registration Success */
    .registration-success {
        text-align: center;
        padding: 4rem 2rem;
        background: #1a1d29;
        border-radius: 10px;
        border: 2px solid #059669;
    }
    
    .registration-success h1 {
        color: #6ee7b7;
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    
    .registration-success p {
        color: #cbd5e1;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    /* Buttons - Center emoji */
    .stButton>button {
        background: transparent;
        color: #e2e8f0;
        border: 1px solid #a78bfa;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
        display: flex;
        align-items: center;
        justify-content: center;
        min-height: 45px;
    }
    
    .stButton>button:hover {
        background: rgba(167, 139, 250, 0.1);
        border-color: #c4b5fd;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(167,139,250,0.3);
    }
    
    /* Form Submit Button */
    .stForm .stButton>button {
        background: #a78bfa;
        color: #0e1117;
        border: 1px solid #a78bfa;
    }
    
    .stForm .stButton>button:hover {
        background: #c4b5fd;
        border-color: #c4b5fd;
    }
    
    /* Input fields */
    .stTextInput>div>div>input,
    .stTextArea>div>div>textarea,
    .stDateInput>div>div>input,
    .stTimeInput>div>div>input {
        background-color: #0f1419;
        color: #e2e8f0;
        border: 1px solid #374151;
        border-radius: 8px;
    }
    
    /* Date picker styling */
    .stDateInput>div>div>div {
        background-color: #1a1d29 !important;
    }

    .stTimeInput>div>div>div {
        background-color: #1a1d29 !important;
    }

    /* Dropdown menus */
    [data-baseweb="select"] {
        background-color: #1a1d29 !important;
    }

    [data-baseweb="popover"] {
        background-color: #1a1d29 !important;
    }
    
    /* Hide password instructions */
    input[type="password"] ~ div[data-testid="InputInstructions"] {
        display: none !important;
    }
    
    input[type="password"] + div {
        display: none !important;
    }
    
    .stTextInput>div>div>input:focus,
    .stTextArea>div>div>textarea:focus {
        border-color: #a78bfa;
        box-shadow: 0 0 0 3px rgba(167,139,250,0.1);
    }
    
    /* Labels */
    label {
        color: #cbd5e1 !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background-color: transparent;
        border-bottom: 1px solid #374151;
        gap: 0;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #94a3b8;
        background-color: transparent;
        border: none;
        padding: 1rem 2rem;
        border-bottom: 2px solid transparent;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: transparent;
        color: #a78bfa;
        border-bottom: 2px solid #a78bfa;
    }
    
    /* Checkbox */
    .stCheckbox {
        color: #cbd5e1;
    }
    
    /* Success/Error messages */
    .stSuccess {
        background-color: #064e3b;
        color: #6ee7b7;
        border: 1px solid #059669;
    }
    
    .stError {
        background-color: #4c0519;
        color: #fca5a5;
        border: 1px solid #dc2626;
    }
    
    /* Form */
    .stForm {
        background-color: transparent;
        border: none;
    }
    
    /* Spinner */
    .stSpinner > div {
        border-top-color: #a78bfa !important;
    }
    
    /* Modal styling - Force dark theme */
    [data-testid="stModal"] {
        background-color: #0e1117 !important;
    }

    [data-testid="stModal"] > div {
        background-color: #1a1d29 !important;
        border: 1px solid #374151 !important;
        color: #e2e8f0 !important;
    }

    [data-testid="stModal"] h3 {
        color: #e2e8f0 !important;
    }

    [data-testid="stModal"] p {
        color: #cbd5e1 !important;
    }

    [data-testid="stModal"] label {
        color: #cbd5e1 !important;
    }

    [data-testid="stModal"] strong {
        color: #e2e8f0 !important;
    }

    /* Modal inputs */
    [data-testid="stModal"] input,
    [data-testid="stModal"] textarea {
        background-color: #0f1419 !important;
        color: #e2e8f0 !important;
        border: 1px solid #374151 !important;
    }

    /* Modal buttons in modal */
    [data-testid="stModal"] button {
        background-color: #1a1d29 !important;
        color: #e2e8f0 !important;
        border: 1px solid #a78bfa !important;
    }

    /* Date/Time picker popups */
    [role="dialog"] {
        background-color: #1a1d29 !important;
        color: #e2e8f0 !important;
    }

    [role="listbox"] {
        background-color: #1a1d29 !important;
    }

    [role="option"] {
        background-color: #1a1d29 !important;
        color: #e2e8f0 !important;
    }

    [role="option"]:hover {
        background-color: #2d3748 !important;
    }

    /* Calendar widget */
    [data-baseweb="calendar"] {
        background-color: #1a1d29 !important;
    }

    [data-baseweb="calendar"] button {
        color: #e2e8f0 !important;
    }

    /* Time picker dropdown */
    [data-baseweb="menu"] {
        background-color: #1a1d29 !important;
    }

    [data-baseweb="list-item"] {
        background-color: #1a1d29 !important;
        color: #e2e8f0 !important;
    }

    [data-baseweb="list-item"]:hover {
        background-color: #2d3748 !important;
    }

    /* Info messages in modal */
    [data-testid="stModal"] [data-testid="stMarkdown"] {
        color: #cbd5e1 !important;
    }

    /* Horizontal lines in modal */
    [data-testid="stModal"] hr {
        border-color: #374151 !important;
    }
    </style>
""", unsafe_allow_html=True)

def show_auth_page():
    """Authentication page"""
    st.markdown("""
        <div class="header">
            <h1>📝 Task Manager</h1>
            <p>Organize your tasks with deadlines</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        if st.session_state.get("registration_success", False):
            st.markdown("""
                <div class="registration-success">
                    <h1>✅ Account Created!</h1>
                    <p>Your account has been successfully created.</p>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button("Go to Login", use_container_width=True, type="primary"):
                st.session_state["registration_success"] = False
                st.rerun()
            
            return
        
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])
        
        with tab1:
            st.markdown("### Welcome Back!")
            
            username = st.text_input(
                "Username", 
                key="login_username", 
                placeholder="Enter your username",
                autocomplete="off"
            )
            password = st.text_input(
                "Password", 
                type="password", 
                key="login_password", 
                placeholder="Enter your password"
            )
            
            if st.button("Login", key="login_button", use_container_width=True):
                if not username or not password:
                    st.error("⚠️ Please fill in all fields")
                else:
                    with st.spinner("Logging in..."):
                        try:
                            response = requests.post(
                                f"{API_URL}/login",
                                data={"username": username, "password": password}
                            )
                            
                            if response.status_code == 200:
                                data = response.json()
                                st.session_state["token"] = data["access_token"]
                                st.session_state["username"] = username
                                st.rerun()
                            elif response.status_code == 429:
                                st.error("🚫 Too many login attempts. Please wait 15 minutes.")
                            else:
                                st.error("❌ Invalid username or password")
                        except Exception as e:
                            st.error(f"❌ Connection error: {str(e)}")
        
        with tab2:
            st.markdown("### Create Account")
            username = st.text_input(
                "Username", 
                key="reg_username", 
                placeholder="Choose a username",
                autocomplete="off"
            )
            email = st.text_input(
                "Email", 
                key="reg_email", 
                placeholder="your@email.com"
            )
            password = st.text_input(
                "Password", 
                type="password", 
                key="reg_password", 
                placeholder="Choose a strong password"
            )
            
            if st.button("Register", key="register_button", use_container_width=True):
                if not username or not email or not password:
                    st.error("⚠️ Please fill in all fields")
                elif len(password) < 4:
                    st.error("⚠️ Password must be at least 4 characters")
                else:
                    try:
                        response = requests.post(
                            f"{API_URL}/register",
                            json={
                                "username": username,
                                "email": email,
                                "password": password
                            }
                        )
                        
                        if response.status_code == 201:
                            st.session_state["registration_success"] = True
                            st.rerun()
                        elif response.status_code == 400:
                            st.error("❌ Username already exists")
                        elif response.status_code == 422:
                            error_detail = response.json().get("detail", [])
                            if error_detail:
                                st.error(f"❌ {error_detail[0].get('msg', 'Validation error')}")
                            else:
                                st.error("❌ Invalid input")
                        else:
                            st.error(f"❌ Registration failed")
                    except Exception as e:
                        st.error(f"❌ Connection error: {str(e)}")

@st.dialog("✏️ Edit Task")
def show_edit_task_modal(task):
    """Modal for editing a task"""
    
    st.markdown(f"### Edit: {task['title']}")
    
    with st.form("edit_task_form"):
        new_title = st.text_input("Title", value=task['title'])
        new_description = st.text_area("Description", value=task.get('description', ''))
        
        col1, col2 = st.columns(2)
        with col1:
            current_date = datetime.fromisoformat(task['due_date']).date() if task.get('due_date') else date.today()
            new_date = st.date_input("Due Date", value=current_date, min_value=date.today())
        
        with col2:
            current_time = None
            if task.get('due_time'):
                try:
                    time_str = task['due_time']
                    if 'T' in time_str:
                        current_time = datetime.fromisoformat(time_str).time()
                    else:
                        current_time = time.fromisoformat(time_str)
                except:
                    pass
            new_time = st.time_input("Due Time", value=current_time)
        
        submitted = st.form_submit_button("💾 Save Changes", use_container_width=True)
        
        if submitted:
            if not new_title:
                st.error("⚠️ Title is required!")
            else:
                try:
                    # Backend accepts only: title, description, completed, favorite
                    updates = {
                        "title": new_title,
                        "description": new_description or "",
                        "completed": task.get("completed", False),
                        "favorite": task.get("favorite", False),
                        "due_date": new_date.isoformat() if new_date else None,
                        "due_time": new_time.isoformat() if new_time else None
                    }
                    
                    response = requests.put(
                        f"{API_URL}/tasks/{task['id']}",
                        headers=get_headers(),
                        json=updates
                    )
                    
                    if response.status_code == 200:
                        st.success("✅ Task updated!")
                        st.session_state["task_to_edit"] = None
                        st.rerun()
                    else:
                        try:
                            error_msg = response.json().get("detail", "Unknown error")
                        except:
                            error_msg = f"Status code: {response.status_code}"
                        st.error(f"❌ Failed: {error_msg}")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

@st.dialog("📅 Tasks for this date")
def show_date_tasks_modal(selected_date, all_tasks):
    """Modal showing tasks for a specific date"""
    
    date_str = selected_date.isoformat()
    tasks_for_date = [t for t in all_tasks if t.get("due_date") == date_str]
    
    st.markdown(f"### {selected_date.strftime('%A, %B %d, %Y')}")
    
    if not tasks_for_date:
        st.info("📭 No tasks scheduled for this date")
    else:
        active = [t for t in tasks_for_date if not t.get("completed")]
        completed = [t for t in tasks_for_date if t.get("completed")]
        
        if active:
            st.markdown("**Active Tasks:**")
            for task in active:
                show_task_card_in_modal(task)
        
        if completed:
            st.markdown("**Completed:**")
            for task in completed:
                show_task_card_in_modal(task, is_completed=True)

def show_task_card_in_modal(task, is_completed=False):
    """Task card inside date modal (with edit button that closes modal)"""
    
    col1, col2, col3, col4 = st.columns([0.5, 4, 0.5, 0.5])
    
    with col1:
        checked = st.checkbox(
            "done",
            value=task.get("completed", False),
            key=f"modal_check_{task['id']}",
            label_visibility="collapsed"
        )
        
        if checked != task.get("completed"):
            update_task_field(task['id'], "completed", checked)
    
    with col2:
        title_style = "text-decoration: line-through; opacity: 0.6;" if is_completed else ""
        
        st.markdown(f"""
            <div class="task-title" style="{title_style}">
                {task['title']}
            </div>
        """, unsafe_allow_html=True)
        
        if task.get('description'):
            st.markdown(f"""
                <div class="task-description" style="{title_style}">
                    {task['description']}
                </div>
            """, unsafe_allow_html=True)
        
        if task.get('due_time'):
            try:
                time_str_raw = task['due_time']
                if 'T' in time_str_raw:
                    time_obj = datetime.fromisoformat(time_str_raw).time()
                else:
                    time_obj = time.fromisoformat(time_str_raw)
                time_str = time_obj.strftime('%I:%M %p')
                st.markdown(f'<div class="task-meta"><span class="task-time">⏰ {time_str}</span></div>', unsafe_allow_html=True)
            except:
                pass
    
    with col3:
        if st.button("✏️", key=f"modal_edit_{task['id']}", help="Edit"):
            st.session_state["task_to_edit"] = task
            st.rerun()
    
    with col4:
        if st.button("🗑️", key=f"modal_del_{task['id']}", help="Delete"):
            delete_task(task['id'])
    
    st.markdown("---")

def show_main_app():
    """Main application"""
    
    # Check if we need to open edit modal - do this FIRST
    if st.session_state.get("task_to_edit"):
        show_edit_task_modal(st.session_state["task_to_edit"])
        return
    
    col_h1, col_h2 = st.columns([4, 1])
    
    with col_h1:
        st.markdown(f"""
            <div class="header">
                <h1>📝 Task Manager</h1>
                <p>Welcome back, <strong>{st.session_state['username']}</strong>! Today is {datetime.now().strftime('%A, %B %d, %Y')}</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col_h2:
        st.write("")
        st.write("")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state["token"] = None
            st.session_state["username"] = None
            st.rerun()
    
    col_left, col_right = st.columns([1, 3])
    
    with col_left:
        st.markdown("""
            <div class="add-task-section">
                <h2>➕ Add New Task</h2>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("add_task_form", clear_on_submit=True):
            title = st.text_input("📌 Title *", placeholder="What needs to be done?")
            description = st.text_area("📝 Description", placeholder="Add more details (optional)", height=80)
            
            col_date, col_time = st.columns(2)
            with col_date:
                due_date = st.date_input(
                    "📅 Due Date", 
                    value=None, 
                    min_value=date.today(),
                    help="When should this be completed?"
                )
            with col_time:
                due_time = st.time_input("⏰ Due Time", value=None, help="At what time?")
            
            completed = st.checkbox("✅ Mark as completed")
            use_ai = st.checkbox("✨ Use AI to generate description (if empty)", value=False)
            
            submitted = st.form_submit_button("➕ Add Task", use_container_width=True)
            
            if submitted:
                if not title:
                    st.error("⚠️ Title is required!")
                elif due_date and due_time and due_date == date.today() and due_time < datetime.now().time():
                    st.error("⚠️ Cannot set a time in the past!")
                else:
                    # Use AI to generate description if requested and description is empty
                    final_description = description
                    if use_ai and not description:
                        with st.spinner("🤖 AI is generating description..."):
                            try:
                                response = requests.post(
                                    f"{API_URL}/ai/enhance-task",
                                    params={"title": title},
                                    headers=get_headers()
                                )
                                
                                if response.status_code == 200:
                                    data = response.json()
                                    final_description = data.get("enhanced_description", "")
                                    st.success("✅ AI generated description!")
                                else:
                                    st.warning("⚠️ AI unavailable, creating task without description")
                            except Exception as e:
                                st.warning(f"⚠️ AI service error, creating task without description")
                    
                    try:
                        task_data = {
                            "title": title,
                            "description": final_description or "",
                            "completed": completed,
                            "favorite": False,
                            "due_date": due_date.isoformat() if due_date else None,
                            "due_time": due_time.isoformat() if due_time else None,
                            "recurring": None
                        }
                        
                        response = requests.post(
                            f"{API_URL}/tasks",
                            headers=get_headers(),
                            json=task_data
                        )
                        
                        if response.status_code == 201:
                            st.success("✅ Task added!")
                            st.rerun()
                        elif response.status_code == 401:
                            st.error("🔒 Session expired. Please login again.")
                            st.session_state["token"] = None
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to add task")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
        
    with col_right:
        try:
            response = requests.get(f"{API_URL}/tasks", headers=get_headers())
            
            if response.status_code == 401:
                st.error("🔒 Session expired. Please login again.")
                st.session_state["token"] = None
                st.rerun()
                return
            
            all_tasks = response.json()
            
            today = date.today()
            today_str = today.isoformat()
            
            today_tasks = [t for t in all_tasks if t.get("due_date") == today_str]
            
            active_today = [t for t in today_tasks if not t.get("completed")]
            completed_today = [t for t in today_tasks if t.get("completed")]
            
            active_today_sorted = sorted(
                active_today,
                key=lambda t: t.get("due_time") or "23:59:59"
            )
            
            st.markdown('<div class="section-header">📅 Today\'s Tasks</div>', unsafe_allow_html=True)
            
            if not today_tasks:
                st.markdown("""
                    <div class="empty-state">
                        <h3>🎉 No tasks for today!</h3>
                        <p>Enjoy your free time or add a new task</p>
                    </div>
                """, unsafe_allow_html=True)
            else:
                if active_today_sorted:
                    for task in active_today_sorted:
                        show_task_card(task)
                
                if completed_today:
                    st.markdown("**✅ Completed Today:**")
                    for task in completed_today:
                        show_task_card(task, is_completed=True)
            
            st.markdown("---")
            show_calendar(all_tasks)
        
        except Exception as e:
            st.error(f"❌ Error loading tasks: {str(e)}")

def show_calendar(all_tasks):
    """Display calendar"""
    
    st.markdown('<div class="section-header">📅 Calendar</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        if st.button("◀ Prev"):
            st.session_state["task_to_edit"] = None
            if st.session_state["calendar_month"] == 1:
                st.session_state["calendar_month"] = 12
                st.session_state["calendar_year"] -= 1
            else:
                st.session_state["calendar_month"] -= 1
            st.rerun()
    
    with col2:
        month_name = datetime(st.session_state["calendar_year"], st.session_state["calendar_month"], 1).strftime('%B %Y')
        st.markdown(f'<div class="calendar-header">{month_name}</div>', unsafe_allow_html=True)
    
    with col3:
        if st.button("Next ▶"):
            st.session_state["task_to_edit"] = None
            if st.session_state["calendar_month"] == 12:
                st.session_state["calendar_month"] = 1
                st.session_state["calendar_year"] += 1
            else:
                st.session_state["calendar_month"] += 1
            st.rerun()
    
    year = st.session_state["calendar_year"]
    month = st.session_state["calendar_month"]
    
    first_day = date(year, month, 1)
    first_weekday = first_day.weekday()
    num_days = monthrange(year, month)[1]
    
    days_header = st.columns(7)
    for i, day in enumerate(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']):
        with days_header[i]:
            st.markdown(f"**{day}**")
    
    current_day = 1
    weeks = []
    
    week = [None] * first_weekday
    for i in range(first_weekday, 7):
        if current_day <= num_days:
            week.append(current_day)
            current_day += 1
    weeks.append(week)
    
    while current_day <= num_days:
        week = []
        for i in range(7):
            if current_day <= num_days:
                week.append(current_day)
                current_day += 1
            else:
                week.append(None)
        weeks.append(week)
    
    for week in weeks:
        cols = st.columns(7)
        for i, day in enumerate(week):
            with cols[i]:
                if day is not None:
                    day_date = date(year, month, day)
                    day_str = day_date.isoformat()
                    
                    tasks_count = len([t for t in all_tasks if t.get("due_date") == day_str])
                    
                    if tasks_count > 0:
                        label = f"{day} ({tasks_count})"
                    else:
                        label = str(day)
                    
                    if day_date == date.today():
                        label = f"**{label}**"
                    
                    if st.button(label, key=f"cal_{year}_{month}_{day}", use_container_width=True):
                        st.session_state["task_to_edit"] = None
                        show_date_tasks_modal(day_date, all_tasks)

def show_task_card(task, is_completed=False):
    """Display task card (today's tasks)"""
    
    with st.container():
        col1, col2, col3, col4 = st.columns([0.5, 4, 0.5, 0.5])
        
        with col1:
            checked = st.checkbox(
                "done",
                value=task.get("completed", False),
                key=f"check_{task['id']}",
                label_visibility="collapsed"
            )
            
            if checked != task.get("completed"):
                update_task_field(task['id'], "completed", checked)
        
        with col2:
            title_style = "text-decoration: line-through; opacity: 0.6;" if is_completed else ""
            
            st.markdown(f"""
                <div class="task-title" style="{title_style}">
                    {task['title']}
                </div>
            """, unsafe_allow_html=True)
            
            if task.get('description'):
                st.markdown(f"""
                    <div class="task-description" style="{title_style}">
                        {task['description']}
                    </div>
                """, unsafe_allow_html=True)
            
            if task.get('due_time'):
                try:
                    time_str_raw = task['due_time']
                    if 'T' in time_str_raw:
                        time_obj = datetime.fromisoformat(time_str_raw).time()
                    else:
                        time_obj = time.fromisoformat(time_str_raw)
                    time_str = time_obj.strftime('%I:%M %p')
                    st.markdown(f'<div class="task-meta"><span class="task-time">⏰ {time_str}</span></div>', unsafe_allow_html=True)
                except:
                    pass
        
        with col3:
            if st.button("✏️", key=f"edit_{task['id']}", help="Edit"):
                st.session_state["task_to_edit"] = task
                st.rerun()
        
        with col4:
            if st.button("🗑️", key=f"del_{task['id']}", help="Delete"):
                delete_task(task['id'])
        
        st.markdown("---")

def update_task_field(task_id, field, value):
    """Update single field"""
    try:
        response = requests.put(
            f"{API_URL}/tasks/{task_id}",
            headers=get_headers(),
            json={field: value}
        )
        
        if response.status_code == 200:
            st.rerun()
    except Exception as e:
        st.error(f"Error: {str(e)}")

def delete_task(task_id):
    """Delete a task"""
    try:
        response = requests.delete(
            f"{API_URL}/tasks/{task_id}",
            headers=get_headers()
        )
        
        if response.status_code == 200:
            st.rerun()
    except Exception as e:
        st.error(f"Error: {str(e)}")

# Main
if st.session_state["token"]:
    show_main_app()
else:
    show_auth_page()