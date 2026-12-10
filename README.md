# rt0705-serveur — Tiers présentation de la vidéothèque

Projet RT0705 (M1 RT) — Ahmed Yassine Jedidi.

Site web **Flask / Jinja** de gestion d'une vidéothèque, en architecture **web 3-tiers** :

```
Navigateur  →  Site Flask (port 5000)  →  API REST (port 5001)  →  videotheque.json
  client         présentation               données
```

Le site ne lit jamais le fichier JSON : il appelle l'API en HTTP/JSON, puis met en forme les résultats avec Jinja.
Comme un formulaire HTML ne fait que GET et POST, le site traduit les actions en PUT et DELETE vers l'API.

## Pages

| Page              | Route du site                   | Appel API                    |
|-------------------|---------------------------------|------------------------------|
| Liste + recherche | `GET /`                         | `GET /films?titre=&support=` |
| Détail            | `GET /films/<id>`               | `GET /films/<id>`            |
| Ajout             | `GET/POST /ajouter`             | `POST /films`                |
| Modification      | `GET/POST /films/<id>/modifier` | `GET` puis `PUT /films/<id>` |
| Suppression       | `POST /films/<id>/supprimer`    | `DELETE /films/<id>`         |

Pages de test du conteneur : `/test`, `/test/formulaire`, `/test/films`.

## Lancement

```bash
git clone git@github.com:JedAY07/rt0705-api.git API
git clone git@github.com:JedAY07/rt0705-serveur.git serveur
cd serveur
docker compose up -d --build
```

- Site : http://localhost:5000
- API : http://localhost:5001/films

Les deux conteneurs utilisent la même image (Python 3.12 + Flask) et le code est monté en volume.
docker-compose crée un réseau commun : le site joint l'API par son nom de service (`http://api:5000`).