import holehe
from flask import Flask, render_template, request
from modules import email_breach
from modules import holehe_search
from core.report import generate_report
from modules.email_breach import EmailBreachModule
from modules.holehe_search import HoleheModule
from modules.maigret_search import MaigretSearch
from modules.name_search import NameSearchModule
from modules.email_analysis import EmailAnalysisModule
from modules.dork_module import DorkModule
from core.query import parse_query


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods = ['POST'])
def search():
    query = request.form.get("query")
    selected = request.form.getlist("modules")
    fields = parse_query(query)
    results = {}
    email = fields.get("email")
    username = fields.get("user")
    if email and "holehe" in selected:
        results["HoleheModule"] = HoleheModule().run(email)
    if email and "breach" in selected:
        results["EmailBreachModule"] = EmailBreachModule().run(email)
    if email and "analysis" in selected:
        results["EmailAnalysisModule"] = EmailAnalysisModule().run(email)
    # if name and "name" in selected:
    #     results["NameSearchModule"] = NameSearchModule().run(name)
    if "dork" in selected:
        results["DorkModule"] = DorkModule().run(fields)
    if username and "maigret" in selected:
        results["MaigretSearch"] = MaigretSearch().run(username)
    path = generate_report(query, results)
    with open (path, "r", encoding="utf-8") as file:
        html = file.read()

    print(selected)
    return html


if __name__ == "__main__":
    app.run(port=8000)


