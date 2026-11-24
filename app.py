import json
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def accueil():
    return "<html><body><h1>Vidéothèque RT0705</h1><p>Flask tourne dans Docker !</p></body></html>"

@app.route("/formulaire")
def formulaire():
    return render_template("formulaire.html")

@app.route("/traitement", methods=["POST"])
def traitement():
    titre = request.form["titre"]
    annee = request.form["annee"]
    return render_template("resultat.html", titre=titre, annee=annee)

@app.route("/films")
def films():
    with open("videotheque_test.json", encoding="utf-8") as f:
        data = json.load(f)
    return render_template("films.html", films=data["films"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)