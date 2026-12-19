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
| LOG-01 | Pozytywny | Poprawne logowanie (`standard_user`) | Iteracja I |
| LOG-02 | Negatywny | Zablokowane konto (`locked_out_user`) | Iteracja I |
| LOG-03 | Negatywny (EP) | Błędne hasło | Iteracja I |
| LOG-04 | Negatywny / brzegowy | Pusty login (`""`) | Iteracja I |
| LOG-05 | Negatywny / brzegowy | Puste hasło (`""`) / oba pola puste | Iteracja I |
| LOG-06 | Pozytywny | Wylogowanie z menu bocznego | Iteracja I |
| LOG-07 | Negatywny / bezpieczeństwo | Blokada dostępu do chronionych URL bez sesji | Iteracja I |
| LOG-08 | Negatywny (EP) | Białe znaki w polu login (`"   "`) | Iteracja I |

### Katalog produktów, sortowanie i detale (`INV-01..INV-08`)
| ID | Typ / technika | Scenariusz / dane wejściowe | Status |
|---|---|---|---|
| INV-01 | Pozytywny | Sortowanie A–Z (`az`) | Iteracja II |
| INV-02 | Pozytywny | Sortowanie Z–A (`za`) | Iteracja II |
| INV-03 | Pozytywny (EP) | Sortowanie po cenie rosnąco (`lohi`) | Iteracja II |
| INV-04 | Pozytywny (EP) | Sortowanie po cenie malejąco (`hilo`) | Iteracja II |
| INV-05 | Pozytywny | Spójność danych produktu (katalog vs detale) | Iteracja II |
| INV-06 | Pozytywny | Powrót z detali (`Back to products`) z zachowaniem koszyka | Iteracja II |
| INV-07 | Pozytywny / brzegowy | Dodanie/usunięcie z katalogu (`0 -> 1 -> 0`) + trwałość po `refresh` | Iteracja II |
| INV-08 | Negatywny / `xfail` | Konto alternatywne (`problem_user` / `performance_glitch_user`) pod `WebDriverWait` | Iteracja II |

### Koszyk i proces zamówienia (`CHK-01..CHK-11`)
| ID | Typ / technika | Scenariusz / dane wejściowe | Status |
|---|---|---|---|
| CHK-01 | Pozytywny | Dodanie wielu pozycji i przejście do koszyka (badge + lista) | Iteracja II |
| CHK-02 | Pozytywny | Usunięcie pozycji z koszyka i aktualizacja stanu | Iteracja II |
| CHK-03 | Pozytywny | `Continue shopping` z zachowaniem koszyka | Iteracja II |
| CHK-04 | Negatywny / brzegowy | Pusty koszyk -> próba przejścia do checkoutu | Iteracja II |
| CHK-05 | Negatywny | Walidacja pustego `First Name` | Iteracja II |
| CHK-06 | Negatywny | Walidacja pustego `Last Name` | Iteracja II |
| CHK-07 | Negatywny | Walidacja pustego `Postal Code` | Iteracja II |
| CHK-08 | EP / AWB | Graniczne długości danych nabywcy (1 znak, standard, długi ciąg, spacje) | Iteracja II |
| CHK-09 | Pozytywny | Poprawność wyliczeń (`Item total` + `Tax` = `Total`) | Iteracja II |
| CHK-10 | Pozytywny | Finalizacja zamówienia (`Finish`) i wyczyszczenie koszyka | Iteracja II |
| CHK-11 | Ścieżka alternatywna | Anulowanie (`Cancel`) na kroku 1 / 2 i weryfikacja stanu koszyka | Iteracja II |

## Macierz pokrycia funkcjonalności
- **Logowanie i sesja:** `LOG-01`..`LOG-08`
- **Katalog i sortowanie:** `INV-01`..`INV-08`
- **Koszyk i zamówienie:** `CHK-01`..`CHK-11`

