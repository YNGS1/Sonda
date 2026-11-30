from core.validators import is_valid_email
from core.base_module import BaseModule
import hashlib
import requests

def check_gravatar(email):
                normalized_email = email.strip().lower()
                email_bytes = normalized_email.encode('utf-8')
                hash_result = hashlib.md5(email_bytes).hexdigest()
                url = "https://www.gravatar.com/avatar/" + hash_result + "?d=404"
                response = requests.get(url)

                if response.status_code == 200:
                    return True
                elif response.status_code == 404:
                    return False
def get_gravatar_profile(email):
    normalized_email = email.strip().lower()
    hash_result = hashlib.sha256(normalized_email.encode('utf-8')).hexdigest()
    url = "https://api.gravatar.com/v3/profiles/" + hash_result
    response = requests.get(url)

    if response.status_code == 200:
        data =  response.json()
        return {"found": True, "display_name": data.get("display_name"), "profile_url": data.get("profile_url") }
    elif response.status_code == 404:
        return {"found": False, "message": "No public Gravatar profile"}
    else:
        return {"found": False, "message" : f"Gravatar returned status {response.status_code}" }
class EmailBreachModule(BaseModule):
    def run(self, target):
        if not is_valid_email(target):
            return {"Valid": False, "Message": "Invalid Email Address"}
        else:
            has_gravatar = check_gravatar(target)
            profile = get_gravatar_profile(target)
            return {"Valid": True, "Gravatar": has_gravatar, "Profile": profile}

        
if __name__ == "__main__":
    module = EmailBreachModule()
    print(module.run("test@example.com"))
    print(module.run("tomster@emberjs.com"))
    print(module.run("12345"))