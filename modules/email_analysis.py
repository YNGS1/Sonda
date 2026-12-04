from soupsieve.util import lower

from core.validators import is_valid_email
from core.base_module import BaseModule
from pathlib import Path
import re


DATA_FILE = Path(__file__).parent.parent / "data" / "free_domains.txt"

def load_domains(filename):
    path = Path(__file__).parent.parent / "data" / "free_domains.txt"
    domains = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            domains.add(strip(),lower())            # <- strip the newline AND lowercase the line
    return domains

def parse_email(email):
    local, domain = email.split("@")
    result ={"domain" : domain}
    if local.count(".") == 1:
        first, last = local.split(".",1)
        last = last.lstrip("0123456789")
        result["first_name"] = first
        result["last_name"] = last
    elif local.count(".") == 2:
        first, middle, last = local.split(".",3)
        last = last.strip("0123456789")
        result["first_name"] = first
        result["middle_name"] = middle
        result["last_name"] = last
    match = re.search(r"(19|20)\d{2}", local)
    if match:
        year = match.group()
    result["possible_year"] = year

    return result



def classify_domain(email):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        free_domains = f.readlines()
    for free_domain in free_domains:
        if parse_email(email)["domain"] in free_domain:
            return {"domain_type":"free domain"}


class EmailAnalysisModule(BaseModule):
    def run (self, target):
        if not is_valid_email(target):
            return{"valid" : False, "message" : "Invalid Email"}
        else:
           check_email = parse_email(target)
           classify = classify_domain(target)
           return {"valid" : True, "email parse" : check_email, "Provider" : classify}

if __name__ == "__main__":
    module = EmailAnalysisModule()
    print(module.run("nishto.neshto.vsichko2003@gmail.com"))



