import html

def render_rows(data):
    rows = ""
    for key, value in data.items():
        if value in ("", None, []):        # blank 1: value is "", None, or an empty list
            continue
        rows += "<tr><td class='key'>" + html.escape(str(key)) + "</td><td>" + html.escape(str(value)) + "</td></tr>"   # blanks 2 and 3
    return "<table>" + rows + "</table>"

print(render_rows({"gravatar": False, "company": None, "verified_accounts": [], "display_name": "tomster123"}))