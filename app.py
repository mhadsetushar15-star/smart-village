
from flask import Flask, render_template, request, url_for

app = Flask(__name__)

@app.route("/")
def home():
    search_url = request.host_url.rstrip("/") + url_for("search")
    return render_template("index.html", search_url=search_url)

@app.route("/search")
def search():
    return render_template("search.html")

@app.route("/map")
def village_map():
    return render_template("map.html")

if __name__ == "__main__":
    app.run(debug=True) 
