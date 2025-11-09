import os
import json
import re
from typing import Any, Dict, Optional

class ValidationError(Exception):
    pass

def create_directory(path: str) -> None:
    """Create a directory if it does not exist."""
    try:
        os.makedirs(path, exist_ok=True)
    except Exception as e:
        raise RuntimeError(f"Failed to create directory {path}: {str(e)}")

def load_json(file_path: str) -> Optional[Dict[str, Any]]:
    """Load JSON data from a file."""
    if not os.path.isfile(file_path):
        return None
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Error decoding JSON from {file_path}: {str(e)}")
    except Exception as e:
        raise RuntimeError(f"Failed to load JSON from {file_path}: {str(e)}")

def save_json(file_path: str, data: Dict[str, Any]) -> None:
    """Save data to a JSON file."""
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        raise RuntimeError(f"Failed to save JSON to {file_path}: {str(e)}")

def validate_email(email: str) -> None:
    """Validate the format of an email address."""
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if not re.match(email_regex, email):
        raise ValidationError(f"Invalid email address: {email}")

def validate_password(password: str) -> None:
    """Validate the strength of a password."""
    if len(password) < 8:
        raise ValidationError("Password must be at least 8 characters long.")
    if not re.search(r"[A-Z]", password):
        raise ValidationError("Password must contain at least one uppercase letter.")
    if not re.search(r"[a-z]", password):
        raise ValidationError("Password must contain at least one lowercase letter.")
    if not re.search(r"[0-9]", password):
        raise ValidationError("Password must contain at least one digit.")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        raise ValidationError("Password must contain at least one special character.")

def authenticate_user(username: str, password: str, user_data: Dict[str, Any]) -> bool:
    """Authenticate a user based on username and password."""
    user = user_data.get(username)
    if user and user.get('password') == password:
        return True
    return False

def validate_user_data(user_data: Dict[str, Any]) -> None:
    """Validate user registration data."""
    if 'username' not in user_data or not user_data['username']:
        raise ValidationError("Username is required.")
    if 'email' not in user_data or not user_data['email']:
        raise ValidationError("Email is required.")
    validate_email(user_data['email'])
    if 'password' not in user_data or not user_data['password']:
        raise ValidationError("Password is required.")
    validate_password(user_data['password'])

def sanitize_input(input_data: str) -> str:
    """Sanitize user input to prevent injection attacks."""
    return re.sub(r'[<>]', '', input_data)

def generate_user_profile(user_data: Dict[str, Any]) -> Dict[str, Any]:
    """Generate a user profile dictionary."""
    return {
        "username": user_data.get("username"),
        "email": user_data.get("email"),
        "rides_offered": user_data.get("rides_offered", []),
        "rides_requested": user_data.get("rides_requested", [])
    }