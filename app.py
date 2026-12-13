import holehe
from flask import Flask, render_template, request
from modules import email_breach
from modules import holehe_search
from modules.email_breach import EmailBreachModule
from modules.holehe_search import HoleheModule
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
    fields = parse_query(query)
    results = {}
    email = fields.get("email")
    if email:
        results["EmailBreachModule"] = EmailBreachModule().run(email)
        results["EmailAnalysisModule"] = EmailAnalysisModule().run(email)
        results["HoleheModule"] = HoleheModule().run(email)
        results["NameSearchModule"] = NameSearchModule().run(name)
    results["DorkModule"] = DorkModule().run(fields)
    return str(results)

if __name__ == "__main__":
    app.run(port=8000)


