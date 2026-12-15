"""Klasy równoważności (EP) – formularz rejestracji SklepTO."""
import pytest
from selenium.webdriver.common.by import By

from formularz import (oczekuj_bledu, oczekuj_sukcesu,
                       unikalny_login, zarejestruj)
from konfiguracja import SKLEPTO_URL


def test_poprawna_rejestracja(driver):
    login = unikalny_login()
    zarejestruj(driver, login=login)    # same klasy poprawne
    oczekuj_sukcesu(driver)
    driver.get(f"{SKLEPTO_URL}/admin.php")
    wiersz = driver.find_element(
        By.CSS_SELECTOR, f"#uzytkownicy tr[data-login='{login}']")
    assert wiersz.find_element(By.CLASS_NAME, "wiek").text == "30"


@pytest.mark.parametrize("login", [
    pytest.param("ab", id="za-krotki"),
    pytest.param("a" * 21, id="za-dlugi"),
    pytest.param(
        "Kowalski",
        id="wielkie-litery",
        marks=pytest.mark.xfail(reason="DEF-REJ-01", strict=True),
    ),
    pytest.param("nowy-user", id="myslnik"),
    pytest.param("nowy user", id="spacja"),
    pytest.param("żółw_123", id="polskie-litery"),
    pytest.param("", id="pusty"),
])
def test_login_niepoprawny(driver, login):
    zarejestruj(driver, login=login)
    oczekuj_bledu(driver, "login")


def test_login_zajety(driver):
    zarejestruj(driver, login="jan")    # konto z danych startowych
    oczekuj_bledu(driver, "login", "Login jest już zajęty.")


def test_unikalnosc_loginu(driver, czysta_baza):
    zarejestruj(driver, login="nowy_user")
    oczekuj_sukcesu(driver)
    zarejestruj(driver, login="nowy_user", email="inny@example.com")
    oczekuj_bledu(driver, "login", "Login jest już zajęty.")


@pytest.mark.parametrize("email", [
    pytest.param("jan.example.com", id="bez-malpy"),
    pytest.param("jan@", id="bez-domeny"),
    pytest.param("@example.com", id="bez-nazwy"),
    pytest.param("jan@@example.com", id="dwie-malpy"),
    pytest.param("", id="pusty"),
])
def test_email_niepoprawny(driver, email):
    zarejestruj(driver, email=email)
    oczekuj_bledu(driver, "email")


@pytest.mark.parametrize(
    "wiek",
    [
        pytest.param("10", id="za-mlody"),
        pytest.param("120", id="za-stary"),
        pytest.param("18.5", id="niecalkowity"),
        pytest.param("abc", id="tekst"),
        pytest.param("", id="pusty"),
    ],
)
def test_wiek_niepoprawny(driver, wiek):
    zarejestruj(driver, wiek=wiek)
    oczekuj_bledu(driver, "wiek")


@pytest.mark.parametrize("haslo", [
    pytest.param("Hasl1", id="za-krotkie"),
    pytest.param("Haslo" + "1" * 20, id="za-dlugie"),
    pytest.param("HasloHaslo", id="bez-cyfry"),
    pytest.param("12345678", id="bez-litery"),
    pytest.param("", id="puste"),
])
def test_haslo_niepoprawne(driver, haslo):
    zarejestruj(driver, haslo=haslo)    # haslo2 = to samo hasło
    oczekuj_bledu(driver, "haslo")


def test_hasla_rozne(driver):
    zarejestruj(driver, haslo="Haslo123", haslo2="Haslo124")
    oczekuj_bledu(driver, "haslo2")


def test_brak_regulaminu(driver):
    zarejestruj(driver, regulamin=False)
    oczekuj_bledu(driver, "regulamin")


def test_przegladarka_filtruje_litery_w_polu_wiek(driver):
    driver.get(f"{SKLEPTO_URL}/rejestracja.php")
    wiek = driver.find_element(By.ID, "wiek")
    assert wiek.get_attribute("type") == "number"
    wiek.send_keys("abc")
    assert wiek.get_property("value") == ""   # walidacja klienta