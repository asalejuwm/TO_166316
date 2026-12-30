# SauceDemo – testy automatyczne (Selenium + pytest + POM)

Projekt zaliczeniowy z automatyzacji testów aplikacji demonstracyjnej
[Sauce Demo](https://www.saucedemo.com/).

## Założenia techniczne
- Python, Selenium WebDriver, `pytest`, `pytest-html`
- Wzorzec Page Object Model (`pages/`), testy (`tests/`), dane (`data/`), konfiguracja (`conftest.py`)
- Synchronizacja wyłącznie przez `WebDriverWait` (bez `time.sleep()`)
- Automatyczny zrzut ekranu do `reports/` przy niepowodzeniu testu

## Środowisko i uruchomienie

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -v --html=reports/raport.html --self-contained-html
```

## Zakres i plan testów (27 przypadków)

### Logowanie i sesja (`LOG-01..LOG-08`)
| ID | Typ / technika | Scenariusz / dane wejściowe | Status |
|---|---|---|---|
| LOG-01 | Pozytywny | Poprawne logowanie (`standard_user`) | Zaimplementowany |
| LOG-02 | Negatywny | Zablokowane konto (`locked_out_user`) | Zaimplementowany |
| LOG-03 | Negatywny (EP) | Błędne hasło | Zaimplementowany |
| LOG-04 | Negatywny / brzegowy | Pusty login (`""`) | Zaimplementowany |
| LOG-05 | Negatywny / brzegowy | Puste hasło (`""`) / oba pola puste | Zaimplementowany |
| LOG-06 | Pozytywny | Wylogowanie z menu bocznego | Zaimplementowany |
| LOG-07 | Negatywny / bezpieczeństwo | Blokada dostępu do chronionych URL bez sesji | Zaimplementowany |
| LOG-08 | Negatywny (EP) | Białe znaki w polu login (`"   "`) | Zaimplementowany |

### Katalog produktów, sortowanie i detale (`INV-01..INV-08`)
| ID | Typ / technika | Scenariusz / dane wejściowe | Status |
|---|---|---|---|
| INV-01 | Pozytywny | Sortowanie A–Z (`az`) | Zaimplementowany |
| INV-02 | Pozytywny | Sortowanie Z–A (`za`) | Zaimplementowany |
| INV-03 | Pozytywny (EP) | Sortowanie po cenie rosnąco (`lohi`) | Zaimplementowany |
| INV-04 | Pozytywny (EP) | Sortowanie po cenie malejąco (`hilo`) | Zaimplementowany |
| INV-05 | Pozytywny | Spójność danych produktu (katalog vs detale) | Zaimplementowany |
| INV-06 | Pozytywny | Powrót z detali (`Back to products`) z zachowaniem koszyka | Zaimplementowany |
| INV-07 | Pozytywny / brzegowy | Dodanie/usunięcie z katalogu (`0 -> 1 -> 0`) + trwałość po `refresh` | Zaimplementowany |
| INV-08 | Negatywny / `xfail` | Defekt sortowania na koncie `problem_user` | Zaimplementowany (`XFAIL`) |

### Koszyk i proces zamówienia (`CHK-01..CHK-11`)
| ID | Typ / technika | Scenariusz / dane wejściowe | Status |
|---|---|---|---|
| CHK-01 | Pozytywny | Dodanie wielu pozycji i przejście do koszyka (badge + lista) | Zaimplementowany |
| CHK-02 | Pozytywny | Usunięcie pozycji z koszyka i aktualizacja stanu | Zaimplementowany |
| CHK-03 | Pozytywny | `Continue shopping` z zachowaniem koszyka | Zaimplementowany |
| CHK-04 | Negatywny / brzegowy | Pusty koszyk -> próba przejścia do checkoutu (defekt UX) | Zaimplementowany |
| CHK-05 | Negatywny | Walidacja pustego `First Name` | Zaimplementowany |
| CHK-06 | Negatywny | Walidacja pustego `Last Name` | Zaimplementowany |
| CHK-07 | Negatywny | Walidacja pustego `Postal Code` | Zaimplementowany |
| CHK-08 | EP / AWB | Graniczne długości danych nabywcy (1 znak, standard, długi ciąg, spacje) | Zaimplementowany |
| CHK-09 | Pozytywny | Poprawność wyliczeń (`Item total` + `Tax` = `Total`) | Zaimplementowany |
| CHK-10 | Pozytywny | Finalizacja zamówienia (`Finish`) i wyczyszczenie koszyka | Zaimplementowany |
| CHK-11 | Ścieżka alternatywna | Anulowanie (`Cancel`) na kroku 1 / 2 i weryfikacja stanu koszyka | Zaimplementowany |

## Macierz pokrycia funkcjonalności
- **Logowanie i sesja (`tests/test_login.py`):** `LOG-01`..`LOG-08`
- **Katalog i sortowanie (`tests/test_inventory.py`):** `INV-01`..`INV-08`
- **Koszyk i zamówienie (`tests/test_checkout.py`):** `CHK-01`..`CHK-11`