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
        if value in ("", None, []):        # blank 1: value is "", None, or an empty list
            continue
        if isinstance(value, dict):
                rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td>" + render_rows(value) + "</td></tr>"
                continue
        rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td>" + html.escape(str(value)) + "</td></tr>"   # blanks 2 and 3
    return "<table>" + rows + "</table>"

