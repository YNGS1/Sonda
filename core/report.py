import html
from datetime import datetime

def generate_report(target, results, path="report.html"):
    with open("templates/report.html", "r", encoding="utf-8") as f:
        template = f.read()

    content = ""
    for module_name, result in results.items():
        content += "<div class='card'><h2>" + html.escape(module_name) + "</h2>" + render_rows(result) + "</div>"

    page = template.replace("{{TARGET}}", html.escape(target))
    page = page.replace("{{TIME}}", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    page = page.replace("{{CONTENT}}", content)

    with open(path, "w", encoding="utf-8") as f:
        f.write(page)
    return path

def render_rows(data):
    rows = ""
    for key, value in data.items():
        if value in ("", None, []):
            continue
        if key == "accounts_found":
            account_links = ""
            for item in value:
               account_links += "<li><a href='" + html.escape(item["url"], quote=True) + "' target='_blank'>" + html.escape(item["site"]) + "</a></li>"
            rows += "<tr><td class='key'>links</td><td><ul>"+ account_links + "</ul></td></tr>"
        if key == "dorks":
            links = ""
            for item in value:
                links += "<li><a href='" + html.escape(item["url"], quote=True) + "' target='_blank'>" + html.escape(item["query"]) + "</a></li>"
            rows += "<tr><td class='key'>links</td><td><ul>"+ links + "</ul></td></tr>"
        if key == "avatar_url":
            rows += "<tr><td class='key'>avatar</td><td><img class='avatar' src='" + html.escape(value, quote=True) + "'></td></tr>"
            continue
        if isinstance(value, dict):
            rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td>" + render_rows(value) + "</td></tr>"
            continue
        if isinstance(value, list):
            items = ""
            for item in value:
                items += "<li>" + html.escape(str(item)) + "</li>"
            rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td><ul>" + items + "</ul></td></tr>"   # after inner loop
            continue

        rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td>" + html.escape(str(value)) + "</td></tr>"
    return "<table>" + rows + "</table>"
