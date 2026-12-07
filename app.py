"""Affiche une blague aléatoire récupérée depuis JokeAPI (https://v2.jokeapi.dev)."""

import sys

import requests

API_URL = "https://v2.jokeapi.dev/joke/Programming,Misc,Pun"
PARAMS = {"blacklistFlags": "nsfw,religious,political,racist,sexist,explicit"}


def get_joke() -> str:
    response = requests.get(API_URL, params=PARAMS, timeout=10)
    response.raise_for_status()
    data = response.json()

    if data.get("error"):
        raise RuntimeError(data.get("message", "Erreur inconnue de l'API"))

    if data["type"] == "single":
        return data["joke"]
    return f"{data['setup']}\n... {data['delivery']}"


def main() -> int:
    try:
        print(get_joke())
    except (requests.RequestException, RuntimeError) as err:
        print(f"Impossible de récupérer une blague : {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
