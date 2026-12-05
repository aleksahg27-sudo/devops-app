import pytest

from app import ZADACI, app


@pytest.fixture
def klijent():
    app.config["TESTING"] = True
    ZADACI.clear()
    with app.test_client() as klijent:
        yield klijent


def test_health(klijent):
    odgovor = klijent.get("/health")
    assert odgovor.status_code == 200
    assert odgovor.get_json() == {"status": "ok"}


def test_zbir(klijent):
    odgovor = klijent.get("/zbir?a=2&b=3")
    assert odgovor.status_code == 200
    assert odgovor.get_json()["rezultat"] == 5

def test_proizvod(klijent):
    odgovor = klijent.get("/proizvod?a=2&b=3")
    assert odgovor.status_code == 200
    assert odgovor.get_json()["rezultat"] == 6

def test_razlika(klijent):
    odgovor = klijent.get("/razlika?a=3&b=2")
    assert odgovor.status_code == 200
    assert odgovor.get_json()["rezultat"] == 1

def test_pocetna(klijent):
    odgovor = klijent.get("/")
    assert odgovor.status_code == 200
    assert odgovor.get_json()["verzija"] == "dev"

def test_zbir_los_ulaz(klijent):
    odgovor = klijent.get("/zbir?a=dva&b=3")
    assert odgovor.status_code == 400

def test_proizvod_los_ulaz(klijent):
    odgovor = klijent.get("/proizvod?a=dva&b=3")
    assert odgovor.status_code == 400

def test_razlika_los_ulaz(klijent):
    odgovor = klijent.get("/razlika?a=dva&b=3")
    assert odgovor.status_code == 400

def test_dodaj_i_procitaj_zadatak(klijent):
    odgovor = klijent.post("/zadaci", json={"naslov": "Nauci CI"})
    assert odgovor.status_code == 201
    assert odgovor.get_json()["id"] == 1

    lista = klijent.get("/zadaci").get_json()["zadaci"]
    assert lista == [{"id": 1, "naslov": "Nauci CI"}]


def test_zadatak_bez_naslova(klijent):
    odgovor = klijent.post("/zadaci", json={})
    assert odgovor.status_code == 400
