from flask import Flask, render_template, request
from urun_eslestirme import urun_oner_anahtar_kelimeye_gore

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    sonuc = ""
    if request.method == "POST":
        kelime = request.form.get("kelime", "")
        if kelime:
            sonuc = urun_oner_anahtar_kelimeye_gore(kelime)
    return render_template("index.html", sonuc=sonuc)

if __name__ == "__main__":
    app.run(debug=True)
