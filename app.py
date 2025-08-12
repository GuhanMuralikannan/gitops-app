from flask import Flask, request, render_template, redirect
import os

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name","").strip()
        if name:
            items.append(name)
        return redirect("/")
    return render_template("index.html", items=items)

items = []

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
