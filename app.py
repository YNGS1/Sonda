from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods = ['POST'])
def search():
    email = request.form.get("email")
    modules = request.form.getlist("modules")
    return f"email={email}, modules={modules}"


if __name__ == "__main__":
    app.run(port=8000)