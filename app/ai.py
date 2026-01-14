"""
AI-powered task enhancement using Anthropic Claude API
"""

import os
from typing import Optional

# API Configuration
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

def enhance_task_description(title: str, existing_description: Optional[str] = None) -> str:
    """
    Use Claude to enhance task description based on title
    If API key not available, returns a smart template-based suggestion
    """
    if not ANTHROPIC_API_KEY:
        # Fallback: Smart template-based suggestions
        suggestions = {
            "buy": f"Purchase {title.replace('buy', '').strip()}. Check store hours and create shopping list.",
            "call": f"Contact regarding {title.replace('call', '').strip()}. Prepare talking points beforehand.",
            "meeting": f"Prepare agenda for {title}. Review previous notes and send calendar invite.",
            "study": f"Study session for {title.replace('study', '').strip()}. Set 25-min timer and take breaks.",
            "workout": f"Exercise routine: {title.replace('workout', '').strip()}. Warm up for 5 minutes first.",
            "clean": f"Cleaning task: {title.replace('clean', '').strip()}. Gather supplies before starting.",
            "fix": f"Repair {title.replace('fix', '').strip()}. Check if tools/parts are needed.",
            "read": f"Reading: {title.replace('read', '').strip()}. Set aside quiet time, take notes.",
        }
        
        # Check for keyword match
        title_lower = title.lower()
        for keyword, suggestion in suggestions.items():
            if keyword in title_lower:
                return suggestion
        
        # Default suggestion
        return f"Task: {title}. Break this into smaller steps, set a deadline, and identify required resources."
    
    try:
        import anthropic
        
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        prompt = f"""Given this task title: "{title}"

Generate a helpful, concise description (2-3 sentences) that:
- Suggests what needs to be done
- Includes practical tips or reminders
- Keeps it actionable and clear

Task title: {title}
"""
        
        if existing_description:
            prompt += f"\nExisting description: {existing_description}\nEnhance or expand on it."
        
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=200,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        return message.content[0].text.strip()
    
    except Exception as e:
        # If AI fails, use template fallback
        return f"Task: {title}. Add specific details, set a deadline, and break into actionable steps."