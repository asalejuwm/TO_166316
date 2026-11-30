# Raport defektów – aplikacja SklepTO

## DEF-01: Brak niepustego atrybutu `alt` na obrazku na stronie kontaktu

* **Wymaganie:** `REQ-UI-03` (oraz `REQ-KON-01`)
* **Obszar / strona:** UI / Formularz kontaktowy (`kontakt.php`)
* **Test:** `test_contact.py::test_contact_ui_checklist` (`@pytest.mark.xfail(reason="DEF-01", strict=True)`)
* **Kroki odtworzenia:**
  1. Otwórz aplikację SklepTO (`http://localhost/sklepto/index.php`) i przejdź do zakładki **Kontakt** (`#nav-kontakt`).
  2. Sprawdź wszystkie elementy `<img>` na stronie pod kątem obecności i niepustości atrybutu `alt`.
* **Rezultat oczekiwany:** Każdy obrazek (`<img>`) na stronie ma niepusty tekst alternatywny w atrybucie `alt`.
* **Rezultat rzeczywisty:** Na stronie kontaktu występuje obrazek `<img>` z pustym atrybutem `alt` (`alt=""` lub brak wartości tekstowej).

---

## DEF-02: Sumowanie rabatów w kalkulatorze zamówienia (20% zamiast maksymalnie 15%)

* **Wymaganie:** `REQ-KAL-03`, `REQ-KAL-04`, `REQ-KAL-08`
* **Obszar / strona:** Kalkulator zamówienia (`kalkulator.php`)
* **Test:** `test_calculator.py::test_calculator_spec_example` (`@pytest.mark.xfail(reason="DEF-02", strict=True)`)
* **Kroki odtworzenia:**
  1. Otwórz stronę kalkulatora (`http://localhost/sklepto/kalkulator.php`).
  2. Wpisz wartość koszyka `150,00` (`#wartosc`).
  3. Zaznacz pole **Mam kartę stałego klienta** (`#karta`).
  4. Wpisz kod rabatowy ` student10 ` (`#kod`).
  5. Pozostaw domyślny sposób dostawy **Kurier** i kliknij **Oblicz** (`#oblicz`).
* **Rezultat oczekiwany:** Rabat wynosi `15%` (rabaty nie sumują się), koszt dostawy `0.00 zł` (darmowa dostawa przy karcie stałego klienta), a kwota do zapłaty `127.50 zł`.
* **Rezultat rzeczywisty:** Aplikacja nalicza rabat `20%` (sumując zniżkę za kartę oraz kod rabatowy), co jest niezgodne z `REQ-KAL-03`.
* ---

## DEF-03: Nieprawidłowe przyciski akcji dla zamówienia w stanie „Nowe”

* **Wymaganie:** `REQ-ZAM-04`, `REQ-ZAM-05`
* **Obszar / strona:** Zamówienia (`zamowienia.php`)
* **Test:** `test_orders.py::test_action_buttons_match_order_status` (`@pytest.mark.xfail(reason="DEF-03", strict=True)`)
* **Kroki odtworzenia:**
  1. Zaloguj się jako użytkownik `jan` (`Haslo123`) i przejdź do strony **Zamówienia** (`zamowienia.php`).
  2. Sprawdź dostępne przyciski akcji w wierszu zamówienia `#1` o statusie `Nowe`.
* **Rezultat oczekiwany:** Dla zamówienia o statusie `Nowe` dostępne są przyciski akcji zgodne z dozwolonymi przejściami (`Opłać` oraz `Anuluj`).
* **Rezultat rzeczywisty:** Dla zamówienia `#1` (`Nowe`) wyświetlane są przyciski `Wyślij` oraz `Anuluj` (brak przycisku `Opłać`, obecny przycisk `Wyślij` niedozwolony bezpośrednio ze stanu `Nowe`).
---

## DEF-04: Pusty tytuł strony (`<title>`) na stronie kontaktu

* **Wymaganie:** `REQ-UI-02` (oraz `REQ-KON-01`)
* **Obszar / strona:** UI / Formularz kontaktowy (`kontakt.php`)
* **Test:** `test_pages_menu.py::test_page_titles_and_footer_version[contact]` (`@pytest.mark.xfail(reason="DEF-04", strict=True)`)
* **Kroki odtworzenia:**
  1. Otwórz stronę kontaktu (`http://localhost/sklepto/kontakt.php`).
  2. Sprawdź zawartość elementu `<title>` / `driver.title`.
* **Rezultat oczekiwany:** Strona posiada niepusty tytuł zgodny ze wzorcem `SklepTO – <nazwa strony>` (np. `SklepTO – kontakt`).
* **Rezultat rzeczywisty:** Tytuł strony jest pusty (`""`).