from core.validators import is_valid_email
from core.base_module import BaseModule
import hashlib
import requests

from main import name


def check_breach(email):
    normalized_email = email.strip().lower()
    email_bytes = normalized_email.encode('utf-8')
    url = "https://api.xposedornot.com/v1/check-email/" + email_bytes
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return True
        elif response.status_code == 404:
            return False
    except requests.exceptions.RequestException:
        print(f"{url}")
        return {"found": False, "message": "probe failed"}


def get_breach_headers(email):
    normalized_email = email.strip().lower()
    url = "https://api.xposedornot.com/v1/check-email/" + normalized_email
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        breaches = data.get("breaches")
        if data.get("breaches"):
            return {"found": True, "breaches": breaches}

        elif response.status_code == 404:
            return {"found": False, "message": "No breach associated with this email"}
    except requests.exceptions.RequestException:
        print(f"{url}")
        return {"found": False, "message": "probe failed"}

class EmailBreachModule(BaseModule):
    def run(self, target):
        if not is_valid_email(target):
            return {"valid": False, "message": "Invalid Email Address"}
        else:
            has_gravatar = check_gravatar(target)
            profile = get_gravatar_profile(target)
            return {"valid": True, "gravatar": has_gravatar, "profile": profile}

if __name__ == "__main__":
    module = EmailBreachModule()
    print(module.run("nishto.neshto.vsichko2003@gmail.com"))
