from soupsieve.util import lower
import dns.resolver
from core.validators import is_valid_email
from core.base_module import BaseModule
from pathlib import Path
import re


def load_domains(filename):
    path = Path(__file__).parent.parent / "data" / filename
    domains = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            domains.add(line.strip().lower())
    return domains


FREE_DOMAINS = load_domains("free_domains.txt")
TEMP_DOMAINS = load_domains("temp_domains.txt")


def parse_email(email):
    local, domain = email.split("@")
    result = {"domain": domain}
    if local.count(".") == 1:
        first, last = local.split(".")
        last = last.strip("0123456789")
        result["first_name"] = first
        result["last_name"] = last
    elif local.count(".") == 2:
        first, middle, last = local.split(".", 3)
        last = last.strip("0123456789")
        result["first_name"] = first
        result["middle_name"] = middle
        result["last_name"] = last
    match = re.search(r"(19|20)\d{2}|\d{2}", local)
    if match:
        result["possible_year"] = match.group()

    return result


def classify_domain(domain):
    print(repr(domain))
    domain = domain.strip().lower()
    if domain in FREE_DOMAINS:
        return {"domain_type": "free domain"}
    elif domain in TEMP_DOMAINS:
        return {"domain_type": "temp domain"}
    else:
        return {"domain_type": "private domain"}


def get_mx(domain):
    result = {"domain": domain}
    try:
        answers = dns.resolver.resolve(domain, "MX")
        mx_list = []
        for answer in answers:
            mx_list.append(str(answer.exchange).rstrip("."))
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        mx_list = []
    result["mx"] = mx_list
    return result


def get_spf(domain):
    result = {"domain": domain}
    try:
        answers = dns.resolver.resolve(domain, "TXT")
        txt_list = []
        for answer in answers:
            if "v=spf1" in str(answer):
                txt_list.append(str(answer).strip('"'))
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        txt_list = []
    result["txt"] = txt_list
    return result


def get_dmarc(domain):
    result = {"domain": domain}
    try:
        answers = dns.resolver.resolve("_dmarc." + domain, "TXT")
        txt_list = []
        for answer in answers:
            if "v=DMARC1" in str(answer):
                txt_list.append(str(answer).strip('"'))
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        txt_list = []
    result["txt"] = txt_list
    return result


class EmailAnalysisModule(BaseModule):
    def run(self, target):
        if not is_valid_email(target):
            return {"valid": False, "message": "Invalid Email"}
        else:
            check_email = parse_email(target)
            classify = classify_domain(check_email["domain"])
            exchange = get_mx(check_email["domain"])
            spf = get_spf(check_email["domain"])
            dmarc = get_dmarc(check_email["domain"])
            return {"valid": True, "email parse": check_email, "Provider": classify, "Exchange Records": exchange,
                    " Sender Policy Framework": spf, "DMARC": dmarc}


if __name__ == "__main__":
    print(len(FREE_DOMAINS))
    print("gmail" in FREE_DOMAINS)
    module = EmailAnalysisModule()
    print(module.run("nishto.neshto.vsichko2003@gmail.com"))
