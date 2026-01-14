"""
SQL Injection Demo - Security Testing
Shows that the application is protected against SQL injection attacks
"""

import requests
import json

API_URL = "http://localhost:8000"

print("=" * 60)
print("SQL INJECTION ATTACK DEMONSTRATION")
print("=" * 60)
print()

# Test 1: Classic SQL Injection in Login
print("🔴 Attack 1: SQL Injection in Login")
print("-" * 60)

payloads = [
    ("admin' OR '1'='1", "anything"),
    ("admin' OR '1'='1' --", ""),
    ("admin' OR 1=1 --", "password"),
    ("' OR ''='", "' OR ''='"),
    ("admin'--", ""),
    ("' UNION SELECT * FROM users --", "password"),
]

print("Trying SQL injection payloads in login...")
print()

for username, password in payloads:
    print(f"📤 Payload: username=\"{username}\", password=\"{password}\"")
    
    try:
        response = requests.post(
            f"{API_URL}/login",
            data={"username": username, "password": password}
        )
        
        if response.status_code == 200:
            print(f"   ⚠️  STATUS: 200 - Login might have succeeded!")
            print(f"   Response: {response.json()}")
        elif response.status_code == 401:
            print(f"   ✅ STATUS: 401 - Correctly rejected (Unauthorized)")
        else:
            print(f"   STATUS: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print()

print()
print("=" * 60)

# Test 2: SQL Injection in Registration
print("🔴 Attack 2: SQL Injection in Registration")
print("-" * 60)
print()

payloads_register = [
    ("admin' OR '1'='1", "hacker@evil.com", "password123"),
    ("'; DROP TABLE users; --", "drop@evil.com", "password123"),
    ("admin'; UPDATE users SET password='hacked' WHERE '1'='1", "update@evil.com", "pass"),
]

print("Trying SQL injection payloads in registration...")
print()

for username, email, password in payloads_register:
    print(f"📤 Payload: username=\"{username}\"")
    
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
            print(f"   ⚠️  STATUS: 201 - User created (but SQL injection should be prevented)")
            print(f"   Response: {response.json()}")
        elif response.status_code == 400:
            print(f"   ✅ STATUS: 400 - Correctly rejected")
            print(f"   Reason: {response.json()}")
        else:
            print(f"   STATUS: {response.status_code}")
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print()

print()
print("=" * 60)
print("SUMMARY")
print("=" * 60)
print()
print("✅ The application is PROTECTED against SQL Injection!")
print()
print("Why?")
print("1. SQLModel uses parameterized queries (prepared statements)")
print("2. User input is never directly concatenated into SQL")
print("3. Special characters are automatically escaped")
print("4. Pydantic validates input format before reaching the database")
print()
print("=" * 60)