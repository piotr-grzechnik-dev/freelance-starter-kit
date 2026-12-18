# Checklista wdrożenia u klienta

## Zakres i dostępy

- [ ] Wybierz jeden produkt, opisz początek i koniec procesu oraz wyjątki.
- [ ] Wskaż właściciela procesu i osobę akceptującą wyniki.
- [ ] Uzgodnij kryteria odbioru z instrukcji danego szablonu.
- [ ] Klient jest właścicielem kont n8n, poczty, arkuszy oraz płatnych usług.
- [ ] Użyj osobnego środowiska lub projektu testowego i kopii arkuszy.
- [ ] Wybierz aktualne wspierane wydanie n8n; referencja tego pakietu to 3.6.6.
- [ ] Utwórz Credentials z minimalnymi potrzebnymi uprawnieniami. Sekrety poza Git.
- [ ] Podłącz wszystkie placeholdery, także poświadczenia w każdym węźle.
- [ ] Endpointy są HTTPS i należą do wybranych dostawców. Wyłączone ignorowanie TLS.
- [ ] Sprawdź nagłówki arkuszy, format dat i strefę Europe/Warsaw.

## Dane i zasady

- [ ] Klient zatwierdził szablony ofert, treści FAQ, listę odbiorców i kryteria wysyłek.
- [ ] Uzgodniono, które dane trafią do modelu, OCR, poczty i arkusza.
- [ ] Ustalono retencję rekordów i wykonań n8n oraz osoby z dostępem.
- [ ] Usuwanie danych obejmuje kopie zapasowe według uzgodnionej polityki klienta.
- [ ] W newsletterze działa rezygnacja i aktualizacja listy przed następną wysyłką.
- [ ] Tokeny rezerwacji są losowe i osobne dla każdej wizyty. Nie trafiają do modelu.
- [ ] Backend formularza/czatu chroni sekret nagłówka i ogranicza ruch. Klucz nie jest
  umieszczony w przeglądarce ani w publicznym repo.

## Współbieżność i ponowienia

- [ ] Jeden proces jest właścicielem rezerwacji wpisów w danym arkuszu. Nie uruchamiaj
  wielu kopii tego workflow na tej samej tabeli. Sheets nie zapewnia atomowego claim.
- [ ] Na dedykowanej instancji self-hosted w regular mode można ustawić
  `N8N_CONCURRENCY_PRODUCTION_LIMIT=1`. Nie dotyczy to ręcznych wykonań ani wszystkich
  innych rodzajów uruchomień; nie uruchamiaj ich równolegle. W Cloud sprawdź dostępne
  limity i serializację przyjmowania zgłoszeń. Nie zakładaj, że import JSON to ustawia.
- [ ] Przetestuj drugie zgłoszenie podczas oczekiwania na akceptację oraz powrót z
  oczekiwania. Kolejka nie może zablokować linków decyzji. Ustawienie limitu sprawdź
  na docelowej konfiguracji n8n, nie tylko w dokumentacji.
- [ ] Wykonaj dwa zgłoszenia z tym samym identyfikatorem. Duplikat nie wysyła ponownie.
- [ ] Stan `sending` po awarii oznacza możliwą wysyłkę. Sprawdź panel/log dostawcy,
  zanim odblokujesz rekord. Nie usuwaj logu tylko po to, aby retry przeszło.
- [ ] Potwierdzenie SMTP/SMS nie jest potwierdzeniem doręczenia. Uzgodnij obsługę odbić.
- [ ] Przy zmianach terminu/cancel podczas wysyłki udokumentuj ostatni odczyt i ryzyko
  pojedynczego nieaktualnego przypomnienia. Arkusz nie daje transakcji z wysyłką.

## Próby odbiorowe

- [ ] Poprawny przykład, brak pola, błędny format, nieznany adres i powtórzenie.
- [ ] Ucięta odpowiedź modelu, niepoprawny JSON i brak dostępu do usługi.
- [ ] Akceptacja, odrzucenie, wygaśnięcie oraz samo otwarcie linku przez skaner poczty.
- [ ] Wyłącznie własne skrzynki i numery testowe. Sprawdź odbiór, nie tylko zielony węzeł.
- [ ] Wszystkie gałęzie harmonogramów, także puste arkusze i granice dni/miesięcy.
- [ ] Dwa załączniki w jednej wiadomości i kilka wierszy w arkuszu, aby wykluczyć
  obsługę tylko pierwszego elementu.
- [ ] Arkusz przyjmuje tekst zaczynający się od `=` jako tekst, nie formułę.
- [ ] Import i próbę realnej integracji zapisano osobno. Zachowano eksport oraz wynik.

## Przekazanie i opieka

- [ ] Właściciel potwierdził zakres i wyniki przed publikacją workflow.
- [ ] Pokazano, jak wyłączyć workflow i zatrzymać nowe uruchomienia. Osobno sprawdzono
  wykonania czekające na akceptację; wyłączenie harmonogramu nie usuwa oczekujących zadań.
- [ ] Pokazano widok błędnych wykonań i ustalono osobę sprawdzającą je codziennie.
- [ ] Uzgodniono godziny pomocy, zakres miesięcznej opieki i wycenę zmian.
- [ ] Zachowano kopię konfiguracji bez sekretów. Klient przejął dostęp do kont i dokumentów.
- [ ] Usunięto testowe dane i zbędne dostępy wykonawcy po przekazaniu.
