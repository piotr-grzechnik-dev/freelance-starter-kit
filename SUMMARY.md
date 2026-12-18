# Przebieg prac

Projekt niezależny, pisany od zera. Wykorzystano wyłącznie publiczną dokumentację
n8n i opisy jego standardowych węzłów. Brak kont klientów, sekretów oraz wywołań
poczty, modeli i arkuszy. Eksporty są nieaktywne.

## M1: T1 oferty i T2 faktury

Zakończono 2026-12-17, 20:57 UTC. T1: 22 węzły; T2: 29 węzłów.
Oba foldery zawierają workflow, instrukcję wdrożenia, kartę sprzedażową,
nagłówki arkuszy i dane testowe. T2 ma także własny przykładowy plik PDF.

Walidacja JSON, połączeń, odwołań, placeholderów, nazw oraz wersji węzłów:
**2/2 przeszły**. **23 asercje zachowania**, **59 wyrażeń** parsuje się w Node.js.
Próby obejmują błędne adresy, odrzucenie uciętej odpowiedzi, sumę faktury, datę,
NIP, typ załącznika i nieudany OCR. Nie wykonują zdalnych operacji.

Oferty wymagają wysłania formularza decyzji, samo GET linku nie zatwierdza.
Brak decyzji po 48 godzinach nie wysyła oferty. Niepewna wysyłka pozostaje do
ręcznego sprawdzenia. Arkusze otrzymują RAW, aby treść klienta nie stała się formułą.

Zgodność sprawdzona z publicznymi źródłami oznaczonymi tagiem `n8n@3.6.6`.
Oficjalny changelog wskazuje 3.6.6 jako stable w dniu weryfikacji. Nie użyto
nowszych wersji węzłów z gałęzi master, jeżeli nie występują w tym wydaniu.

Próba `npx --yes --package=n8n@3.6.6 n8n --version` z Node 24.21.0 zakończyła
się `ENOTFOUND registry.npmjs.org` w środowisku agenta. Lokalny import n8n nie
został wykonany. Zastosowano dozwoloną w briefie walidację strukturalną oraz
porównanie z publicznymi definicjami węzłów. To nie jest test integracji usług.

Ograniczenia: Sheets nie oferuje atomowej rezerwacji; odbiór i zapis wymagają
jednego wykonawcy. SMTP nie zapewnia exactly-once. Odczyt faktury wymaga oceny
człowieka, nie oznacza księgowania ani płatności. **Brama M1 zaliczona.**

## M2: T3 newsletter i T4 recepcja

Zakończono 2026-12-17, 20:59 UTC. T3: 27 węzłów; T4: 23 węzły.
Oba foldery mają instrukcje, karty sprzedażowe, próbki i nagłówki arkuszy.

Walidacja wszystkich gotowych eksportów: **4/4 przeszły**. **36 asercji zachowania**,
**111 wyrażeń** parsuje się. T3 używa notatek z arkusza i SMTP, czyli wariantów
wprost dopuszczonych w briefie. Każdy odbiorca wymaga zgody, aktywnego statusu
oraz działającego linku rezygnacji. Akceptacja dotyczy konkretnego szkicu.

T4 wczytuje firmowy plik FAQ z jego stałego adresu, a model tylko wybiera wpis.
Klient otrzymuje tekst z zatwierdzonego FAQ. Nieznany wpis, niska pewność,
brak słowa kluczowego, błędna odpowiedź i niedostępna usługa kierują do człowieka.
Próby obejmują wymienione granice. Zapis i dzienny raport korzystają z arkusza.

Ograniczenia: trzeba podłączyć istniejący mechanizm wypisu z newslettera oraz
backend strony/czatu. Nie wykonano integracji z kontami usług. **Brama M2 zaliczona.**

## M3: T5 rezerwacje i elementy wspólne

Zakończono 2026-12-17, 21:07 UTC.
T5: 39 węzłów, etap 24h/2h, ponowny odczyt przed wysyłką, SMTP lub SMS,
formularz GET bez zmiany stanu, chroniona tokenem odpowiedź POST i poranny grafik.

Dodano README EN, ofertę i checklistę PL, zbiorczą tabelę **43 placeholderów**,
rejestr publicznych definicji węzłów oraz narzędzie lokalnej konfiguracji.
Walidacja wszystkich pięciu szablonów: **5/5 przeszły**. **54 asercje zachowania**,
**147 wyrażeń** parsuje się; **12 testów unittest przeszło**.

Przegląd parametrów wykrył istotny szczegół standardowego Edit Fields 3.5:
zachowanie pliku wymaga includeOtherFields=true i stripBinary=false. Ustawiono
to jawnie w Attachment oraz dodano regresję. Dopasowano wersję warunków IF 2.4
i miesięczne filtrowanie dat do lokalnych granic miesiąca, zamiast miesiąca UTC.
Ponownie sprawdzono wszystkie gotowe szablony.

Ograniczenia T5: brak własnego kalendarza; źródłem jest arkusz. Potwierdzenie
wysyłki jest akceptacją dostawcy. Niepewne wysyłki wymagają sprawdzenia. GET nie
zmienia rezerwacji, zły token nie prowadzi do zapisu, potwierdzenie nie przywraca
anulowanego terminu. **Brama M3 zaliczona.**

## M4: Przegląd końcowy i pakowanie

Zakończono **2026-12-17T21:09:38+00:00**. Wszystkie cztery kamienie wykonano w kolejności.

- **5/5 kompletnych folderów**, łącznie 140 standardowych węzłów n8n. Zero Code nodes.
- Walidacja JSON, nazw i wersji węzłów, referencji, połączeń, dokumentacji i tabeli
  placeholderów: **przeszła**. Nagłówki CSV pokrywają wszystkie mapowane kolumny.
- **55 asercji zachowania**, **147 wyrażeń** parsuje się. Dodatkowe **12 testów
  unittest przeszło**. Ruff i kontrola białych znaków Git: czysto.
- Odtworzenie eksportów z buildera: wszystkie pięć plików identyczne bajtowo.
- Podstawienie placeholderów, także zagnieżdżonych wartości JSON: **5/5 przeszło**.
- Skan źródeł, instrukcji i eksportów: brak nazw poprzednich projektów, prywatnych
  ścieżek i wzorców kluczy. Eksporty nie zawierają rzeczywistych adresów usług ani
  klientów. Publiczne linki referencyjne znajdują się w SOURCES.md i rejestrze węzłów.
- Wszystkie karty sprzedażowe przeszły kontrolę zakazanych, niewyjaśnionych terminów
  technicznych. Dokumentacja wdrożeniowa pozostaje po polsku, README po angielsku.
- Końcowe kontrole Python: 3.14.8 na macOS; wyrażenia: Node
  v20.20.1. Systemowe python3 okazało się starsze i nie
  obsługiwało pairwise; builder i końcową walidację wykonano na Python 3.14.8.
  README wymaga Python 3.11+ dla narzędzi autorskich.

Import n8n pozostaje **niewykonany** z powodu wskazanego wcześniej ograniczenia
npm. Nie przedstawiam walidacji strukturalnej jako udanego importu. W README jest
polecenie izolowanego importu; instrukcje każdego produktu zawierają scenariusze
prób na kontach testowych. Nie wysłano maili/SMS, nie wywołano modeli ani OCR,
nie włączono żadnego workflow. **Brama M4 zaliczona w wariancie strukturalnym
przewidzianym w briefie.**

Wyniki maszynowe: validation/RESULTS.json. Sumy eksportów:
validation/export_hashes.json. Repo lokalne i ZIP są przygotowane do przeglądu;
nie opublikowano ich na GitHub i nie wdrożono u klienta.

## Przygotowanie publikacji, 2026-12-18

- Dodano CI z istniejącą walidacją eksportów, kontrolą wyrażeń i testami
  jednostkowymi oraz Ruff. Zadanie używa Python 3.12 i Node.js 24 na Ubuntu.
- Dodano badge, uzasadnienie projektu, sekcję autora, licencję i changelog.
  Uzupełniono reguły ignorowania środowisk, archiwów i lokalnej konfiguracji.
- Uruchomiono dokładne komendy z CI lokalnie: **5/5 workflow**, **147 wyrażeń**,
  **55 asercji zachowania**, **12 testów unittest**, Ruff bez błędów.
- Środowisko lokalne: macOS, Python 3.14.8, Node.js 24.21.0, Ruff 0.17.8.
  Instalacja narzędzia lint korzystała z obecnego środowiska bez sieci.
  Testy na Python 3.12 i zdalne uruchomienie Actions pozostają do potwierdzenia.
- YAML sprawdzono parserem Ruby Psych, sprawdzono triggery, uprawnienia
  i dokładną listę komend. Treść eksportów, narzędzi i testów jest niezmieniona.
- Skan 64 tekstowych plików publikacyjnych: zero dopasowań dla wykluczonych
  odniesień, prywatnych ścieżek bezwzględnych, kluczy prywatnych, typowych
  formatów tokenów i danych uwierzytelniających w adresach. Pominięto ignorowane
  zależności, cache i metadane Git. To skan określonych wzorców, nie gwarancja
  wykrycia każdego możliwego formatu sekretu.
- Do podmiany przed publikacją: `piotr-grzechnik-dev` i `https://github.com/piotr-grzechnik-dev` w README.
  Znaczniki konfiguracji klientów pozostają w szablonach zgodnie z ich przeznaczeniem.
  Nie wykonano push ani rzeczywistego importu n8n. Dotychczasowy zakres weryfikacji
  integracji pozostaje bez zmian.

Recorded at: 2026-12-18T05:49:35+00:00.
