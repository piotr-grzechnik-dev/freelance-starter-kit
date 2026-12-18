"""Produce a placeholder inventory with deployment-specific locations."""

from validate import PLACEHOLDER, ROOT
from write_docs import describe

DETAILS = {
    "NEWSLETTER_TEMPLATE": "Uzgodniony układ i styl wydania, od właściciela firmy.",
    "CHAT_WEBHOOK_PATH": "Unikalna ścieżka węzła Chat request, wybrana w n8n.",
    "FAQ_JSON_URL": "Stały adres HTTPS zatwierdzonego pliku FAQ na istniejącej stronie firmy.",
    "BOOKING_RESPONSE_PATH": "Jedna ścieżka n8n dla odpowiedzi GET i POST, np. booking-response-team.",
    "BOOKING_RESPONSE_URL": "Produkcyjny adres HTTPS powyższej ścieżki, skopiowany z węzła n8n.",
    "SMS_SEND_URL": "Endpoint tworzenia Messages dla konta Twilio z dokumentacji i Account SID klienta.",
    "SMS_FROM_NUMBER": "Numer nadawcy SMS przydzielony lub zatwierdzony na koncie Twilio.",
    "TEST_PHONE": "Własny numer do prób, w formacie E.164. Nigdy numer klienta w pierwszym teście.",
    "TEST_UNSUBSCRIBE_URL": "Działający indywidualny link rezygnacji w systemie testowej listy mailingowej.",
    "BOOKING_TOKEN": "Losowy token danej wizyty. Generuj osobno dla każdego wpisu, nie stosuj stałego sekretu.",
    "LLM_API_KEY": "Sekret z konta dostawcy modelu; wpisz wyłącznie w credential LLM: nagłówek Authorization, wartość Bearer plus klucz.",
    "OCR_API_KEY": "Sekret z konta OCR.space; credential OCR: nagłówek apikey.",
    "SMTP_PASSWORD": "Hasło aplikacyjne lub hasło konta pocztowego, tylko credential SMTP.",
    "IMAP_PASSWORD": "Hasło dedykowanej skrzynki faktur, tylko credential IMAP.",
    "FORM_SHARED_SECRET": "Losowy sekret między istniejącym backendem formularza i credential FORM (Header Auth).",
    "CHAT_SHARED_SECRET": "Osobny losowy sekret backendu czatu i credential CHAT (Header Auth).",
    "TWILIO_ACCOUNT_SID": "Identyfikator konta z panelu Twilio, nazwa użytkownika w credential SMS (HTTP Basic Auth).",
    "TWILIO_AUTH_TOKEN": "Sekret z panelu Twilio, hasło w credential SMS (HTTP Basic Auth).",
}
EXTRA = [
    "LLM_API_KEY",
    "OCR_API_KEY",
    "SMTP_PASSWORD",
    "IMAP_PASSWORD",
    "FORM_SHARED_SECRET",
    "CHAT_SHARED_SECRET",
    "TWILIO_ACCOUNT_SID",
    "TWILIO_AUTH_TOKEN",
]


def main():
    found = {}
    for folder in sorted(ROOT.iterdir()):
        if not (folder / "workflow.json").exists():
            continue
        for path in [
            folder / "workflow.json",
            *sorted((folder / "dane_testowe").glob("*.json")),
        ]:
            for token in PLACEHOLDER.findall(path.read_text()):
                found.setdefault(token, set()).add(str(path.relative_to(ROOT)))
    for token in EXTRA:
        found[token] = {"Credentials n8n, poza eksportem JSON"}
    lines = [
        "# Placeholdery, konta i koszty usług",
        "",
        "Tabela dotyczy konfiguracji wszystkich pięciu szablonów. Ceny zewnętrznych usług nie są tu prognozowane: sprawdź je na koncie dostawcy przed ofertą. Stałe adresy dokumentacji w SOURCES.md nie są adresami operacyjnymi klientów.",
        "",
        "| Placeholder | Gdzie zdobyć / co wpisać | Występowanie |",
        "| --- | --- | --- |",
    ]
    for token, paths in sorted(found.items()):
        lines.append(
            "| `{{"
            + token
            + "}}` | "
            + DETAILS.get(token, describe(token))
            + " | "
            + "<br>".join(sorted(paths))
            + " |"
        )
    lines += [
        "",
        "## Poświadczenia",
        "",
        "| Nazwa logiczna | Typ w n8n | Dane i źródło |",
        "| --- | --- | --- |",
        "| GOOGLE_SHEETS | Google Sheets OAuth2 API | Konto Google klienta z dostępem tylko do właściwego dokumentu. |",
        "| SMTP | SMTP | Host, port, użytkownik i hasło od dostawcy poczty; TLS, bez ignorowania błędów certyfikatu. |",
        "| IMAP | IMAP | Dedykowana skrzynka faktur; host, port i hasło od dostawcy poczty. |",
        "| LLM | Header Auth | Authorization: Bearer oraz klucz dostawcy modelu. |",
        "| OCR | Header Auth | apikey oraz klucz OCR.space. |",
        "| FORM / CHAT | Header Auth | Własna nazwa nagłówka i osobny losowy sekret, identyczny na istniejącym backendzie. |",
        "| SMS | Basic Auth | Twilio Account SID jako użytkownik i Auth Token jako hasło. |",
        "",
        "ID i NAME w eksportach są odwołaniami do credential, nigdy samymi hasłami. Najprościej po imporcie wybrać utworzone poświadczenia z listy w każdym węźle. Nie wklejaj prawdziwych sekretów do tego repozytorium.",
        "",
        "Koszty zależą od planu n8n, liczby wywołań modelu i OCR, wolumenu poczty oraz SMS. Włącz limity wydatków na kontach klienta. Klucze, linki akceptacji i tokeny rezerwacji nie powinny trafiać do publicznych logów.",
    ]
    (ROOT / "CENNIK_PLACEHOLDEROW.md").write_text("\n".join(lines) + "\n")
    print(f"Inventory: {len(found)} placeholders")


if __name__ == "__main__":
    main()
