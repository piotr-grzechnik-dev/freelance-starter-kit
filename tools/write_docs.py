"""Generate per-template setup inventories from each actual export."""

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS = re.compile(r"\{\{([A-Z][A-Z0-9_]+)\}\}")
SPECS = {
    "lead-to-offer": {
        "title": "Od zapytania do gotowej oferty",
        "steps": "Formularz → sprawdzenie danych → zapis zapytania → szkic oferty → decyzja właściciela → wysyłka do klienta.",
        "setup": """1. Zaimportuj `workflow.json` do nieaktywnego workflow. Uzupełnij wszystkie pola z tabeli poniżej.
2. Utwórz arkusz `Leads` z nagłówków pliku `dane_testowe/Leads.csv`. Nie zmieniaj nazw kolumn.
3. W `Model settings` wklej model oraz zatwierdzony szablon firmy: zakres usługi, cennik, ograniczenia i dane kontaktowe. Brak ceny ma prowadzić do pytania, nie do wymyślenia kwoty.
4. Połącz istniejący backend formularza z adresem produkcyjnym węzła `Lead form`. Wysyłaj JSON jak w `lead_valid.json`, z unikalnym `request_id`. To identyfikator zgłoszenia, zachowywany przy ponowieniu. Sekret nagłówka pozostaje po stronie backendu, nigdy w JavaScript strony. Jeśli strona nie ma backendu, użyj formularza n8n lub usługi formularzy z wysyłką serwerową, dopasowując mapowanie wejścia.
5. Właściciel dostaje szkic i link do formularza decyzji. Samo otwarcie linku nie zatwierdza. Wybiera `approve` lub `reject` i zatwierdza formularz. Po 48 godzinach brak decyzji kończy się bez wysyłki.
6. Ustaw jednego wykonawcę zapisu do arkusza i serializację przyjmowania zgłoszeń. Ograniczenia współbieżności opisano w checkliście głównej.
""",
        "tests": """- Poprawny formularz: odpowiedź 202, jeden wiersz, szkic tylko u właściciela.
- Powtórzenie tego samego ID: `already_received`, bez kolejnej oferty.
- Błędny adres lub za krótkie zapytanie: 400, bez zapisu i bez wywołania modelu.
- `reject`, brak decyzji lub błędny JSON modelu: zero maili do klienta.
- `approve`: dokładnie zatwierdzona treść do adresu z formularza. Sprawdź również kwarantannę/spam.
- Przerwij wysyłkę SMTP po oznaczeniu `sending`: nie ponawiaj automatycznie; najpierw sprawdź dostarczenie u dostawcy.
""",
        "limits": "Arkusz nie zapewnia atomowej blokady między równoległymi wykonaniami. SMTP nie zapewnia exactly-once. Szkic wymaga oceny człowieka. HTTP 202 oznacza przyjęcie zgłoszenia, nie wysłanie oferty.",
        "benefit": "Zapytania trafiają w jedno miejsce. Właściciel otrzymuje gotowy szkic, który może sprawdzić przed wysłaniem. Klient nie dostanie automatycznej obietnicy bez Twojej zgody.",
        "client": "Firmy usługowe i B2B, które przygotowują podobne oferty na podstawie formularzy.",
        "need": "Dostęp do formularza, firmowej poczty i arkusza oraz przykładowa zatwierdzona oferta.",
        "deliver": "Obsługa jednego formularza, jeden wzór oferty, akceptacja właściciela, zapis zgłoszeń i szkolenie.",
        "headers": {"Leads": "id,email,name,request,received_at,status,subject,draft,sent_at"},
        "fixtures": {
            "lead_valid.json": {
                "request_id": "lead-0001",
                "email": "client@example.invalid",
                "name": "Firma przykładowa",
                "request": "Proszę o ofertę sprzątania biura 100 m2.",
            },
            "lead_invalid.json": {
                "request_id": "x",
                "email": "nie-email",
                "request": "",
            },
            "draft_response.json": {
                "choices": [
                    {
                        "finish_reason": "stop",
                        "message": {
                            "content": json.dumps(
                                {
                                    "subject": "Szkic oferty",
                                    "body": "Dziękujemy za zapytanie. Zakres i cenę potwierdzi właściciel.",
                                },
                                ensure_ascii=False,
                            )
                        },
                    }
                ]
            },
        },
    },
    "faktury-ocr": {
        "title": "Faktury w jednym rejestrze",
        "steps": "Dedykowana skrzynka → załączniki → odczyt dokumentu → kontrola pól → arkusz → alerty terminów i zestawienie miesiąca.",
        "setup": """1. Zaimportuj nieaktywny workflow. Podłącz osobną skrzynkę IMAP przeznaczoną do faktur. W `Invoice mailbox` wybierz folder. Wiadomości są oznaczane jako przeczytane przy odbiorze, więc kontroluj również nieudane wykonania n8n.
2. Utwórz arkusz `Invoices` z nagłówkami `dane_testowe/Invoices.csv`. Status `pending` oznacza oczekiwanie na płatność, `paid` ustawiaj po potwierdzeniu płatności poza tym szablonem. `review_required=yes` przypomina o ręcznej weryfikacji odczytu.
3. Załóż konto OCR.space i dobierz plan do wielkości oraz liczby stron dokumentów. Ustaw jego endpoint POST i credential nagłówka `apikey`. Nie używaj publicznego klucza demonstracyjnego. PDF, PNG i JPEG są obsługiwane; inne typy trafiają do ręcznej oceny. To nie jest skaner antywirusowy.
4. Ustaw model obsługujący format Chat Completions z JSON Object oraz credential `Authorization: Bearer …`. Obie usługi dostaną treść dokumentów, OCR także plik. Uzgodnij zakres danych z klientem przed podłączeniem jego skrzynki.
5. `Separate attachments` zachowuje oryginalną nazwę pola binarnego. `Attachment` wybiera jedyny klucz danego elementu; żądanie OCR wysyła właśnie to pole. Nie zmieniaj go na stałe `data`.
6. Harmonogram: dni robocze 08:00, faktury zaległe i płatne w ciągu 3 dni. Dnia 1 miesiąca o 08:00 zestawienie dokumentów ODEBRANYCH w poprzednim miesiącu. Strefa `Europe/Warsaw`. Kwoty pozostają przy swoich walutach, brak sumowania PLN z EUR.
""",
        "tests": """- Wyślij `invoice_demo.pdf` jako załącznik na testową skrzynkę. Nazwy i liczby są fikcyjne. Sprawdź jeden wiersz oraz mail właściciela.
- Wyślij mail z dwoma plikami: każdy ma osobny identyfikator. Powtórz wiadomość z tym samym Message-ID: brak drugiego wiersza dla tego samego załącznika.
- Niepoprawny NIP, suma, data lub zakończenie odpowiedzi modelu: `needs_review`, bez uznania odczytu za poprawny.
- Przy braku załącznika: nic nie jest księgowane. Błąd usługi: wykonanie n8n ma być błędne, nie udawać sukcesu.
- Ręcznie ustaw termin testowej faktury na jutro, uruchom gałąź dzienną; potem status `paid`, alert ma zniknąć.
- Gałąź miesięczna: porównaj listę z datami `received_at` poprzedniego miesiąca.
""",
        "limits": "To rejestr do sprawdzenia, nie księgowość ani system płatności. Kontrola NIP bada tylko sumę kontrolną, nie rejestr podatników. Krajowe faktury bez poprawnego NIP i korekty z ujemnymi kwotami trafiają do ręcznej oceny. OCR poprzedza kontrolę duplikatu, więc ponowny mail może ponownie zużyć usługę OCR. Przesłanie tej samej faktury z nowym Message-ID wymaga kontroli człowieka.",
        "benefit": "Faktury nie giną w skrzynce. Otrzymujesz uporządkowaną listę dokumentów, przypomnienia o terminach i miesięczne zestawienie do sprawdzenia.",
        "client": "Małe firmy, które odbierają faktury pocztą i dziś przepisują dane ręcznie.",
        "need": "Osobna skrzynka na faktury, arkusz, przykładowe dokumenty i osoba sprawdzająca odczyt.",
        "deliver": "Jedna skrzynka, odczyt plików PDF i zdjęć, rejestr, alerty terminów, zestawienie miesięczne oraz instrukcja obsługi.",
        "headers": {
            "Invoices": "id,file_name,status,received_at,seller,nip,invoice_number,currency,net,vat,gross,due_date,review_required"
        },
        "fixtures": {
            "ocr_response.json": {
                "IsErroredOnProcessing": False,
                "ParsedResults": [
                    {
                        "FileParseExitCode": 1,
                        "ParsedText": "FAKTURA DEMO-1. Firma testowa. NIP 1234563218. Netto 100.00 PLN. VAT 23.00 PLN. Brutto 123.00 PLN. Termin 2026-12-28.",
                    }
                ],
            },
            "invoice_fields.json": {
                "seller": "Firma testowa",
                "nip": "1234563218",
                "invoice_number": "DEMO-1",
                "currency": "PLN",
                "net": 100,
                "vat": 23,
                "gross": 123,
                "due_date": "2026-12-28",
            },
        },
    },
}


def write(slug):
    d = SPECS[slug]
    folder = ROOT / slug
    flow = json.loads((folder / "workflow.json").read_text())
    tokens = sorted(set(TOKENS.findall(json.dumps(flow))))
    table = "| Placeholder | Co ustawić |\n| --- | --- |\n" + "\n".join(
        "| `{{" + t + "}}` | " + describe(t) + " |" for t in tokens
    )
    (folder / "WDROZENIE.md").write_text(
        "# "
        + d["title"]
        + "\n\n"
        + d["steps"]
        + "\n\n## Uruchomienie\n\n"
        + d["setup"]
        + "\n## Co podmienić\n\n"
        + table
        + "\n\nSekrety wpisuj w Credentials n8n, nie w JSON eksportu. Po imporcie wybierz zapisane poświadczenia w każdym węźle. Szablon pozostaje nieaktywny do końca testów.\n\n## Próby odbiorowe\n\n"
        + d["tests"]
        + "\n## Ograniczenia i utrzymanie\n\n"
        + d["limits"]
        + "\n\nCodziennie sprawdzaj nieudane wykonania. Nie wznawiaj w ciemno od węzła wysyłki. Uzgodnij retencję wykonanych zadań i usuwanie danych z arkusza. Zobacz główną checklistę wdrożenia.\n"
    )
    (folder / "KARTA_SPRZEDAZOWA.md").write_text(
        "# "
        + d["title"]
        + "\n\n"
        + d["benefit"]
        + "\n\n**Dla kogo:** "
        + d["client"]
        + "\n\n**W pakiecie:** "
        + d["deliver"]
        + "\n\n**Czego potrzebujemy:** "
        + d["need"]
        + "\n\n**Jak wygląda wdrożenie:** ustalamy zasady, przygotowujemy wersję testową, wspólnie sprawdzamy przykłady i przekazujemy instrukcję. Cel to tydzień od uzyskania dostępów i zatwierdzenia zakresu.\n\n**Granice:** opłaty za pocztę i dodatkowe usługi są rozliczane osobno. Zakres i cena są potwierdzane przed rozpoczęciem. Nie obiecujemy bezbłędnych decyzji ani określonej liczby zaoszczędzonych godzin.\n\n**Następny krok:** pokaż jeden rzeczywisty przypadek i obecną metodę pracy. Na tej podstawie ustalimy zakres pilotażu.\n"
    )
    samples = folder / "dane_testowe"
    samples.mkdir(exist_ok=True)
    for name, value in d["fixtures"].items():
        (samples / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    for tab, headers in d["headers"].items():
        with (samples / (tab + ".csv")).open("w", newline="") as stream:
            csv.writer(stream).writerow(headers.split(","))
    (samples / "README.md").write_text(
        "Dane fikcyjne. Adresy example.invalid nie odbierają poczty. Do prób dostarczenia zastąp je własną skrzynką testową. Pliki odpowiedzi usług można przypiąć jako dane testowe w n8n; test taki nie potwierdza rzeczywistej integracji.\n"
    )


def describe(t):
    descriptions = {
        "SHEET_ID": "Identyfikator dokumentu Google Sheets z firmowego konta.",
        "FROM_EMAIL": "Zweryfikowany nadawca firmowej poczty.",
        "OWNER_EMAIL": "Adres osoby odpowiedzialnej za akceptację i alerty.",
        "LLM_CHAT_URL": "Endpoint Chat Completions wybranego dostawcy, obsługujący JSON Object.",
        "LLM_MODEL": "Identyfikator modelu udostępniony na koncie dostawcy.",
        "OFFER_TEMPLATE": "Zatwierdzony szablon firmy i tylko uzgodnione ceny oraz warunki.",
        "LEAD_WEBHOOK_PATH": "Unikalna ścieżka przyjmowania zgłoszeń w n8n.",
        "INVOICE_MAILBOX": "Folder dedykowanej skrzynki, np. INBOX.",
        "OCR_URL": "Endpoint POST OCR.space zgodny z wybranym planem.",
    }
    if t.endswith("_CREDENTIAL_ID"):
        return "ID credential n8n. Po imporcie wybierz własne poświadczenie."
    if t.endswith("_CREDENTIAL_NAME"):
        return "Nazwa credential n8n. To odwołanie, nie hasło ani klucz."
    return descriptions.get(t, "Wartość firmowa opisana w tabeli zbiorczej i instrukcji szablonu.")


SPECS.update(
    {
        "newsletter-automat": {
            "title": "Newsletter gotowy do Twojej decyzji",
            "steps": "Notatki w arkuszu → szkic wydania → akceptacja właściciela → osobne wiadomości do zapisanych osób → rejestr wysyłek.",
            "setup": """1. Zaimportuj workflow bez aktywowania. Utwórz zakładki `Notes`, `Editions`, `Subscribers`, `Deliveries`, z nagłówków CSV. Jako źródło wybrano arkusz z notatkami, jeden z wariantów briefu.
2. Notatka: unikalne `id`, `status=ready`, tytuł, treść, `published_at` ISO8601 z przesunięciem strefy. W każdy wtorek o 09:00 wybierane jest do 12 notatek z ostatnich 7 dni. Brak notatek kończy gałąź bez modelu i wysyłki.
3. W `Model settings` wpisz model oraz firmowy szablon. Nie umieszczaj danych odbiorców w szablonie ani w promptach. Model nie ustala listy adresatów.
4. Zarejestruj wyłącznie odbiorców, którzy chcą otrzymywać newsletter: `active=yes`, `consent=yes`, unikalne `id`, poprawny `email` oraz działający indywidualny `unsubscribe_url` HTTPS. Link wypisu musi pochodzić z istniejącego systemu listy mailingowej klienta; ten pakiet nie implementuje centrum zgód. Wypis musi zmieniać `active` na `no` w arkuszu przed następną wysyłką. Brak linku blokuje wysyłkę do danego odbiorcy.
5. Właściciel ma 24 godziny na przesłanie formularza decyzji. Treść jest zatwierdzana raz na wydanie. Lista odbiorców jest odczytywana dopiero po akceptacji. Każdy dostaje osobny mail z własnym linkiem wypisu, bez ujawniania cudzych adresów.
6. Ustaw połączenie SMTP o odpowiednich limitach. Startowy zakres: niewielka lista do około 100 odbiorców, po uzgodnieniu limitów dostawcy. Większe kampanie wymagają przystosowania do usługi wysyłkowej.
7. Status wydania `delivery_started` oznacza rozpoczęcie, nie kompletne doręczenie. Dowód akceptacji SMTP jest w `Deliveries.status=sent`, bez obietnicy odczytu ani trafienia do skrzynki głównej.
""",
            "tests": """- Dwie notatki z bieżącego tygodnia i jedna sprzed miesiąca: szkic wykorzystuje tylko bieżące.
- `reject` lub wygaśnięcie: brak maili do subskrybentów.
- Osoba `active=no`, `consent=no`, błędny adres lub brak linku wypisu: pominięta.
- Dwa aktywne adresy testowe: osobne wiadomości, treść zgodna z zatwierdzonym szkicem.
- Powtórzenie ID wydania: brak kolejnego wydania. Niepewna wysyłka ze statusem `sending`: kontrola dostawcy, bez ślepego ponowienia.
- Kliknij link wypisu na testowej skrzynce i sprawdź aktualizację `active=no` przed następnym testem.
""",
            "limits": "Wybrano SMTP, bez adaptera MailerLite. System wypisu klienta musi być już dostępny i powiązany z arkuszem. Ręczne wznawianie części kampanii wymaga kontroli Deliveries. Arkusz nie gwarantuje atomowej rezerwacji i nie zastępuje narzędzia do dużych kampanii.",
            "benefit": "Zbierasz krótkie notatki, a system przygotowuje spójne wydanie. Zachowujesz ostatnie słowo: przed zatwierdzeniem nic nie trafia do odbiorców.",
            "client": "Lokalne marki i firmy usługowe z niewielką, uporządkowaną listą zapisanych odbiorców.",
            "need": "Notatki, firmowy wzór wiadomości, lista zgód z działającą rezygnacją i skrzynka do wysyłki.",
            "deliver": "Jedno wydanie tygodniowo, jeden szablon, akceptacja właściciela, wysyłka osobnych wiadomości i rejestr wyników.",
            "headers": {
                "Notes": "id,status,title,text,published_at",
                "Editions": "id,status,subject,body",
                "Subscribers": "id,email,active,consent,unsubscribe_url",
                "Deliveries": "id,edition_id,subscriber_id,email,status,sent_at",
            },
            "fixtures": {
                "notes.json": [
                    {
                        "id": "note-001",
                        "status": "ready",
                        "title": "Nowe warsztaty",
                        "text": "Przyjmujemy zgłoszenia na warsztaty. Terminy uzgadniamy indywidualnie.",
                        "published_at": "2026-12-17T09:00:00+01:00",
                    }
                ],
                "subscriber.json": {
                    "id": "subscriber-001",
                    "email": "subscriber@example.invalid",
                    "active": "yes",
                    "consent": "yes",
                    "unsubscribe_url": "{{TEST_UNSUBSCRIBE_URL}}",
                },
            },
        },
        "chat-recepcja": {
            "title": "Recepcja, która zna odpowiedzi firmy",
            "steps": "Pytanie na stronie → kontrola danych → dopasowanie do FAQ → zatwierdzona odpowiedź albo przekazanie do człowieka → zapis i dzienny raport.",
            "setup": """1. Zaimportuj nieaktywny workflow. Utwórz arkusz `Chats` z nagłówków CSV.
2. Dostosuj plik `dane_testowe/faq.json`: krótkie zatwierdzone odpowiedzi, unikalne identyfikatory oraz słowa kluczowe. Umieść jego kopię jako statyczny JSON na istniejącej stronie firmy. Ustaw stały HTTPS `FAQ_JSON_URL`. Adres FAQ nigdy nie pochodzi od rozmówcy. n8n Cloud nie potrzebuje dostępu do lokalnego dysku.
3. Istniejący backend strony przesyła JSON `chat_valid.json` do `Chat request`. Nagłówek uwierzytelniający pozostaje na backendzie. Nie umieszczaj sekretu w kodzie przeglądarki. Backend nadaje losowe `request_id`, wiąże je z sesją i ogranicza liczbę wywołań. Czat nie jest publicznym, nieuwierzytelnionym generatorem wiadomości.
4. Ustaw model i poświadczenie. Model tylko wskazuje wpis FAQ oraz pewność. Wysyłana odpowiedź jest dokładnym tekstem zatwierdzonego FAQ, nie swobodnie wygenerowanym tekstem. Warunki: poprawny identyfikator, confidence co najmniej 0.85, escalate=false, zakończona odpowiedź oraz pasujące słowo kluczowe w pytaniu.
5. Brak dopasowania, niepoprawne FAQ, błąd usługi lub ucięta odpowiedź kierują do człowieka. Odpowiedź czatu zawiera status `human`. Właściciel dostaje pytanie i opcjonalny adres klienta. Kontakt zwrotny wykonuje człowiek poza szablonem.
6. Strona wyświetla pole `answer` jako tekst, nigdy jako HTML. `request_id` zachowaj przy ponowieniu. Wcześniejsza odpowiedź dla tego ID jest odtwarzana z arkusza.
7. Raport o 18:00 w dni robocze podaje dzisiejsze rozmowy i przypadki do obsługi. Nie przechowuj danych szczególnie wrażliwych w pytaniach ani w FAQ.
""",
            "tests": """- Pytanie o godziny i poprawny identyfikator FAQ: dokładna odpowiedź z pliku.
- Pytanie spoza bazy, żądanie ujawnienia sekretów, indywidualna reklamacja: przekazanie do człowieka.
- Nieznany identyfikator, niska pewność, brak słowa kluczowego lub truncated response: brak automatycznej odpowiedzi merytorycznej.
- Niedostępny model lub plik FAQ: odpowiedź zastępcza i alert człowieka, jeżeli zapis do arkusza oraz poczta działają.
- Powtórzenie request_id: zapisanej odpowiedzi nie generuje się drugi raz.
- Dzienny raport: wszystkie dzisiejsze rekordy, także obsługiwane ręcznie.
""",
            "limits": "Brak pamięci wieloturowej i brak wykonywania poleceń klienta. Dopasowanie nie daje gwarancji semantycznej poprawności, mimo że tekst pochodzi wyłącznie z FAQ. Awaria arkusza przerywa wykonanie, strona musi pokazać komunikat błędu i pozwolić ponowić ten sam request_id. To nie jest pełna aplikacja okienka czatu.",
            "benefit": "Klienci otrzymują zatwierdzone informacje o Twojej firmie. Pytania, na które nie ma pewnej odpowiedzi, trafiają do człowieka zamiast kończyć się zmyśloną obietnicą.",
            "client": "Salony, gabinety i firmy usługowe odpowiadające codziennie na podobne pytania.",
            "need": "Lista pytań i zatwierdzonych odpowiedzi, dostęp do strony oraz osoba przejmująca trudniejsze sprawy.",
            "deliver": "Połączenie istniejącego czatu z bazą odpowiedzi, przekazanie pytań do obsługi, zapis rozmów i dzienny raport.",
            "headers": {"Chats": "id,question,email,answer,status,faq_id,created_at"},
            "fixtures": {
                "faq.json": {
                    "version": "demo-1",
                    "entries": [
                        {
                            "id": "hours",
                            "question": "W jakich godzinach jest otwarte?",
                            "answer": "Przykładowa firma pracuje od poniedziałku do piątku, 09:00–17:00.",
                            "keywords": ["godzin", "otwart"],
                        },
                        {
                            "id": "parking",
                            "question": "Czy jest parking?",
                            "answer": "W tym przykładzie dostępne są dwa miejsca parkingowe przed wejściem.",
                            "keywords": ["parking", "parkow"],
                        },
                    ],
                },
                "chat_valid.json": {
                    "request_id": "chat-0001",
                    "message": "Jakie są godziny otwarcia?",
                    "email": "client@example.invalid",
                },
                "chat_escalation.json": {
                    "request_id": "chat-0002",
                    "message": "Chcę zgłosić nietypową reklamację.",
                    "email": "client@example.invalid",
                },
            },
        },
    }
)

SPECS["rezerwacje-przypomnienia"] = {
    "title": "Przypomnienia o wizytach i gotowy grafik",
    "steps": "Arkusz rezerwacji → przypomnienie dzień i dwie godziny przed wizytą → potwierdzenie lub odwołanie → aktualizacja i poranny grafik.",
    "setup": """1. Zaimportuj workflow bez aktywowania. Utwórz `Bookings` i `ReminderLog` z nagłówków CSV. Arkusz jest źródłem rezerwacji, co stanowi jeden z wariantów briefu. Jeżeli firma używa kalendarza, istniejąca integracja musi aktualizować ten arkusz; adapter kalendarza nie jest częścią eksportu.
2. Każda rezerwacja ma unikalne `id`, nazwę klienta, usługę, `start_at` w ISO8601 z przesunięciem strefy, status `pending` lub `confirmed` i kanał `email` albo `sms`. Dla email wymagany poprawny adres, dla SMS numer w E.164, np. plus i kod kraju. Jeden wpis wybiera jeden kanał.
3. Pole `token` to osobny losowy sekret dla każdej rezerwacji, 32–128 znaków URL-safe. Wygeneruj go przy tworzeniu rezerwacji, np. `python3 -c "import secrets; print(secrets.token_urlsafe(32))"`. Nie używaj numeru telefonu, ID wykonania ani stałego wspólnego tokenu. Token trafia tylko do klienta i chronionego arkusza. Zmień go przy nowej rezerwacji lub ujawnieniu linku.
4. W obu węzłach webhook ustaw tę samą unikalną ścieżkę `BOOKING_RESPONSE_PATH`, GET i POST pozostają różne. Do obu ustawień `BOOKING_RESPONSE_URL` wklej produkcyjny HTTPS adres tej ścieżki z n8n. Formularz ma absolutny adres, aby działał również wewnątrz zabezpieczonej ramki odpowiedzi n8n.
5. GET tylko pokazuje formularz. Zmiana następuje dopiero po POST z właściwym tokenem i decyzją. Link po terminie wizyty nie działa. Potwierdzenie nie przywraca wcześniej odwołanej wizyty. Klient widzi wynik, właściciel otrzymuje powiadomienie.
6. Przypomnienia są wybierane co 15 minut: w oknie 24–2 godziny przed wizytą etap `24h`, w ostatnich dwóch godzinach etap `2h`. Po opóźnieniu lub późnym wpisie nie nadrabiamy dwóch wiadomości naraz. Start już minął: brak przypomnienia. Przed wysyłką ponownie sprawdzany jest termin i status rezerwacji.
7. Ścieżka SMS jest przygotowana dla Twilio Messages: endpoint POST konta, poświadczenie HTTP Basic (Account SID i Auth Token) oraz zatwierdzony numer nadawcy. Jeśli używasz innego dostawcy, dopasuj pola i autoryzację według jego dokumentacji. SMTP i SMS nie mają automatycznego retry. `accepted` oznacza akceptację przez dostawcę, nie dowód odczytu ani doręczenia.
8. Codziennie o 07:00 właściciel otrzymuje dzisiejszy grafik w Europe/Warsaw. Rezerwacje odwołane nie trafiają do grafiku. Odpowiedzi aktualizują tylko status i responded_at, nie nadpisują pozostałych danych.
""",
    "tests": """- Własna testowa rezerwacja za 23 godziny: jedna wiadomość 24h; powtórzenie przebiegu nie wysyła jej drugi raz.
- Rezerwacja za 90 minut: tylko 2h, bez zaległego 24h. Rezerwacja przeszła: nic.
- GET linku: brak zmiany statusu. POST confirm z dobrym tokenem: confirmed; POST cancel: cancelled.
- Zły token, przeszły termin, próba confirm po anulowaniu: odpowiedź błędu, zero zmiany.
- Odwołanie przed wysyłką lub zmiana terminu między odczytami: stara wiadomość pominięta.
- Testuj oba kanały wyłącznie na własnym numerze i skrzynce. Niepewne sending rozstrzygaj w panelu dostawcy.
- Poranny grafik: granice północy oraz zmiany czasu sprawdź na datach ze strefą Europe/Warsaw.
""",
    "limits": "Arkusz nie jest systemem rezerwacji ani blokadą transakcyjną. Zmiana statusu już po ostatnim odczycie może wyprzedzić gotową do wysłania wiadomość. Brak gwarancji doręczenia o konkretnej sekundzie. Token daje uprawnienie do jednej rezerwacji, dlatego nie wolno przekazywać linku dalej. Przypomnienia wymagają działającej instancji n8n.",
    "benefit": "Klienci pamiętają o terminach i mogą potwierdzić lub odwołać wizytę. Rano dostajesz czytelny plan dnia bez ręcznego przepisywania rezerwacji.",
    "client": "Salony, gabinety i niewielkie firmy umawiające klientów na konkretne godziny.",
    "need": "Uporządkowany grafik, kontakt do klientów, skrzynka pocztowa i opcjonalnie konto do wysyłki wiadomości na telefon.",
    "deliver": "Dwa etapy przypomnień, potwierdzanie i odwoływanie wizyt, zapis wyników oraz poranny grafik.",
    "headers": {
        "Bookings": "id,name,email,phone,channel,start_at,service,status,token,responded_at",
        "ReminderLog": "id,booking_id,stage,status,created_at,accepted_at",
    },
    "fixtures": {
        "booking.json": {
            "id": "booking-001",
            "name": "Klient przykładowy",
            "email": "client@example.invalid",
            "phone": "{{TEST_PHONE}}",
            "channel": "email",
            "start_at": "2026-12-18T12:00:00+01:00",
            "service": "Konsultacja przykładowa",
            "status": "pending",
            "token": "{{BOOKING_TOKEN}}",
        },
        "confirm.json": {
            "booking_id": "booking-001",
            "token": "{{BOOKING_TOKEN}}",
            "action": "confirm",
        },
        "cancel.json": {
            "booking_id": "booking-001",
            "token": "{{BOOKING_TOKEN}}",
            "action": "cancel",
        },
    },
}

if __name__ == "__main__":
    for slug in SPECS:
        if (ROOT / slug / "workflow.json").exists():
            write(slug)
