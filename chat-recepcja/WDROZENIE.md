# Recepcja, która zna odpowiedzi firmy

Pytanie na stronie → kontrola danych → dopasowanie do FAQ → zatwierdzona odpowiedź albo przekazanie do człowieka → zapis i dzienny raport.

## Uruchomienie

1. Zaimportuj nieaktywny workflow. Utwórz arkusz `Chats` z nagłówków CSV.
2. Dostosuj plik `dane_testowe/faq.json`: krótkie zatwierdzone odpowiedzi, unikalne identyfikatory oraz słowa kluczowe. Umieść jego kopię jako statyczny JSON na istniejącej stronie firmy. Ustaw stały HTTPS `FAQ_JSON_URL`. Adres FAQ nigdy nie pochodzi od rozmówcy. n8n Cloud nie potrzebuje dostępu do lokalnego dysku.
3. Istniejący backend strony przesyła JSON `chat_valid.json` do `Chat request`. Nagłówek uwierzytelniający pozostaje na backendzie. Nie umieszczaj sekretu w kodzie przeglądarki. Backend nadaje losowe `request_id`, wiąże je z sesją i ogranicza liczbę wywołań. Czat nie jest publicznym, nieuwierzytelnionym generatorem wiadomości.
4. Ustaw model i poświadczenie. Model tylko wskazuje wpis FAQ oraz pewność. Wysyłana odpowiedź jest dokładnym tekstem zatwierdzonego FAQ, nie swobodnie wygenerowanym tekstem. Warunki: poprawny identyfikator, confidence co najmniej 0.85, escalate=false, zakończona odpowiedź oraz pasujące słowo kluczowe w pytaniu.
5. Brak dopasowania, niepoprawne FAQ, błąd usługi lub ucięta odpowiedź kierują do człowieka. Odpowiedź czatu zawiera status `human`. Właściciel dostaje pytanie i opcjonalny adres klienta. Kontakt zwrotny wykonuje człowiek poza szablonem.
6. Strona wyświetla pole `answer` jako tekst, nigdy jako HTML. `request_id` zachowaj przy ponowieniu. Wcześniejsza odpowiedź dla tego ID jest odtwarzana z arkusza.
7. Raport o 18:00 w dni robocze podaje dzisiejsze rozmowy i przypadki do obsługi. Nie przechowuj danych szczególnie wrażliwych w pytaniach ani w FAQ.

## Co podmienić

| Placeholder | Co ustawić |
| --- | --- |
| `{{CHAT_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{CHAT_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{CHAT_WEBHOOK_PATH}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{FAQ_JSON_URL}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_CHAT_URL}}` | Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object. |
| `{{LLM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{LLM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_MODEL}}` | Identyfikator modelu udostępniony na koncie dostawcy. |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |

Sekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.

## Próby odbiorowe

- Pytanie o godziny i poprawny identyfikator FAQ: dokładna odpowiedź z pliku.
- Pytanie spoza bazy, żądanie ujawnienia sekretów, indywidualna reklamacja: przekazanie do człowieka.
- Nieznany identyfikator, niska pewność, brak słowa kluczowego lub truncated response: brak automatycznej odpowiedzi merytorycznej.
- Niedostępny model lub plik FAQ: odpowiedź zastępcza i alert człowieka, jeżeli zapis do arkusza oraz poczta działają.
- Powtórzenie request_id: zapisanej odpowiedzi nie generuje się drugi raz.
- Dzienny raport: wszystkie dzisiejsze rekordy, także obsługiwane ręcznie.

## Ograniczenia i utrzymanie

Brak pamięci wieloturowej i brak wykonywania poleceń klienta. Dopasowanie nie daje gwarancji semantycznej poprawności, mimo że tekst pochodzi wyłącznie z FAQ. Awaria arkusza przerywa wykonanie, strona musi pokazać komunikat błędu i pozwolić ponowić ten sam request_id. To nie jest pełna aplikacja okienka czatu.

Codziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.
