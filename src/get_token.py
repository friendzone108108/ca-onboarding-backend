import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables
load_dotenv()

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")

if not url or not key:
    print("Error: SUPABASE_URL or SUPABASE_KEY not found in .env file")
    exit(1)

supabase: Client = create_client(url, key)

def sign_in():
    print("--- Generate Valid JWT Token for Testing ---")
    email = input("Enter email: ")
    password = input("Enter password: ")

    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })
        print("\n✅ Login Successful!")
        print(f"\nAuthorization Header Value (Copy this for Postman):\nBearer {response.session.access_token}")
        print(f"\nUser ID (UUID): {response.user.id}")
    except Exception as e:
        print(f"\n❌ Login Failed: {str(e)}")
        print("Note: Make sure the user exists in Supabase Authentication -> Users.")

if __name__ == "__main__":
    sign_in()
