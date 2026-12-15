"""Testy sterowane danymi z plików CSV i JSON (katalog dane/)."""
import csv
from pathlib import Path

import pytest

from formularz import sprawdz_wynik, zarejestruj

DANE = Path(__file__).parent / "dane"

DEFEKTY_CSV = {
    "EP-wielkie-litery": "DEF-REJ-01",
    "AWB-100": "DEF-REJ-02",
}


def wczytaj_csv(nazwa):
    """Wiersze CSV (separator ;) jako pytest.param z id."""
    with open(DANE / nazwa, encoding="utf-8-sig", newline="") as f:
        wiersze = list(csv.DictReader(f, delimiter=";"))
    wynik = []
    for w in wiersze:
        row_id = w["id"]
        marks = (
            pytest.mark.xfail(reason=DEFEKTY_CSV[row_id], strict=True)
            if row_id in DEFEKTY_CSV
            else ()
        )
        wynik.append(
            pytest.param(w["wartosc"], w["wynik"] == "OK", id=row_id, marks=marks)
        )
    return wynik


@pytest.mark.parametrize("wiek, poprawna", wczytaj_csv("wiek.csv"))
def test_wiek_z_csv(driver, wiek, poprawna):
    zarejestruj(driver, wiek=wiek)
    sprawdz_wynik(driver, "wiek", poprawna)


@pytest.mark.parametrize("login, poprawna",
                         wczytaj_csv("login.csv"))
def test_login_z_csv(driver, login, poprawna):
    zarejestruj(driver, login=login)
    sprawdz_wynik(driver, "login", poprawna)
# TODO (*): wczytaj_json + test_email_z_json – dane/email.json

# zadania samodzielne niewykonane - brak wspomnianego plik json w folderze /dane
