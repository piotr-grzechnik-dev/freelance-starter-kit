# Newsletter gotowy do Twojej decyzji

Notatki w arkuszu → szkic wydania → akceptacja właściciela → osobne wiadomości do zapisanych osób → rejestr wysyłek.

## Uruchomienie

1. Zaimportuj workflow bez aktywowania. Utwórz zakładki `Notes`, `Editions`, `Subscribers`, `Deliveries`, z nagłówków CSV. Jako źródło wybrano arkusz z notatkami, jeden z wariantów briefu.
2. Notatka: unikalne `id`, `status=ready`, tytuł, treść, `published_at` ISO8601 z przesunięciem strefy. W każdy wtorek o 09:00 wybierane jest do 12 notatek z ostatnich 7 dni. Brak notatek kończy gałąź bez modelu i wysyłki.
3. W `Model settings` wpisz model oraz firmowy szablon. Nie umieszczaj danych odbiorców w szablonie ani w promptach. Model nie ustala listy adresatów.
4. Zarejestruj wyłącznie odbiorców, którzy chcą otrzymywać newsletter: `active=yes`, `consent=yes`, unikalne `id`, poprawny `email` oraz działający indywidualny `unsubscribe_url` HTTPS. Link wypisu musi pochodzić z istniejącego systemu listy mailingowej klienta; ten pakiet nie implementuje centrum zgód. Wypis musi zmieniać `active` na `no` w arkuszu przed następną wysyłką. Brak linku blokuje wysyłkę do danego odbiorcy.
5. Właściciel ma 24 godziny na przesłanie formularza decyzji. Treść jest zatwierdzana raz na wydanie. Lista odbiorców jest odczytywana dopiero po akceptacji. Każdy dostaje osobny mail z własnym linkiem wypisu, bez ujawniania cudzych adresów.
6. Ustaw połączenie SMTP o odpowiednich limitach. Startowy zakres: niewielka lista do około 100 odbiorców, po uzgodnieniu limitów dostawcy. Większe kampanie wymagają przystosowania do usługi wysyłkowej.
7. Status wydania `delivery_started` oznacza rozpoczęcie, nie kompletne doręczenie. Dowód akceptacji SMTP jest w `Deliveries.status=sent`, bez obietnicy odczytu ani trafienia do skrzynki głównej.

## Co podmienić

| Placeholder | Co ustawić |
| --- | --- |
| `{{FROM_EMAIL}}` | Zweryfikowany nadawca firmowej poczty. |
| `{{GOOGLE_SHEETS_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{GOOGLE_SHEETS_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_CHAT_URL}}` | Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object. |
| `{{LLM_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{LLM_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |
| `{{LLM_MODEL}}` | Identyfikator modelu udostępniony na koncie dostawcy. |
| `{{NEWSLETTER_TEMPLATE}}` | Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu. |
| `{{OWNER_EMAIL}}` | Adres osoby odpowiedzialnej za akceptację i alerty. |
| `{{SHEET_ID}}` | Identyfikator dokumentu Google Sheets z firmowego konta. |
| `{{SMTP_CREDENTIAL_ID}}` | ID credential n8n. Po imporcie wybierz własne poświadczenie. |
| `{{SMTP_CREDENTIAL_NAME}}` | Nazwa credential n8n. To odwołanie, nie hasło ani klucz. |

Sekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.

## Próby odbiorowe

- Dwie notatki z bieżącego tygodnia i jedna sprzed miesiąca: szkic wykorzystuje tylko bieżące.
- `reject` lub wygaśnięcie: brak maili do subskrybentów.
- Osoba `active=no`, `consent=no`, błędny adres lub brak linku wypisu: pominięta.
- Dwa aktywne adresy testowe: osobne wiadomości, treść zgodna z zatwierdzonym szkicem.
- Powtórzenie ID wydania: brak kolejnego wydania. Niepewna wysyłka ze statusem `sending`: kontrola dostawcy, bez ślepego ponowienia.
- Kliknij link wypisu na testowej skrzynce i sprawdź aktualizację `active=no` przed następnym testem.

## Ograniczenia i utrzymanie

Wybrano SMTP, bez adaptera MailerLite. System wypisu klienta musi być już dostępny i powiązany z arkuszem. Ręczne wznawianie części kampanii wymaga kontroli Deliveries. Arkusz nie gwarantuje atomowej rezerwacji i nie zastępuje narzędzia do dużych kampanii.

Codziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.
