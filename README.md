# Rozliczenie delegacji

Aplikacja w przeglądarce do rozliczania podróży służbowych. Wypełnia druk
„Polecenie wyjazdu służbowego i rachunek kosztów podróży” (wzór GOFIN) i składa
jeden plik PDF dla skarbnika: 2 strony formularza + dołączone dowody (e-bilety,
faktury, zdjęcia paragonów).

Strona ma oprawę Organizacji Międzyzakładowej NSZZ „Solidarność” w IKEA Industry i IKEA Retail i inne
(logo i kolory: czerwień #C42A28, niebieski #325E9E) i działa w trybie jasnym oraz ciemnym, zależnie od ustawień urządzenia.

**Aplikacja online:** https://bosmichal.github.io/rozliczenie-delegacji/

## Uruchomienie

Najprościej otworzyć adres powyżej (GitHub Pages publikuje gałąź `main`). Można też otworzyć
`index.html` w przeglądarce (dwuklik) albo wrzucić cały folder na dowolny hosting statyczny. Biblioteki PDF są w `lib/`, więc generator działa także bez
internetu (jeśli `lib/` zniknie, strona pobierze je z cdnjs).

## Google Workspace (Google Sites)

`google/Index.html` to cała aplikacja w jednym pliku HTML (biblioteki PDF ładuje z cdnjs,
pieczątka i logo są w środku). Powstaje z index.html poleceniem `python3 google/zbuduj.py`.

Dwa sposoby publikacji:
1. Google Sites → Wstaw → Umieść → „Umieść kod”: wklej całą treść `google/Index.html`.
   Jeśli Sites zablokuje pobieranie pliku, aplikacja pokaże „otwórz PDF w nowej karcie”
   i tam plik się pobierze. Gdyby i to nie działało, użyj sposobu 2.
2. Google Apps Script (`google/Code.gs` + plik HTML „Index”) jako aplikacja internetowa
   dostępna w domenie, osadzona w Sites przez Wstaw → Umieść → „Według adresu URL”.

## iPad i tryb blokady (Lockdown Mode)

- tylko czcionki systemowe (czcionki z sieci są w trybie blokady wyłączone),
- działa bez JIT (PDF z kilkoma załącznikami powstaje w ułamku sekundy do kilku sekund),
- bez elementów przyklejanych (sticky/fixed), które w Safari na iPadzie zawodzą wewnątrz ramek
  Google Apps Script i Sites: na szerokim ekranie formularz i podgląd mają osobne przewijanie,
  na telefonie pasek z kwotą jest zwykłym elementem na dole,
- przyciski min. 44 px, pasek z kwotą chowa się przy otwartej klawiaturze.

## Co robi

- polecenie wyjazdu: wybierasz tylko daty delegacji (od – do); miejsce docelowe i środki lokomocji
  wpisują się same na podstawie przejazdów,
- przy przewoźnikach klasa (pociągi) i rodzaj biletu (normalny, ulgowy, bezpłatny),
- pliki dowodów można przypiąć od razu do przejazdu (bilet, potwierdzenie), noclegu (faktura) i innego wydatku;
  w PDF idą w kolejności przejazdów i noclegów, a po nich ogólne załączniki,
- rachunek: sumy, „Razem przejazdy, dojazdy”, „Ogółem”, kwota słownie, „Do wypłaty – zwrotu”,
- diety krajowe (stawka edytowalna, domyślnie 45 zł) z potrąceniem za posiłki, ryczałt za
  komunikację miejscową, ryczałt noclegowy (150% diety), kilometrówka z wyborem pojazdu
  (auto do 900 cm³ 0,89 zł/km, pow. 900 cm³ 1,15 zł/km, motocykl 0,69 zł/km, motorower 0,42 zł/km lub własna stawka),
- zaliczka, liczba dowodów, data złożenia,
- numer rachunku do wypłaty w ramce pod rachunkiem kosztów na str. 2; w polu da się wpisać tylko cyfry (i „PL”),
  najwyżej 26 cyfr, spacje wstawiają się same; walidacja sumy kontrolnej i cyfry kontrolnej banku, rozpoznanie banku,
- daty: termin delegacji, przejazdy i data złożenia nie mogą być późniejsze niż dziś (przejazd też nie może mieć
  przyszłej godziny); przyjazd nie wcześniej niż wyjazd, przejazdy w terminie delegacji,
- błędy krytyczne (np. data w przyszłości, zła kwota, niepoprawny rachunek) blokują PDF: komunikat pojawia się
  pod polem, a „Pobierz PDF” przenosi do pierwszego błędu; każdą pozycję z listy braków można kliknąć,
- pieczątka organizacji i podpis wysyłającego wbudowane na stałe: są na każdym PDF, zawsze w tym samym miejscu
  na str. 1, jak na wzorze organizacji,
- podpis delegowanego składany palcem/rysikiem/myszką albo wgrywany jako skan (białe tło usuwane automatycznie),
- numer polecenia zostaje pusty – nadaje go skarbnik; podpis pod wnioskiem o zaliczkę (str. 1) tylko gdy pobrano zaliczkę,
- plik nazywa się np. `Delegacja Jan Kowalski - Lodz 21-22 lipca 2026.pdf` (bez polskich liter, żeby żaden program nie zgubił nazwy).

Każde otwarcie to pusty formularz. Po kliknięciu „Zapamiętaj na tym urządzeniu” aplikacja
zapisuje w tej przeglądarce:

- stałe dane (imię i nazwisko, stanowisko, rachunek bankowy, podpis, miejscowość wyjazdu,
  ostatnie cele podróży) – w localStorage,
- każdą wygenerowaną deklarację – dane w localStorage, załączniki w IndexedDB (do 50 ostatnich).

Zapisane deklaracje są na liście „Zapisane deklaracje” na górze formularza: „Edytuj” wczytuje
deklarację razem z załącznikami, a ponowne pobranie PDF aktualizuje ten sam wpis. „Usuń”
kasuje jedną deklarację, „Usuń zapisane dane” – wszystko. Bez zgody nic nie jest zapisywane,
a dane nigdy nie są nigdzie wysyłane.

Safari (także na iPadzie) może samo usunąć dane strony, jeśli nie była otwierana przez 7 dni;
strona dodana do ekranu początkowego nie podlega temu limitowi. W Google Sites/Apps Script
przeglądarka może przechowywać dane osobno dla osadzonej strony.

## Pliki

- `index.html` – cała aplikacja; logo, pieczątka i podpis wysyłającego są wbudowane w ten plik
- `lib/` – pdfmake 0.2.10 (z fontem Roboto) i pdf-lib 1.17.1, licencje MIT
- `google/` – wersja dla Google Apps Script / Google Sites (`Code.gs`, `Index.html`, `zbuduj.py`)

Strona ma znacznik `robots` z `noindex`, więc wyszukiwarki jej nie indeksują (ani obrazów, opisów i kopii).

Dane wpisane w formularzu, podpisy i załączniki nie trafiają do repozytorium ani na serwer:
zostają w przeglądarce użytkownika.
