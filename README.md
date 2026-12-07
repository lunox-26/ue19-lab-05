# ue19-lab-05 – Blague aléatoire

Petit programme Python 3 qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev) avec la librairie `requests` et affiche une blague aléatoire dans le terminal.

## Fonctionnalités

- Récupère une blague (catégories *Programming*, *Misc* et *Pun*) depuis JokeAPI.
- Filtre les blagues offensantes (nsfw, racistes, sexistes, etc.).
- Gère les deux formats de blague : en une ligne, ou en deux parties (question / chute).
- Affiche un message d'erreur clair si l'API est injoignable.

## Structure

| Fichier            | Rôle                                         |
|--------------------|----------------------------------------------|
| `app.py`           | Programme qui interroge l'API                |
| `requirements.txt` | Dépendances Python                           |
| `Dockerfile`       | Construit l'image du conteneur qui lance `app.py` |

## Lancer sans Docker

Prérequis : Python 3.10+

```bash
git clone https://github.com/<ton-utilisateur>/ue19-lab-05.git
cd ue19-lab-05
pip install -r requirements.txt
python app.py
```

## Lancer avec Docker

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

Chaque exécution affiche une nouvelle blague.

## Exemple de sortie

```
Why do programmers prefer dark mode?
... Because light attracts bugs.
```
