import os

from flask import Flask, jsonify, request

app = Flask(__name__)
VERZIJA = os.environ.get("VERZIJA", "dev")
ZADACI = []


@app.get("/")
def pocetna():
    return jsonify(poruka="Zdravo iz devops-app", verzija=VERZIJA)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/zbir")
def zbir():
    try:
        a = int(request.args["a"])
        b = int(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(greska="Parametri a i b moraju biti celi brojevi."), 400
    return jsonify(rezultat=a + b)

@app.get("/razlika")
def razlika():
    try:
        a = int(request.args["a"])
        b = int(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(greska="Parametri a i b moraju biti celi brojevi."), 400
    return jsonify(rezultat=a - b)

@app.get("/proizvod")
def proizvod():
    try:
        a = int(request.args["a"])
        b = int(request.args["b"])
    except (KeyError, ValueError):
        return jsonify(greska="Parametri a i b moraju biti celi brojevi."), 400
    return jsonify(rezultat=a * b)

@app.post("/zadaci")
def dodaj_zadatak():
    podaci = request.get_json(silent=True) or {}
    naslov = podaci.get("naslov", "")
    if not isinstance(naslov, str) or naslov.strip() == "":
        return jsonify(greska="Polje naslov je obavezno."), 400
    zadatak = {"id": len(ZADACI) + 1, "naslov": naslov.strip()}
    ZADACI.append(zadatak)
    return jsonify(zadatak), 201


@app.get("/zadaci")
def svi_zadaci():
    return jsonify(zadaci=ZADACI)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
