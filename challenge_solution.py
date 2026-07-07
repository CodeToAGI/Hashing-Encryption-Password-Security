import bcrypt
import jwt
from datetime import datetime, timedelta

print("🚀 AuthBot Challenge Solution - Episode 66\n")

SECRET_KEY = "your-super-secret-key-change-in-production"

# Step 1: Register — hash the password with bcrypt
def register(password: str):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    print("✅ User registered. Hashed password stored.")
    return hashed

# Step 2: Login — verify password
def login(typed_password: str, stored_hash: bytes):
    if bcrypt.checkpw(typed_password.encode(), stored_hash):
        print("✅ Login successful!")
        return True
    else:
        print("❌ Wrong password.")
        return False

# Step 3: Issue JWT token
def issue_token(username: str, expiry_minutes=60):
    payload = {
        "user": username,
        "exp": datetime.utcnow() + timedelta(minutes=expiry_minutes)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    print(f"✅ JWT issued for {username}")
    return token

# Step 4: Verify JWT token
def verify_token(token: str):
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        print(f"✅ Token valid. Welcome, {data['user']}!")
        return data
    except jwt.ExpiredSignatureError:
        print("❌ Token expired.")
        return None
    except jwt.InvalidTokenError:
        print("❌ Invalid token.")
        return None

# Demo
hashed = register("mysecretpassword123")
login_success = login("mysecretpassword123", hashed)

if login_success:
    token = issue_token("mahaz")
    verify_token(token)
    
    # Test expired token
    expired_payload = {"user": "mahaz", "exp": datetime.utcnow() - timedelta(minutes=10)}
    expired_token = jwt.encode(expired_payload, SECRET_KEY, algorithm="HS256")
    verify_token(expired_token)

print("\n🎉 Challenge COMPLETE! You now have a secure login flow.")
