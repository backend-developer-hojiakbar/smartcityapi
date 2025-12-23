import requests
import json

# API base URL
BASE_URL = "http://127.0.0.1:8000"

def get_jwt_token():
    """Get JWT token for authentication"""
    url = f"{BASE_URL}/api/token/"
    payload = {
        "username": "superadmin",
        "password": "superadmin123"
    }
    headers = {"Content-Type": "application/json"}
    
    response = requests.post(url, data=json.dumps(payload), headers=headers)
    if response.status_code == 200:
        return response.json()["access"]
    else:
        print(f"Failed to get token: {response.status_code} - {response.text}")
        return None

def get_organizations(token):
    """Get all organizations"""
    url = f"{BASE_URL}/api/organizations/"
    headers = {"Authorization": f"Bearer {token}"}
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to get organizations: {response.status_code} - {response.text}")
        return None

def main():
    print("Testing SmartCity API...")
    
    # Get JWT token
    token = get_jwt_token()
    if not token:
        print("Could not obtain JWT token")
        return
    
    print("Successfully obtained JWT token")
    
    # Get organizations
    orgs_data = get_organizations(token)
    if orgs_data:
        print(f"\nFound {orgs_data['count']} organizations:")
        for org in orgs_data['results']:
            print(f"- {org['name']} ({org['org_type']})")
            print(f"  Login: {org['login']}")
            print(f"  Region: {org.get('region', {}).get('name', 'N/A')}")
            print(f"  District: {org.get('district', {}).get('name', 'N/A')}")
            print()
    else:
        print("Could not retrieve organizations")

if __name__ == "__main__":
    main()