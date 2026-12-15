## Odpowiedzi do modułu `formularz.py` (B4)

1. **Porównanie `POPRAWNE` i `KOMUNIKATY` ze specyfikacją:**
  - `POPRAWNE` zawiera zestaw danych spełniających wszystkie reguły specyfikacji (poprawny e-mail, wiek z przedziału 18–99, hasło 8–20 znaków z literą i cyfrą, zgodne `haslo2` oraz zaznaczony `regulamin`), dzięki czemu w testach klas niepoprawnych zmieniamy tylko jedno testowane pole.
  - `KOMUNIKATY` mapuje nazwy pól (`login`, `email`, `wiek`, `haslo`, `haslo2`, `regulamin`) na oczekiwane komunikaty walidacji serwera z `ul#bledy > li.blad[data-pole]`.
2. **Dlaczego `zarejestruj` zmienia typ pola `#wiek` (`type = 'text'`):**
  - Pole `<input type="number">` w przeglądarce blokuje wpisanie liter i znaków nieliczbowych po stronie klienta (HTML5). Zmiana typu na `'text'` przez JavaScript pozwala przesłać w żądaniu wartość nieliczbową (np. `"abc"`) i przetestować walidację po stronie serwera.
3. **Co robi `dane.setdefault("login", unikalny_login())`:**
  - Jeśli w słowniku `zmiany` nie podano własnej wartości dla klucza `"login"`, funkcja automatycznie wstawia unikalny login (np. z timestampem/licznikiem). Dzięki temu testy, które nie badają pola `login`, nie kolidują ze sobą w bazie i nie powodują błędu zajętego loginu przy wielokrotnym uruchamianiu.
4. **Dlaczego `oczekuj_bledu` wymaga dokładnie jednego błędu:**
  - W testowaniu klas równoważności stosujemy podejście *one-at-a-time* — wszystkie pozostałe pola wypełnione są poprawnymi danymi z `POPRAWNE`. Jeśli po wysłaniu formularza pojawi się więcej niż jeden błąd lub błąd dla innego pola, oznacza to usterkę walidacji (np. odrzucanie poprawnych danych domyślnych lub błędny atrybut `data-pole`).

# Rejestracja SklepTO – klasy równoważności i wartości brzegowe (do uzupełnienia)

Specyfikacja: login 3–20 znaków `[a-z0-9_]`, unikalny; e-mail poprawny; wiek – liczba całkowita 18–99;
hasło 8–20 znaków, co najmniej jedna litera i jedna cyfra; hasła identyczne; regulamin zaznaczony.

## 1. Klasy równoważności (EP)

| Pole | Klasy poprawne (reprezentant) | Klasy niepoprawne (reprezentant) |
|---|---|---|
| login | **P1:** 3–20 znaków `[a-z0-9_]`, unikalny (`"user_123"`) | **N1:** pusty (`""`); **N2:** za krótki < 3 zn. (`"ab"`); **N3:** za długi > 20 zn. (`"a" * 21`); **N4:** wielkie litery (`"User123"`); **N5:** niedozwolone znaki specjalne (`"user-123"`); **N6:** zajęty login w bazie (`"jan"`) |
| e-mail | **P2:** poprawny format adresu (`"jan.kowalski@example.com"`) | **N7:** pusty (`""`); **N8:** brak znaku `@` (`"jankowalski.example.com"`); **N9:** brak poprawnej domeny po `@` (`"jan@"`) |
| wiek | **P3:** liczba całkowita z przedziału 18–99 (`"25"`) | **N10:** pusty (`""`); **N11:** nie liczba (`"abc"`); **N12:** liczba niecałkowita (`"25.5"`); **N13:** poniżej minimum < 18 (`"16"`); **N14:** powyżej maksimum > 99 (`"105"`) |
| hasło | **P4:** 8–20 znaków, min. 1 litera i 1 cyfra (`"Haslo123"`) | **N15:** pusty (`""`); **N16:** za krótkie < 8 zn. (`"Haslo1"`); **N17:** za długie > 20 zn. (`"Haslo1234567890123456"`); **N18:** brak cyfry (`"HasloTestowe"`); **N19:** brak litery (`"12345678"`) |
| haslo2 | **P5:** identyczne z `haslo` (`"Haslo123"`) | **N20:** inne niż `haslo` (`"InneHaslo123"`) |
| regulamin | **P6:** zaznaczony (`True`) | **N21:** niezaznaczony (`False`) |

Liczba przypadków testowych: 22 (1 wspólny dla P1–P6 + 21 dla N1–N21)  Pokrycie EP: 27 / 27 = 100 %

## 2. AWB – wiek (klasa poprawna 18–99)

| Wariant | Wartości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | `17`, `18`, `99`, `100` | `17` -> błąd, `18` -> OK, `99` -> OK, `100` -> błąd |
| 3-punktowa | `17`, `18`, `19`, `98`, `99`, `100` | `17` -> błąd, `18` -> OK, `19` -> OK, `98` -> OK, `99` -> OK, `100` -> błąd |

## 3. AWB – długość loginu (3–20)

| Wariant | Długości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | `2`, `3`, `20`, `21` | `2` -> błąd, `3` -> OK, `20` -> OK, `21` -> błąd |
| 3-punktowa | `2`, `3`, `4`, `19`, `20`, `21` | `2` -> błąd, `3` -> OK, `4` -> OK, `19` -> OK, `20` -> OK, `21` -> błąd |

## 4. AWB – długość hasła (8–20)

| Wariant | Długości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | `7`, `8`, `20`, `21` | `7` -> błąd, `8` -> OK, `20` -> OK, `21` -> błąd |
| 3-punktowa | `7`, `8`, `9`, `19`, `20`, `21` | `7` -> błąd, `8` -> OK, `9` -> OK, `19` -> OK, `20` -> OK, `21` -> błąd |

## 5. Wyniki testów

| Test (id)                                       | Wynik na Twoim SklepTO (PASS/FAIL) | Uwagi |
|-------------------------------------------------|---|---|
| `test_poprawna_rejestracja`                     | PASS | Konto utworzone, widoczne w `admin.php` z wiekiem `30` |
| `test_login_niepoprawny[za-krotki]`             | PASS | Odrzucone przez walidację pola `login` |
| `test_login_niepoprawny[za-dlugi]`              | PASS | Odrzucone przez walidację pola `login` |
| `test_login_niepoprawny[wielkie-litery]`        | FAIL | Aplikacja utworzyła konto dla `"Kowalski"` zamiast zgłosić błąd walidacji `[a-z0-9_]` |
| `test_login_niepoprawny[myslnik]`               | PASS | Odrzucone przez walidację pola `login` |
| `test_login_niepoprawny[spacja]`                | PASS | Odrzucone przez walidację pola `login` |
| `test_login_niepoprawny[polskie-litery]`        | PASS | Odrzucone przez walidację pola `login` |
| `test_login_niepoprawny[pusty]`                 | PASS | Odrzucone przez walidację pola `login` |
| `test_login_zajety`                             | PASS | Zwrócono komunikat `"Login jest już zajęty."` |
| `test_unikalnosc_loginu`                        | PASS | Druga próba z tym samym loginem odrzucona |
| `test_email_niepoprawny[bez-malpy]`             | PASS | Odrzucone przez walidację pola `email` |
| `test_email_niepoprawny[bez-domeny]`            | PASS | Odrzucone przez walidację pola `email` |
| `test_email_niepoprawny[bez-nazwy]`             | PASS | Odrzucone przez walidację pola `email` |
| `test_email_niepoprawny[dwie-malpy]`            | PASS | Odrzucone przez walidację pola `email` |
| `test_email_niepoprawny[pusty]`                 | PASS | Odrzucone przez walidację pola `email` |
| `test_wiek_niepoprawny[za-mlody]`               | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_niepoprawny[za-stary]`               | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_niepoprawny[niecalkowity]`           | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_niepoprawny[tekst]`                  | PASS | Odrzucone przez walidację serwera po zmianie `type="text"` |
| `test_wiek_niepoprawny[pusty]`                  | PASS | Odrzucone przez walidację pola `wiek` |
| `test_haslo_niepoprawne[za-krotkie]`            | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_niepoprawne[za-dlugie]`             | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_niepoprawne[bez-cyfry]`             | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_niepoprawne[bez-litery]`            | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_niepoprawne[puste]`                 | PASS | Odrzucone przez walidację pola `haslo` |
| `test_hasla_rozne`                              | PASS | Odrzucone przez walidację pola `haslo2` |
| `test_brak_regulaminu`                          | PASS | Odrzucone przez walidację pola `regulamin` |
| `test_przegladarka_filtruje_litery_w_polu_wiek` | PASS | Pole `type="number"` w przeglądarce ignoruje `"abc"` |
| `test_wiek_2p[17]`                              | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_2p[18]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_2p[99]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_2p[100]`                             | FAIL | Aplikacja utworzyła konto dla wieku `100` zamiast zgłosić błąd walidacji (`18–99`) |
| `test_wiek_3p[17]`                              | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_3p[18]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_3p[19]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_3p[98]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_3p[99]`                              | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_3p[100]`                             | FAIL | Aplikacja utworzyła konto dla wieku `100` zamiast zgłosić błąd walidacji (`18–99`) |
| `test_login_dlugosc_2p[2]`                      | PASS | Odrzucone przez walidację pola `login` |
| `test_login_dlugosc_2p[3]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_2p[20]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_2p[21]`                     | PASS | Odrzucone przez walidację pola `login` |
| `test_login_dlugosc_3p[2]`                      | PASS | Odrzucone przez walidację pola `login` |
| `test_login_dlugosc_3p[3]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_3p[4]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_3p[19]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_3p[20]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_login_dlugosc_3p[21]`                     | PASS | Odrzucone przez walidację pola `login` |
| `test_haslo_dlugosc_2p[7]`                      | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_dlugosc_2p[8]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_2p[20]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_2p[21]`                     | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_dlugosc_3p[7]`                      | PASS | Odrzucone przez walidację pola `haslo` |
| `test_haslo_dlugosc_3p[8]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_3p[9]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_3p[19]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_3p[20]`                     | PASS | Rejestracja zakończona sukcesem |
| `test_haslo_dlugosc_3p[21]`                     | PASS | Odrzucone przez walidację pola `haslo` |
| `test_wiek_z_csv[EP-poprawny]`                  | PASS | Rejestracja zakończona sukcesem (`30`) |
| `test_wiek_z_csv[EP-ponizej]`                   | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_z_csv[EP-powyzej]`                   | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_z_csv[EP-niecalkowity]`              | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_z_csv[EP-tekst]`                     | PASS | Odrzucone przez walidację serwera |
| `test_wiek_z_csv[EP-pusty]`                     | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_z_csv[AWB-17]`                       | PASS | Odrzucone przez walidację pola `wiek` |
| `test_wiek_z_csv[AWB-18]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_z_csv[AWB-19]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_z_csv[AWB-98]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_z_csv[AWB-99]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_wiek_z_csv[AWB-100]`                      | FAIL | Aplikacja utworzyła konto dla wieku `100` zamiast zgłosić błąd walidacji (`18–99`) |
| `test_login_z_csv[EP-poprawny]`                 | PASS | Rejestracja zakończona sukcesem (`csv_poprawny_1`) |
| `test_login_z_csv[EP-za-krotki]`                | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[EP-za-dlugi]`                 | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[EP-wielkie-litery]`           | FAIL | Aplikacja utworzyła konto dla `"NowyUzytkownik"` zamiast zgłosić błąd walidacji `[a-z0-9_]` |
| `test_login_z_csv[EP-myslnik]`                  | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[EP-spacja]`                   | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[EP-polskie-litery]`           | FAIL | W CSV podano `"csv_zolw_1"` (bez znaków diakrytycznych), więc aplikacja przyjęła login jako poprawny — błąd danych testowych w CSV |
| `test_login_z_csv[EP-kropka]`                   | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[EP-pusty]`                    | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[AWB-2]`                       | PASS | Odrzucone przez walidację pola `login` |
| `test_login_z_csv[AWB-3]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_login_z_csv[AWB-4]`                       | PASS | Rejestracja zakończona sukcesem |
| `test_login_z_csv[AWB-19]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_login_z_csv[AWB-20]`                      | PASS | Rejestracja zakończona sukcesem |
| `test_login_z_csv[AWB-21]`                      | PASS | Odrzucone przez walidację pola `login` |

Porównanie 2p vs 3p – czy wariant 3-punktowy wykrył coś więcej? Dlaczego?

Wariant 3-punktowy w tym przebiegu nie wykrył dodatkowego defektu ponad wariant 2-punktowy — oba wykazały ten sam błąd dla wieku `100` (`FAIL`). 

## Porównanie technik (B9)

1. **Które awarie wykryły testy EP, a które tylko AWB?**
   * **Testy EP** wykryły akceptację wielkich liter w polu `login` (`test_login_niepoprawny[wielkie-litery]` dla `"Kowalski"`). Z kolei w testach EP dla wieku użyto reprezentantów klas niepoprawnych `10` i `120` — w Twoim przebiegu `120` zostało odrzucone, więc sam zestaw EP nie uchwycił błędu na progu `100`.
   * **Tylko testy AWB** wykryły akceptację wieku `100` (tuż za górną granicą poprawnego przedziału `18–99`), ponieważ badają dokładnie wartości brzegowe i punkty sąsiednie, a nie odległe reprezentanty klas.

2. **Czy AWB 3p wykryła coś, czego nie wykryła 2p? Dlaczego?**
   * Nie — w tym przebiegu AWB 3p nie wykryła dodatkowego błędu względem AWB 2p (oba warianty wykryły ten sam błąd dla `wiek = 100`).
   * Punkty środkowe/sąsiednie w 3p (np. `19` i `98` dla wieku oraz `4` i `19` dla długości loginu i hasła) nie ujawniły dodatkowej usterki, ponieważ walidacja na tych wartościach działała poprawnie; 3p pomaga głównie wtedy, gdy błąd występuje tuż obok samego brzegu lub gdy reguła ma niestandardowy warunek w sąsiedztwie granicy.

3. **Ile testów ma zestaw 2p, a ile 3p?**
   * W `test_rejestracja_awb.py` każdy z 3 pól (`wiek`, długość `login`, długość `haslo`) ma 4 punkty w wariancie 2p i 6 punktów w wariancie 3p.
   * Łącznie zestaw **2p** ma **12 testów** (`3 × 4`), a zestaw **3p** ma **18 testów** (`3 × 6`) — razem **30 testów** w module AWB.

4. **Czy testy z CSV potwierdziły wyniki testów z list?**
   * Tak — dla spójnych danych potwierdziły ten sam obraz: `test_wiek_z_csv[AWB-100]` potwierdził błąd akceptacji wieku `100` (jak `test_wiek_2p[100]` i `test_wiek_3p[100]`), a `test_login_z_csv[EP-wielkie-litery]` potwierdził błąd akceptacji wielkich liter w loginie (jak `test_login_niepoprawny[wielkie-litery]`).
   * Wyjątkiem był `test_login_z_csv[EP-polskie-litery]`, gdzie w pliku `login.csv` znalazła się wartość ASCII `csv_zolw_1` bez polskich znaków diakrytycznych — to błąd danych w CSV, a nie sprzeczność z zachowaniem aplikacji.

5. **Który test jest najmniejszym dowodem każdej awarii?**
   * **Awaria 1 (wielkie litery w `login`):** `test_rejestracja_ep.py::test_login_niepoprawny[wielkie-litery]` (pojedynczy przypadek z loginem `"Kowalski"`).
   * **Awaria 2 (wiek `100` poza zakresem `18–99`):** `test_rejestracja_awb.py::test_wiek_2p[100]` (najmniejszy 2-punktowy zestaw brzegowy wskazujący dokładnie próg `100`).
