from flask import Flask, render_template, request, url_for
import qrcode
import io
import base64

app = Flask(__name__)

@app.route("/")
def home():
    search_url = request.host_url.rstrip("/") + url_for("search")

    qr = qrcode.make(search_url)
    buffer = io.BytesIO()
    qr.save(buffer, format="PNG")

    qr_code = base64.b64encode(buffer.getvalue()).decode("utf-8")

    return render_template("index.html", qr_code=qr_code)


@app.route("/search")
def search():
    return render_template("search.html")


@app.route("/map")
def village_map():
    place = request.args.get("place", "").strip()
    return render_template("map.html", place=place)


if __name__ == "__main__":
    app.run(debug=True)
