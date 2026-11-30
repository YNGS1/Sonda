import html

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

print(render_rows({"valid": True, "profile": {"found": True, "display_name": "tomster123", "location": ""}}))