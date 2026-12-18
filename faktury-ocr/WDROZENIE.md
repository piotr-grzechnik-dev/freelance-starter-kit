# Faktury w jednym rejestrze

Dedykowana skrzynka → załączniki → odczyt dokumentu → kontrola pól → arkusz → alerty terminów i zestawienie miesiąca.

## Uruchomienie

1. Zaimportuj nieaktywny workflow. Podłącz osobną skrzynkę IMAP przeznaczoną do faktur. W `Invoice mailbox` wybierz folder. Wiadomości są oznaczane jako przeczytane przy odbiorze, więc kontroluj również nieudane wykonania n8n.
2. Utwórz arkusz `Invoices` z nagłówkami `dane_testowe/Invoices.csv`. Status `pending` oznacza oczekiwanie na płatność, `paid` ustawiaj po potwierdzeniu płatności poza tym szablonem. `review_required=yes` przypomina o ręcznej weryfikacji odczytu.
3. Załóż konto OCR.space i dobierz plan do wielkości oraz liczby stron dokumentów. Ustaw jego endpoint POST i credential nagłówka `apikey`. Nie używaj publicznego klucza demonstracyjnego. PDF, PNG i JPEG są obsługiwane; inne typy trafiają do ręcznej oceny. To nie jest skaner antywirusowy.
4. Ustaw model obsługujący format Chat Completions z JSON Object oraz credential `Authorization: Bearer …`. Obie usługi dostaną treść dokumentów, OCR także plik. Uzgodnij zakres danych z klientem przed podłączeniem jego skrzynki.
5. `Separate attachments` zachowuje oryginalną nazwę pola binarnego. `Attachment` wybiera jedyny klucz danego elementu; żądanie OCR wysyła właśnie to pole. Nie zmieniaj go na stałe `data`.
6. Harmonogram: dni robocze 08:00, faktury zaległe i płatne w ciągu 3 dni. Dnia 1 miesiąca o 08:00 zestawienie dokumentów ODEBRANYCH w poprzednim miesiącu. Strefa `Europe/Warsaw`. Kwoty pozostają przy swoich walutach, brak sumowania PLN z EUR.

## Co podmienić

| Placeholder | Co ustawić |
| --- | --- |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{IMAP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{IMAP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{INVOICE_MAILBOX}}` | Folder dedykowanej skrzynki, np. INBOX. |
| `{{LLM_CHAT_URL}}` | Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object. |
| `{{LLM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{LLM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_MODEL}}` | Identyfikator modelu udostępniony na koncie dostawcy. |
| `{{OCR_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{OCR_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{OCR_URL}}` | Endpoint POST OCR.space zgodny z wybranym planem. |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |

Sekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.

## Próby odbiorowe

- Wyślij `invoice_demo.pdf` jako załącznik na testową skrzynkę. Nazwy i liczby są fikcyjne. Sprawdź jeden wiersz oraz mail właściciela.
- Wyślij mail z dwoma plikami: każdy ma osobny identyfikator. Powtórz wiadomość z tym samym Message-ID: brak drugiego wiersza dla tego samego załącznika.
- Niepoprawny NIP, suma, data lub zakończenie odpowiedzi modelu: `needs_review`, bez uznania odczytu za poprawny.
- Przy braku załącznika: nic nie jest księgowane. Błąd usługi: wykonanie n8n ma być błędne, nie udawać sukcesu.
- Ręcznie ustaw termin testowej faktury na jutro, uruchom gałąź dzienną; potem status `paid`, alert ma zniknąć.
- Gałąź miesięczna: porównaj listę z datami `received_at` poprzedniego miesiąca.

## Ograniczenia i utrzymanie

To rejestr do sprawdzenia, nie księgowość ani system płatności. Kontrola NIP bada tylko sumę kontrolną, nie rejestr podatników. Krajowe faktury bez poprawnego NIP i korekty z ujemnymi kwotami trafiają do ręcznej oceny. OCR poprzedza kontrolę duplikatu, więc ponowny mail może ponownie zużyć usługę OCR. Przesłanie tej samej faktury z nowym Message-ID wymaga kontroli człowieka.

Codziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.
