from core.base_module import BaseModule
import dns.resolver
import whois
from core.validators import is_valid_domain

def check_dns_record(domain):
    types = ["A", "AAAA", "CNAME", "MX", "NS", "SOA", "TXT", "CAA"]
    records = {}
    for rtype in types:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            type_list = []
            for answer in answers:
                type_list.append(str(answer))
            records[rtype] = type_list
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
            records[rtype] = []
    return records

def check_whois(domain):
    whrecords = {}
    try:
        data = whois.whois(domain)
        for item in data:



class DomainModule(BaseModule):
    def run(self, target):
        domain = target.lower().removeprefix("http://").removeprefix("https://").removeprefix("www.").split("/")[0]

        if not is_valid_domain(domain):
            return {"valid": False, "message": "Invalid Domain"}
        else:
            records = check_dns_record(domain)
            return {"valid": True, "records": records}

if __name__ == "__main__":
    module = DomainModule()
    print(module.run("google.com"))
    print(module.run("https://www.facebook.com"))
    print(module.run("www.Instagram.com"))