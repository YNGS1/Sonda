from werkzeug.exceptions import FailedDependency

from core.validators import is_valid_email
from core.base_module import BaseModule
import hashlib
import requests
def check_hudson(email):
    normalized_email = email.strip().lower()
    url = "https://cavalier.hudsonrock.com/api/json/v2/osint-tools/search-by-email?email=" + normalized_email
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return {"found": False, "message": "Probe Failed"}

        data = response.json()
        message = data.get("message")
        if "is associated" in message:
            return {"found": True, "breaches": message}

        elif "is not associated" in message:
            return {"found": False, "message": "No hudson breach associated with this email"}

        else:
            return {"found":False, "message": "Probe failed"}
    except requests.exceptions.RequestException:
        print(f"{url}")
        return {"found": False, "message": "Probe failed"}
    except ValueError:
        print(f"{url}")
        return {"found": False, "message": "Endpoint returned no json"}

def check_xposed(email):
    normalized_email = email.strip().lower()
    url = "https://api.xposedornot.com/v1/check-email/" + normalized_email
    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return {"found": False, "message": "Probe Failed"}

        data = response.json()
        breaches = data.get("breaches")
        if breaches:
            return {"found": True, "breaches": breaches}

        else:
            return {"found": False, "message": "No xposed breach associated with this email"}
    except requests.exceptions.RequestException:
        print(f"{url}")
        return {"found": False, "message": "Probe failed"}
    except ValueError:
        print(f"{url}")
        return {"found": False, "message": "Endpoint returned no json"}

def check_gravatar(email):
                normalized_email = email.strip().lower()
                email_bytes = normalized_email.encode('utf-8')
                hash_result = hashlib.md5(email_bytes).hexdigest()
                url = "https://www.gravatar.com/avatar/" + hash_result + "?d=404"
                try:
                    response = requests.get(url, timeout=10)

                    if response.status_code == 200:
                        return True
                    elif response.status_code == 404:
                        return False

                except requests.exceptions.RequestException:
                    print(f"{url}")
                    return {"found": False, "message": "probe failed"}

def get_gravatar_profile(email):
    normalized_email = email.strip().lower()
    hash_result = hashlib.sha256(normalized_email.encode('utf-8')).hexdigest()
    url = "https://api.gravatar.com/v3/profiles/" + hash_result
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return {
                "found": True,
                "display_name": data.get("display_name"),
                "profile_url": data.get("profile_url"),
                "avatar_url": data.get("avatar_url"),
                "location": data.get("location"),
                "description": data.get("description"),
                "job_title": data.get("job_title"),
                "company": data.get("company"),
                "verified_accounts": data.get("verified_accounts")
            }
        elif response.status_code == 404:
            return {"found": False, "message": "No public Gravatar profile"}
    except requests.exceptions.RequestException:
        print(f"{url}")
        return {"found": False, "message": "probe failed"}
class EmailBreachModule(BaseModule):
    def run(self, target):
        if not is_valid_email(target):
            return {"valid": False, "message": "Invalid Email Address"}
        else:
            xposed = check_xposed(target)
            hudson = check_hudson(target)
            has_gravatar = check_gravatar(target)
            profile = get_gravatar_profile(target)
            return {"valid": True, "gravatar": has_gravatar, "profile": profile, "Xposedornot": xposed, "HudsonRock": hudson}

        
if __name__ == "__main__":
    module = EmailBreachModule()
    print(module.run("test@example.com"))
    print(module.run("tomster@emberjs.com"))
    print(module.run("12345"))