# Od zapytania do gotowej oferty

Formularz → sprawdzenie danych → zapis zapytania → szkic oferty → decyzja właściciela → wysyłka do klienta.

## Uruchomienie

1. Zaimportuj `workflow.json` do nieaktywnego workflow. Uzupełnij wszystkie pola z tabeli poniżej.
2. Utwórz arkusz `Leads` z nagłówków pliku `dane_testowe/Leads.csv`. Nie zmieniaj nazw kolumn.
3. W `Model settings` wklej model oraz zatwierdzony szablon firmy: zakres usługi, cennik, ograniczenia i dane kontaktowe. Brak ceny ma prowadzić do pytania, nie do wymyślenia kwoty.
4. Połącz istniejący backend formularza z adresem produkcyjnym węzła `Lead form`. Wysyłaj JSON jak w `lead_valid.json`, z unikalnym `request_id`. To identyfikator zgłoszenia, zachowywany przy ponowieniu. Sekret nagłówka pozostaje po stronie backendu, nigdy w JavaScript strony. Jeśli strona nie ma backendu, użyj formularza n8n lub usługi formularzy z wysyłką serwerową, dopasowując mapowanie wejścia.
5. Właściciel dostaje szkic i link do formularza decyzji. Samo otwarcie linku nie zatwierdza. Wybiera `approve` lub `reject` i zatwierdza formularz. Po 48 godzinach brak decyzji kończy się bez wysyłki.
6. Ustaw jednego wykonawcę zapisu do arkusza i serializację przyjmowania zgłoszeń. Ograniczenia współbieżności opisano w checkliście głównej.

## Co podmienić

| Placeholder | Co ustawić |
| --- | --- |
| `{{FORM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{FORM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LEAD_WEBHOOK_PATH}}` | Unikalna ścieżka przyjmowania zgłoszeń w n8n. |
| `{{LLM_CHAT_URL}}` | Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object. |
| `{{LLM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{LLM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_MODEL}}` | Identyfikator modelu udostępniony na koncie dostawcy. |
| `{{OFFER_TEMPLATE}}` | Zatwierdzony szablon firmy i tylko uzgodnione ceny oraz warunki. |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |

Sekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.

## Próby odbiorowe

- Poprawny formularz: odpowiedź 202, jeden wiersz, szkic tylko u właściciela.
- Powtórzenie tego samego ID: `already_received`, bez kolejnej oferty.
- Błędny adres lub za krótkie zapytanie: 400, bez zapisu i bez wywołania modelu.
- `reject`, brak decyzji lub błędny JSON modelu: zero maili do klienta.
- `approve`: dokładnie zatwierdzona treść do adresu z formularza. Sprawdź również kwarantannę/spam.
- Przerwij wysyłkę SMTP po oznaczeniu `sending`: nie ponawiaj automatycznie; najpierw sprawdź dostarczenie u dostawcy.

## Ograniczenia i utrzymanie

Arkusz nie zapewnia atomowej blokady między równoległymi wykonaniami. SMTP nie zapewnia exactly-once. Szkic wymaga oceny człowieka. HTTP 202 oznacza przyjęcie zgłoszenia, nie wysłanie oferty.

Codziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.
