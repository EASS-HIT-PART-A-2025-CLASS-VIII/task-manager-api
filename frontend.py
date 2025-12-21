import streamlit as st
import requests
import os

# API URL
API_URL = os.getenv("API_URL", "http://localhost:8000")

# Initialize session state
if "token" not in st.session_state:
    st.session_state["token"] = None
if "username" not in st.session_state:
    st.session_state["username"] = None

# Helper function to get headers with token
def get_headers():
    if st.session_state["token"]:
        return {"Authorization": f"Bearer {st.session_state['token']}"}
    return {}

# Login/Register page
def show_auth_page():
    st.title("🔐 Task Manager - Login")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", key="login_button"):
            if not username or not password:
                st.error("Please enter username and password")
            else:
                try:
                    # Send login request
                    response = requests.post(
                        f"{API_URL}/login",
                        data={"username": username, "password": password}
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.session_state["token"] = data["access_token"]
                        st.session_state["username"] = username
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    with tab2:
        st.subheader("Register")
        new_username = st.text_input("Username", key="register_username")
        new_email = st.text_input("Email", key="register_email")
        new_password = st.text_input("Password", type="password", key="register_password")
        
        if st.button("Register", key="register_button"):
            if not new_username or not new_email or not new_password:
                st.error("Please fill all fields")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/register",
                        json={
                            "username": new_username,
                            "email": new_email,
                            "password": new_password
                        }
                    )
                    
                    if response.status_code == 201:
                        st.success("Registration successful! Please login.")
                    elif response.status_code == 400:
                        st.error("Username already exists")
                    else:
                        st.error("Registration failed")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

# Main app
def show_main_app():
    st.title("✅ Task Manager")
    
    # Header with username and logout
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"👤 Logged in as: **{st.session_state['username']}**")
    with col2:
        if st.button("Logout"):
            st.session_state["token"] = None
            st.session_state["username"] = None
            st.rerun()
    
    st.markdown("---")
    
    # Fetch tasks
    try:
        response = requests.get(f"{API_URL}/tasks", headers=get_headers())
        
        if response.status_code == 401:
            st.error("Session expired. Please login again.")
            st.session_state["token"] = None
            st.session_state["username"] = None
            st.rerun()
            return
        
        tasks = response.json()
    except Exception as e:
        st.error(f"Error fetching tasks: {str(e)}")
        return
    
    # Add new task form
    st.subheader("➕ Add New Task")
    with st.form("add_task_form"):
        new_title = st.text_input("Task Title")
        new_description = st.text_area("Description (optional)")
        submitted = st.form_submit_button("Add Task")
        
        if submitted:
            if not new_title:
                st.error("⚠️ Task title is required!")
            else:
                try:
                    response = requests.post(
                        f"{API_URL}/tasks",
                        json={
                            "title": new_title,
                            "description": new_description,
                            "completed": False,
                            "favorite": False
                        },
                        headers=get_headers()
                    )
                    
                    if response.status_code == 201:
                        st.session_state["success_message"] = f"✅ Task '{new_title}' added successfully!"
                        st.rerun()
                    else:
                        st.error("Failed to add task")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # Display success message
    if st.session_state.get("success_message"):
        st.success(st.session_state["success_message"])
        st.session_state["success_message"] = None
    
    st.markdown("---")
    
    # Separate tasks
    active_tasks = [t for t in tasks if not t["completed"]]
    completed_tasks = [t for t in tasks if t["completed"]]
    favorite_tasks = [t for t in active_tasks if t.get("favorite")]
    non_favorite_tasks = [t for t in active_tasks if not t.get("favorite")]
    
    # Display favorites
    if favorite_tasks:
        st.subheader("⭐ Favorites")
        for task in favorite_tasks:
            col1, col2, col3, col4 = st.columns([0.1, 0.6, 0.15, 0.15])
            
            with col1:
                if st.button("⭐", key=f"unfav_{task['id']}"):
                    requests.put(
                        f"{API_URL}/tasks/{task['id']}",
                        json={"favorite": False},
                        headers=get_headers()
                    )
                    st.rerun()
            
            with col2:
                st.write(task["title"])
                if task.get("description"):
                    st.caption(task["description"])
            
            with col3:
                if st.button("✓", key=f"complete_fav_{task['id']}"):
                    requests.put(
                        f"{API_URL}/tasks/{task['id']}",
                        json={"completed": True},
                        headers=get_headers()
                    )
                    st.rerun()
            
            with col4:
                if st.button("🗑️", key=f"delete_fav_{task['id']}"):
                    requests.delete(f"{API_URL}/tasks/{task['id']}", headers=get_headers())
                    st.rerun()
        
        st.markdown("---")
    
    # Tabs for Active and Completed
    tab1, tab2 = st.tabs([
        f"📝 Active ({len(non_favorite_tasks)})",
        f"✅ Completed ({len(completed_tasks)})"
    ])
    
    with tab1:
        if not non_favorite_tasks:
            st.info("No active tasks! Add a new one above.")
        else:
            for task in non_favorite_tasks:
                col1, col2, col3, col4, col5 = st.columns([0.1, 0.1, 0.5, 0.15, 0.15])
                
                with col1:
                    if st.checkbox("", key=f"check_{task['id']}"):
                        requests.put(
                            f"{API_URL}/tasks/{task['id']}",
                            json={"completed": True},
                            headers=get_headers()
                        )
                        st.rerun()
                
                with col2:
                    if st.button("☆", key=f"fav_{task['id']}"):
                        requests.put(
                            f"{API_URL}/tasks/{task['id']}",
                            json={"favorite": True},
                            headers=get_headers()
                        )
                        st.rerun()
                
                with col3:
                    st.write(task["title"])
                    if task.get("description"):
                        st.caption(task["description"])
                
                with col4:
                    if st.button("✏️", key=f"edit_{task['id']}"):
                        st.session_state[f"editing_{task['id']}"] = True
                        st.rerun()
                
                with col5:
                    if st.button("🗑️", key=f"delete_{task['id']}"):
                        requests.delete(f"{API_URL}/tasks/{task['id']}", headers=get_headers())
                        st.rerun()
                
                # Edit form
                if st.session_state.get(f"editing_{task['id']}"):
                    with st.form(f"edit_form_{task['id']}"):
                        edit_title = st.text_input("Title", value=task["title"])
                        edit_description = st.text_area("Description", value=task.get("description", ""))
                        col_a, col_b = st.columns(2)
                        
                        with col_a:
                            if st.form_submit_button("Save"):
                                requests.put(
                                    f"{API_URL}/tasks/{task['id']}",
                                    json={"title": edit_title, "description": edit_description},
                                    headers=get_headers()
                                )
                                st.session_state[f"editing_{task['id']}"] = False
                                st.rerun()
                        
                        with col_b:
                            if st.form_submit_button("Cancel"):
                                st.session_state[f"editing_{task['id']}"] = False
                                st.rerun()
    
    with tab2:
        if not completed_tasks:
            st.info("No completed tasks yet!")
        else:
            for task in completed_tasks:
                col1, col2, col3 = st.columns([0.1, 0.7, 0.2])
                
                with col1:
                    if st.checkbox("", value=True, key=f"uncheck_{task['id']}"):
                        pass
                    else:
                        requests.put(
                            f"{API_URL}/tasks/{task['id']}",
                            json={"completed": False},
                            headers=get_headers()
                        )
                        st.rerun()
                
                with col2:
                    st.markdown(f"~~{task['title']}~~")
                    if task.get("description"):
                        st.caption(task["description"])
                
                with col3:
                    if st.button("🗑️", key=f"delete_completed_{task['id']}"):
                        requests.delete(f"{API_URL}/tasks/{task['id']}", headers=get_headers())
                        st.rerun()

# Main logic
if st.session_state["token"] is None:
    show_auth_page()
else:
    show_main_app()