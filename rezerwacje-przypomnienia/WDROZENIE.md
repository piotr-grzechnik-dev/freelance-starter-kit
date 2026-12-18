# Przypomnienia o wizytach i gotowy grafik

Arkusz rezerwacji → przypomnienie dzień i dwie godziny przed wizytą → potwierdzenie lub odwołanie → aktualizacja i poranny grafik.

## Uruchomienie

1. Zaimportuj workflow bez aktywowania. Utwórz `Bookings` i `ReminderLog` z nagłówków CSV. Arkusz jest źródłem rezerwacji, co stanowi jeden z wariantów briefu. Jeżeli firma używa kalendarza, istniejąca integracja musi aktualizować ten arkusz; adapter kalendarza nie jest częścią eksportu.
2. Każda rezerwacja ma unikalne `id`, nazwę klienta, usługę, `start_at` w ISO8601 z przesunięciem strefy, status `pending` lub `confirmed` i kanał `email` albo `sms`. Dla email wymagany poprawny adres, dla SMS numer w E.164, np. plus i kod kraju. Jeden wpis wybiera jeden kanał.
3. Pole `token` to osobny losowy sekret dla każdej rezerwacji, 32–128 znaków URL-safe. Wygeneruj go przy tworzeniu rezerwacji, np. `python3 -c "import secrets; print(secrets.token_urlsafe(32))"`. Nie używaj numeru telefonu, ID wykonania ani stałego wspólnego tokenu. Token trafia tylko do klienta i chronionego arkusza. Zmień go przy nowej rezerwacji lub ujawnieniu linku.
4. W obu węzłach webhook ustaw tę samą unikalną ścieżkę `BOOKING_RESPONSE_PATH`, GET i POST pozostają różne. Do obu ustawień `BOOKING_RESPONSE_URL` wklej produkcyjny HTTPS adres tej ścieżki z n8n. Formularz ma absolutny adres, aby działał również wewnątrz zabezpieczonej ramki odpowiedzi n8n.
5. GET tylko pokazuje formularz. Zmiana następuje dopiero po POST z właściwym tokenem i decyzją. Link po terminie wizyty nie działa. Potwierdzenie nie przywraca wcześniej odwołanej wizyty. Klient widzi wynik, właściciel otrzymuje powiadomienie.
6. Przypomnienia są wybierane co 15 minut: w oknie 24–2 godziny przed wizytą etap `24h`, w ostatnich dwóch godzinach etap `2h`. Po opóźnieniu lub późnym wpisie nie nadrabiamy dwóch wiadomości naraz. Start już minął: brak przypomnienia. Przed wysyłką ponownie sprawdzany jest termin i status rezerwacji.
7. Ścieżka SMS jest przygotowana dla Twilio Messages: endpoint POST konta, poświadczenie HTTP Basic (Account SID i Auth Token) oraz zatwierdzony numer nadawcy. Jeśli używasz innego dostawcy, dopasuj pola i autoryzację według jego dokumentacji. SMTP i SMS nie mają automatycznego retry. `accepted` oznacza akceptację przez dostawcę, nie dowód odczytu ani doręczenia.
8. Codziennie o 07:00 właściciel otrzymuje dzisiejszy grafik w Europe/Warsaw. Rezerwacje odwołane nie trafiają do grafiku. Odpowiedzi aktualizują tylko status i responded_at, nie nadpisują pozostałych danych.

## Co podmienić

| Placeholder | Co ustawić |
| --- | --- |
| `{{BOOKING_RESPONSE_PATH}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{BOOKING_RESPONSE_URL}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. |
| `{{SMS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{SMS_FROM_NUMBER}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{SMS_SEND_URL}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |

Sekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.

## Próby odbiorowe

- Własna testowa rezerwacja za 23 godziny: jedna wiadomość 24h; powtórzenie przebiegu nie wysyła jej drugi raz.
- Rezerwacja za 90 minut: tylko 2h, bez zaległego 24h. Rezerwacja przeszła: nic.
- GET linku: brak zmiany statusu. POST confirm z dobrym tokenem: confirmed; POST cancel: cancelled.
- Zły token, przeszły termin, próba confirm po anulowaniu: odpowiedź błędu, zero zmiany.
- Odwołanie przed wysyłką lub zmiana terminu między odczytami: stara wiadomość pominięta.
- Testuj oba kanały wyłącznie na własnym numerze i skrzynce. Niepewne sending rozstrzygaj w panelu dostawcy.
- Poranny grafik: granice północy oraz zmiany czasu sprawdź na datach ze strefą Europe/Warsaw.

## Ograniczenia i utrzymanie

Arkusz nie jest systemem rezerwacji ani blokadą transakcyjną. Zmiana statusu już po ostatnim odczycie może wyprzedzić gotową do wysłania wiadomość. Brak gwarancji doręczenia o konkretnej sekundzie. Token daje uprawnienie do jednej rezerwacji, dlatego nie wolno przekazywać linku dalej. Przypomnienia wymagają działającej instancji n8n.

Codziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.
