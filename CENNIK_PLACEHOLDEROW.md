# Placeholdery, konta i koszty usług

Tabela dotyczy konfiguracji wszystkich pięciu szablonów. Ceny zewnętrznych usług nie są tu prognozowane: sprawdź je na koncie dostawcy przed ofertą. Stałe adresy dokumentacji w SOURCES.md nie są adresami operacyjnymi klientów.

| Placeholder | Gdzie zdobyć / co wpisać | Występowanie |
| --- | --- | --- |
| `{{BOOKING_RESPONSE_PATH}}` | Jedna ścieżka n8n dla odpowiedzi GET i POST, np. booking-response-team. | rezerwacje-przypomnienia/workflow.json |
| `{{BOOKING_RESPONSE_URL}}` | Produkcyjny adres HTTPS powyższej ścieżki, skopiowany z węzła n8n. | rezerwacje-przypomnienia/workflow.json |
| `{{BOOKING_TOKEN}}` | Losowy token danej wizyty. Generuj osobno dla każdego wpisu, nie stosuj stałego sekretu. | rezerwacje-przypomnienia/dane_testowe/booking.json<br>rezerwacje-przypomnienia/dane_testowe/cancel.json<br>rezerwacje-przypomnienia/dane_testowe/confirm.json |
| `{{CHAT_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | chat-recepcja/workflow.json |
| `{{CHAT_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | chat-recepcja/workflow.json |
| `{{CHAT_SHARED_SECRET}}` | Osobny losowy sekret backendu czatu i credential CHAT (Header Auth). | Credentials n8n, poza eksportem JSON |
| `{{CHAT_WEBHOOK_PATH}}` | Unikalna ścieżka węzła Chat request, wybrana w n8n. | chat-recepcja/workflow.json |
| `{{FAQ_JSON_URL}}` | Stały adres HTTPS zatwierdzonego pliku FAQ na istniejącej stronie firmy. | chat-recepcja/workflow.json |
| `{{FORM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | lead-to-offer/workflow.json |
| `{{FORM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | lead-to-offer/workflow.json |
| `{{FORM_SHARED_SECRET}}` | Losowy sekret między istniejącym backendem formularza i credential FORM (Header Auth). | Credentials n8n, poza eksportem JSON |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{IMAP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | faktury-ocr/workflow.json |
| `{{IMAP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | faktury-ocr/workflow.json |
| `{{IMAP_PASSWORD}}` | Hasło dedykowanej skrzynki faktur, tylko credential IMAP. | Credentials n8n, poza eksportem JSON |
| `{{INVOICE_MAILBOX}}` | Folder dedykowanej skrzynki, np. INBOX. | faktury-ocr/workflow.json |
| `{{LEAD_WEBHOOK_PATH}}` | Unikalna ścieżka przyjmowania zgłoszeń w n8n. | lead-to-offer/workflow.json |
| `{{LLM_API_KEY}}` | Sekret z konta dostawcy modelu; wpisz wyłącznie w credential LLM: nagłówek Authorization, wartość Bearer plus klucz. | Credentials n8n, poza eksportem JSON |
| `{{LLM_CHAT_URL}}` | Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json |
| `{{LLM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json |
| `{{LLM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json |
| `{{LLM_MODEL}}` | Identyfikator modelu udostępniony na koncie dostawcy. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json |
| `{{NEWSLETTER_TEMPLATE}}` | Uzgodniony układ i styl wydania, od właściciela firmy. | newsletter-automat/workflow.json |
| `{{OCR_API_KEY}}` | Sekret z konta OCR.space; credential OCR: nagłówek apikey. | Credentials n8n, poza eksportem JSON |
| `{{OCR_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | faktury-ocr/workflow.json |
| `{{OCR_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | faktury-ocr/workflow.json |
| `{{OCR_URL}}` | Endpoint POST OCR.space zgodny z wybranym planem. | faktury-ocr/workflow.json |
| `{{OFFER_TEMPLATE}}` | Zatwierdzony szablon firmy i tylko uzgodnione ceny oraz warunki. | lead-to-offer/workflow.json |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{SMS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | rezerwacje-przypomnienia/workflow.json |
| `{{SMS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | rezerwacje-przypomnienia/workflow.json |
| `{{SMS_FROM_NUMBER}}` | Numer nadawcy SMS przydzielony lub zatwierdzony na koncie Twilio. | rezerwacje-przypomnienia/workflow.json |
| `{{SMS_SEND_URL}}` | Endpoint tworzenia Messages dla konta Twilio z dokumentacji i Account SID klienta. | rezerwacje-przypomnienia/workflow.json |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. | chat-recepcja/workflow.json<br>faktury-ocr/workflow.json<br>lead-to-offer/workflow.json<br>newsletter-automat/workflow.json<br>rezerwacje-przypomnienia/workflow.json |
| `{{SMTP_PASSWORD}}` | Hasło aplikacyjne lub hasło konta pocztowego, tylko credential SMTP. | Credentials n8n, poza eksportem JSON |
| `{{TEST_PHONE}}` | Własny numer do prób, w formacie E.164. Nigdy numer klienta w pierwszym teście. | rezerwacje-przypomnienia/dane_testowe/booking.json |
| `{{TEST_UNSUBSCRIBE_URL}}` | Działający indywidualny link rezygnacji w systemie testowej listy mailingowej. | newsletter-automat/dane_testowe/subscriber.json |
| `{{TWILIO_ACCOUNT_SID}}` | Identyfikator konta z panelu Twilio, nazwa użytkownika w credential SMS (HTTP Basic Auth). | Credentials n8n, poza eksportem JSON |
| `{{TWILIO_AUTH_TOKEN}}` | Sekret z panelu Twilio, hasło w credential SMS (HTTP Basic Auth). | Credentials n8n, poza eksportem JSON |

## Poświadczenia

| Nazwa logiczna | Typ w n8n | Dane i źródło |
| --- | --- | --- |
| GOOGLE_SHEETS | Google Sheets OAuth2 API | Konto Google klienta z dostępem tylko do właściwego dokumentu. |
| SMTP | SMTP | Host, port, użytkownik i hasło od dostawcy poczty; TLS, bez ignorowania błędów certyfikatu. |
| IMAP | IMAP | Dedykowana skrzynka faktur; host, port i hasło od dostawcy poczty. |
| LLM | Header Auth | Authorization: Bearer oraz klucz dostawcy modelu. |
| OCR | Header Auth | apikey oraz klucz OCR.space. |
| FORM / CHAT | Header Auth | Własna nazwa nagłówka i osobny losowy sekret, identyczny na istniejącym backendzie. |
| SMS | Basic Auth | Twilio Account SID jako użytkownik i Auth Token jako hasło. |

ID i NAME w eksportach są odwołaniami do credential, nigdy samymi hasłami. Najprościej po imporcie wybrać utworzone poświadczenia z listy w każdym węźle. Nie wklejaj prawdziwych sekretów do tego repozytorium.

Koszty zależą od planu n8n, liczby wywołań modelu i OCR, wolumenu poczty oraz SMS. Włącz limity wydatków na kontach klienta. Klucze, linki akceptacji i tokeny rezerwacji nie powinny trafiać do publicznych logów.
