
from flask import Flask, render_template
import qrcode
import base64
from io import BytesIO

app = Flask(__name__)

SEARCH_URL = "https://smart-village-09ou.onrender.com/search"

@app.route("/")
def home():

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(SEARCH_URL)
    qr.make(fit=True)

    qr_image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    buffer = BytesIO()
    qr_image.save(buffer, format="PNG")

    qr_base64 = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    return render_template(
        "index.html",
        qr_code=qr_base64
    )


@app.route("/search")
def search():
    return render_template("search.html")


if __name__ == "__main__":
    app.run(debug=True)
