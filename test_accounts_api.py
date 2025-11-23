"""Quick test to verify accounts API response format"""
import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration - get from environment or use default
API_BASE = os.getenv('API_BASE_URL', 'http://localhost:5000') + '/api'

# Login as test user
print("🔐 Logging in as john_doe...")
login_response = requests.post(f"{API_BASE}/auth/login", json={
    "username": "john_doe",
    "password": "Student123!"
})

if login_response.status_code != 200:
    print("❌ Login failed!")
    print(login_response.text)
    exit(1)

token = login_response.json()['data']['token']
print(f"✅ Login successful! Token: {token[:50]}...")

# Get accounts
print("\n📋 Fetching user accounts...")
headers = {'Authorization': f'Bearer {token}'}
accounts_response = requests.get(f"{API_BASE}/user/accounts", headers=headers)

if accounts_response.status_code != 200:
    print("❌ Failed to fetch accounts!")
    print(accounts_response.text)
    exit(1)

accounts_data = accounts_response.json()
print(f"✅ Accounts fetched successfully!")
print(f"\nFull Response:")
print(json.dumps(accounts_data, indent=2))

if accounts_data['success'] and accounts_data['data']:
    print(f"\n📊 Sample Account Object (first account):")
    print(json.dumps(accounts_data['data'][0], indent=2))
    print(f"\n🔑 Available Keys:")
    for key in accounts_data['data'][0].keys():
        print(f"  - {key}")
else:
    print("⚠️ No accounts found or response structure unexpected")

# Get categories too
print("\n\n📋 Fetching categories...")
categories_response = requests.get(f"{API_BASE}/categories", headers=headers)

if categories_response.status_code == 200:
    categories_data = categories_response.json()
    print(f"✅ Categories fetched successfully!")
    print(f"Total categories: {len(categories_data['data'])}")
    if categories_data['data']:
        print(f"\nSample Category:")
        print(json.dumps(categories_data['data'][0], indent=2))
