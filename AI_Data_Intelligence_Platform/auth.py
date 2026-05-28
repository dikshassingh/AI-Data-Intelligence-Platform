import streamlit_authenticator as stauth

# --------------------------------
# User credentials
# --------------------------------

names = [
    "Admin User"
]

usernames = [
    "admin"
]

passwords = [
    "admin123"
]

# Hash passwords
hashed_passwords = stauth.Hasher(
    passwords
).generate()

# Authenticator object
authenticator = stauth.Authenticate(
    {
        "usernames": {
            usernames[0]: {
                "name": names[0],
                "password": hashed_passwords[0]
            }
        }
    },
    "ai_dashboard",
    "abcdef",
    cookie_expiry_days=1
)