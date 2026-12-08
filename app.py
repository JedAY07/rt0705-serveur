import os
import json
import requests
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
API = os.environ.get("API_URL", "http://api:5000")  # fourni par docker-compose
TIMEOUT = 3  # secondes


def appel_api(methode, chemin, **kwargs):
    """Appelle l'API REST. Retourne la réponse, ou None si l'API ne répond pas."""
    try:
        return requests.request(methode, f"{API}{chemin}", timeout=TIMEOUT, **kwargs)
    except requests.RequestException:
        return None


def film_depuis_formulaire(form):
    """Transforme les champs du formulaire HTML en objet JSON pour l'API."""
    acteurs = []
    for nom_complet in form.get("acteurs", "").split(","):
        nom_complet = nom_complet.strip()
        if nom_complet:
            prenom, _, nom = nom_complet.rpartition(" ")
            acteurs.append({"prenom": prenom, "nom": nom})
    return {
        "titre": form["titre"].strip(),
        "annee": int(form["annee"]),
        "support": form["support"],
        "realisateur": {"prenom": form["real_prenom"].strip(),
                        "nom": form["real_nom"].strip()},
        "acteurs": acteurs,
        "affiche": form.get("affiche", "").strip(),
        "synopsis": form.get("synopsis", "").strip(),
    }


def page_erreur(message, code):
    return render_template("erreur.html", message=message), code


@app.route("/")
def index():
    titre = request.args.get("titre", "").strip()
    support = request.args.get("support", "")
    params = {}
    if titre:
        params["titre"] = titre
    if support:
        params["support"] = support
    r = appel_api("GET", "/films", params=params)
    if r is None:
        return page_erreur("L'API est injoignable.", 503)
    return render_template("index.html", films=r.json(), titre=titre, support=support)


@app.route("/films/<int:film_id>")
def detail(film_id):
    r = appel_api("GET", f"/films/{film_id}")
    if r is None:
        return page_erreur("L'API est injoignable.", 503)
    if r.status_code == 404:
        return page_erreur("Ce film n'existe pas.", 404)
    return render_template("detail.html", film=r.json())


@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():
    if request.method == "GET":
        return render_template("film_form.html", film=None)
    r = appel_api("POST", "/films", json=film_depuis_formulaire(request.form))
    if r is None or r.status_code != 201:
        return page_erreur("Impossible d'ajouter le film.", 502)
    return redirect(url_for("detail", film_id=r.json()["id"]))


@app.route("/films/<int:film_id>/modifier", methods=["GET", "POST"])
def modifier(film_id):
    if request.method == "GET":
        r = appel_api("GET", f"/films/{film_id}")
        if r is None:
            return page_erreur("L'API est injoignable.", 503)
        if r.status_code == 404:
            return page_erreur("Ce film n'existe pas.", 404)
        return render_template("film_form.html", film=r.json())
    r = appel_api("PUT", f"/films/{film_id}", json=film_depuis_formulaire(request.form))
    if r is None or r.status_code != 200:
        return page_erreur("Impossible de modifier le film.", 502)
    return redirect(url_for("detail", film_id=film_id))


@app.route("/films/<int:film_id>/supprimer", methods=["POST"])
def supprimer(film_id):
    r = appel_api("DELETE", f"/films/{film_id}")
    if r is None or r.status_code != 200:
        return page_erreur("Impossible de supprimer le film.", 502)
    return redirect(url_for("index"))


# ---------- Pages de test du conteneur (demandées par le sujet) ----------

@app.route("/test")
def test_simple():
    return "<html><body><h1>Vidéothèque RT0705</h1><p>Flask tourne dans Docker !</p></body></html>"


@app.route("/test/formulaire")
def test_formulaire():
    return render_template("formulaire.html")


@app.route("/test/traitement", methods=["POST"])
def test_traitement():
    return render_template("resultat.html",
                           titre=request.form["titre"], annee=request.form["annee"])


@app.route("/test/films")
def test_films():
    with open("videotheque_test.json", encoding="utf-8") as f:
        data = json.load(f)
    return render_template("films.html", films=data["films"])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)