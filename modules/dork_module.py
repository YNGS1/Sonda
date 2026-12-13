from core.base_module import BaseModule
from urllib.parse import quote_plus

def make_dork(query):
    encoded = quote_plus(query)
    url = "https://www.google.com/search?q=" + encoded
    return {"query": query, "url": url}

class DorkModule(BaseModule):
    def run(self ,target):
        email = target.get("email")
        username = target.get("username")
        city = target.get("city")
        first = target.get("first")
        last = target.get("last")
        company = target.get("company")
        dorks = []
        if first and last:
            name = f'"{first} {last}"'
            dorks.append(make_dork(f'{name}"'))
            dorks.append(make_dork(f'{name} site:linkedin.com'))
            dorks.append(make_dork(f'{name} site:*.bg intext:"EGN" | intext:+359* | *@*.com" filetype:html | pdf)'))
            dorks.append(make_dork(f'{name} site:*.com intext:"*@*.com" filetype:html'))
            dorks.append(make_dork(f'{name} site:www.novinite.com'))
            if city:
                dorks.append(make_dork(f'{name} {city} site:facebook.com'))
        if email:
            dorks.append(make_dork(f'{email} site:github.com'))
            dorks.append(make_dork(f'{email} (site:pastebin.com | ghostbin.com | throwbin.io)'))
            dorks.append(make_dork(f'{email} site:linkedin.com'))
        if username:
            dorks.append(make_dork(f'{username} site:instagram.com'))
            dorks.append(make_dork(f'{username} site:spotify.com'))
        if company:
            dorks.append(make_dork(f'{company} site:*.com | *.bg intitle:index.of intext:{company}'))

        return {"dorks": dorks}

if __name__ == "__main__":
    print(DorkModule().run({"first":"Petyo","last":"Petrov","email":"petrov.petar98@gmail.com","company":"lidl"}))


