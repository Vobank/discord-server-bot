# Bot na serwer Discord dla graczy

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [**Polski**](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Rosyjskojęzyczny bot, który sam buduje serwer i pilnuje na nim porządku: ankieta dla nowych osób, działy gier z własnymi
administratorami, muzyka, osobiste pokoje głosowe, poziomy i osiągnięcia, urodziny, kino, podania do obsługi, ochrona
przed spamem i dużo więcej.

Wszystko konfiguruje się w **panelu sterowania**, zwykłym programie dla Windows, bez edycji plików i bez
programowania. Bot może działać na kilku komputerach i na hostingu: jeśli jeden się wyłączy, bot sam kontynuuje pracę na
innym.

Uwaga: interfejs samego bota (nazwy kanałów i ról, przyciski, wiadomości) jest po rosyjsku. Rosyjskie nazwy, które
widzisz lub wpisujesz, zostają poniżej bez zmian, a w nawiasie podano polskie objaśnienie.

<p align="center">
  <img src="docs/manager_overview.pl.png" width="88%" alt="Panel sterowania: przegląd">
</p>
<p align="center"><sub>Na tych zrzutach tekst panelu jest przetłumaczony; sam panel jest po rosyjsku.</sub></p>

<p align="center">
  <img src="docs/welcome.pl.png" width="44%" alt="Karta nowego członka">
  <img src="docs/film.pl.png" width="44%" alt="Karta filmu w kinie">
</p>

## Spis treści

1. [Funkcje](#funkcje)
2. [Czego potrzebujesz](#czego-potrzebujesz)
3. [Instalacja](#instalacja)
4. [Panel sterowania](#panel-sterowania)
5. [Co bot tworzy na serwerze](#co-bot-tworzy-na-serwerze)
6. [Kilka komputerów i hosting](#kilka-komputerów-i-hosting)
7. [Komendy bota](#komendy-bota)
8. [Aktualizacja](#aktualizacja)
9. [Rozwiązywanie problemów](#rozwiązywanie-problemów)
10. [Pliki i ręczna konfiguracja](#pliki-i-ręczna-konfiguracja)
11. [Bezpieczeństwo](#bezpieczeństwo)
12. [Dla programistów](#dla-programistów)

---

## Funkcje

| Funkcja | Co robi |
|---|---|
| **Ankieta dla nowych osób** | Nowa osoba widzi tylko regulamin i kanał z ankietą. Wybiera płeć, datę urodzenia i gry, a dopiero potem serwer się przed nią otwiera. Ankiety nie da się ominąć: role nadawane przez inne boty czekają, aż zostanie wypełniona |
| **Działy gier** | Każda gra ma własną rolę, kategorię kanałów (newsy, czat, screenshoty, "Создать канал" (Utwórz kanał)) i własnego administratora działu. Moderuje on tylko swój dział |
| **Panel administratora w Discordzie** | Nadawanie i odbieranie ról, ostrzeżenia, timeouty, kick i ban z powodem wybranym z regulaminu, ogłoszenia, urodziny członków, podpowiedzi "kto jaką rolę powinien dostać" |
| **Panel moderatora** | Osobny panel dla moderatorów: tylko kary, żadnych niebezpiecznych przycisków |
| **Karta nowego członka** | Powitalny obrazek z awatarem i numerem członka. Z własnym tłem i kolorami |
| **Muzyka** | `/play` po nazwie lub linku (YouTube, VKontakte, SoundCloud), playlisty, gatunki, radio. Odtwarzacz to jedna karta: okładka, tytuł, głośność, przewijanie, powtarzanie. Kolekcje: wspólna (wszystko, co zostało odtworzone) i osobista dla każdego członka |
| **Osobiste pokoje głosowe** | Członek wchodzi na "Создать канал" (Utwórz kanał) i dostaje własny pokój: może go zamknąć (w nazwie pojawia się 🔒), zmienić nazwę, ustawić limit, zaprosić lub wyrzucić osobę. Pusty pokój jest usuwany automatycznie |
| **Poziomy i osiągnięcia** | Poziomy za wiadomości, role za aktywność, osiągnięcia takie jak "Полуночник" (Nocny Marek) i "Меломан" (Meloman), rankingi |
| **Urodziny** | Życzenia w kalendarzu, rola urodzinowa na jeden dzień, święta |
| **Kino** | Seanse z ogłoszeniem i przypomnieniami, karta filmu z okładką, wyszukiwanie filmu po tytule lub aktorze, wybór filmu z głosowaniem, wydarzenie w "Мероприятия" (Wydarzenia). Pilot prowadzącego w sali kinowej: tryb ciszy, "podniesiona ręka", udzielanie głosu |
| **Podania do obsługi** | Ankieta dla moderatorów i administratorów, rozpatrywanie przyciskami, kanał głosowy na rozmowę kwalifikacyjną |
| **Rodzina** | Dla GTA RP i podobnych gier: podania do rodziny, HR, okres próbny, pula pojazdów i kontrakty: zbieranie ekipy na czas, udziały w rachunkach i pieniądzach, lista cieni, tygodniowy raport |
| **Ochrona** | Flood, powtórzenia, masowe wzmianki, linki phishingowe, rajdy, nowe konta |
| **Pomysły i galeria sław** | Pomysły z głosowaniem, najlepsze wiadomości według reakcji, tygodniowe podsumowanie, przypomnienia `/remind` |
| **Kanały tylko ze zdjęciami** | Na kanałach ze "screenshotami" bot usuwa wiadomości bez obrazków |
| **Licznik członków** | Kanał głosowy z liczbą członków |
| **Kanały 18+** | Zamknięte kanały dla dziewczyn i chłopaków od 18 lat, dostęp na podstawie danych z ankiety |
| **Przekazywanie newsów** | Kopiuje posty z kanału innego serwera na Twój kanał |
| **Bez wiadomości o wątkach** | Usuwa systemową wiadomość "rozpoczął wątek" na wszystkich kanałach; sam wątek zostaje |

Każdą funkcję można wyłączyć. Wyłączona funkcja nie jest ładowana i nie tworzy kanałów.

---

## Czego potrzebujesz

- Komputera z **Windows 10 lub 11**, który jest włączony prawie cały czas: bot działa, dopóki działa komputer.
  Możesz dodać kolejne komputery lub hosting, wtedy bot nigdy się nie wyłącza.
- Własnego serwera Discord, na którym jesteś właścicielem lub administratorem.
- 15 minut. Python, FFmpeg i całą resztę instaluje instalator.

Nie masz Windows? Bot działa też na serwerze Linux lub w Dockerze, zobacz [hosting](#hosting-i-linux).

---

## Instalacja

### Krok 1. Utwórz bota w Discordzie

1. Otwórz [discord.com/developers/applications](https://discord.com/developers/applications) i zaloguj się.
2. Kliknij **New Application**, wpisz nazwę bota i kliknij **Create**.
3. Otwórz sekcję **Bot** po lewej:
   - kliknij **Reset Token**, potem **Copy**. To klucz (token) bota, będzie Ci potrzebny w kroku 3.
     Klucz daje pełny dostęp do bota: nikomu go nie pokazuj;
   - niżej, w bloku **Privileged Gateway Intents**, włącz **Server Members Intent** i
     **Message Content Intent**, a potem kliknij **Save Changes**.
4. Opcjonalnie: w **General Information** wgraj awatar i opis bota.

### Krok 2. Pobierz i zainstaluj

1. U góry tej strony kliknij **Code**, potem **Download ZIP**.
2. Rozpakuj archiwum: prawy przycisk myszy → **Extract All** ("Извлечь всё").
3. W rozpakowanym folderze kliknij dwukrotnie **`УСТАНОВИТЬ.bat`** (INSTALL.bat).
   Jeśli Windows pokaże "Windows protected your PC" ("Система Windows защитила ваш компьютер"), kliknij **More info**
   ("Подробнее") → **Run anyway** ("Выполнить в любом случае").
4. Poczekaj 5-10 minut. Instalator zainstaluje Pythona, FFmpeg, Deno i biblioteki bota oraz skopiuje bota do folderu
   `C:\Users\<name>\DiscordBot`. Na końcu otworzy się **panel sterowania** i na pulpicie pojawi się skrót.

> **Jak później otworzyć panel.** Skrót na pulpicie lub plik **`Запуск.bat`** (Launch.bat). Znajduje się w folderze
> bota (`C:\Users\<name>\DiscordBot`) i w pobranym folderze. Pobrany `Запуск.bat` sam znajdzie zainstalowanego
> bota.

### Krok 3. Podłącz bota

Panel otwiera się na sekcji **Подключение** (Połączenie).

1. Wklej klucz bota z kroku 1 i kliknij **Проверить** (Sprawdź). Panel pokaże nazwę bota i to, czy wymagane uprawnienia
   są włączone.
2. Kliknij **Пригласить** (Zaproś), wybierz swój serwer i potwierdź. Bot potrzebuje uprawnień administratora, żeby
   tworzyć kanały i role.
3. Kliknij ponownie **Проверить** (Sprawdź) i wybierz serwer z listy.
4. Na dole okna kliknij **Сохранить** (Zapisz) (lub Ctrl+S).

### Krok 4. Skonfiguruj pod swój serwer

Przejdź po sekcjach po lewej. Każda jest szczegółowo opisana niżej, w [Panelu sterowania](#panel-sterowania).

- **Основное** (Ogólne) - nazwa bota, nazwa serwera, strefa czasowa.
- **Функции** (Funkcje) - co włączyć i jak to skonfigurować.
- **Игры и отделы** (Gry i działy) - gry do ankiety i ich kategorie.
- **Роли** (Role), **Каналы** (Kanały) - nazwy. Jeśli na serwerze jest już rola lub kanał o takiej nazwie, bot używa
  istniejącego.
- **Правила** (Regulamin) - treść regulaminu serwera.
- **Оформление** (Wygląd) - tło i kolory karty nowego członka, z podglądem.

Zmiany są zapamiętywane dopiero po **Сохранить** (Zapisz). Do tego czasu możesz je cofnąć przyciskiem
**Отменить** (Anuluj) na dole okna.

### Krok 5. Zbuduj serwer

1. Otwórz **Обслуживание** (Konserwacja) → **Что создаст бот** (Co utworzy bot) → **Проверить** (Sprawdź). Pojawi się
   lista brakujących ról i kanałów. Nic nie jest zmieniane.
2. Kliknij **Построить сервер** (Zbuduj serwer). Bot utworzy to, czego brakuje, i umieści panele z przyciskami.
   Niczego nie usuwa i nie rusza istniejących kanałów.
3. W Discordzie otwórz **Server Settings → Roles** i przeciągnij rolę bota jak najwyżej, pod rolą właściciela.
   Bot może nadawać tylko role, które są niżej niż jego własna.
4. Kliknij jeszcze raz **Построить сервер** (Zbuduj serwer): bot ułoży role w kolejności.

### Krok 6. Uruchom bota

Otwórz **Обзор** (Przegląd) i kliknij **Запустить** (Uruchom). Po kilku sekundach status pod nazwą bota zmieni się na
"Работает на этом ПК" (Działa na tym PC). Potem bot będzie sam startował razem z Windows.

Sprawdź efekt: wejdź na serwer z drugiego konta i przejdź ankietę jako nowa osoba.

---

## Panel sterowania

Panel otwiera się skrótem na pulpicie lub plikiem `Запуск.bat`. Sekcje są po lewej, a pod nazwą bota widać jego
aktualny stan.
Motyw podąża za Windows (jasny lub ciemny); można go zmienić w sekcji "О программе" (O programie).

<p align="center">
  <img src="docs/manager_features.pl.png" width="88%" alt="Sekcja Funkcje">
</p>

### Обзор (Przegląd)

Główny ekran: czy bot działa i gdzie, jak długo bez przerwy, wersja kodu, kiedy ostatnio zapisano bazę danych.
Przyciski **Запустить** (Uruchom), **Перезапустить** (Uruchom ponownie) i **Остановить** (Zatrzymaj).

Dopóki bot nie jest w pełni skonfigurowany, pokazuje się tu lista "Первые шаги" (Pierwsze kroki) z przejściem do
właściwej sekcji. Jeśli komputerów jest kilka, widać, które są online i jak bardzo są obciążone.

### Подключение (Połączenie)

- Klucz bota: sprawdzenie klucza, podpowiedź, jeśli brakuje uprawnień.
- Wybór serwera i zaproszenie bota.

Klucz jest przechowywany tylko na tym komputerze (plik `.env`).

### Основное (Ogólne)

- Nazwa bota: widoczna w panelu, skrótach i instalatorach.
- Nazwa serwera: używana w powitaniach, regulaminie i na obrazkach.
- Pseudonim bota na serwerze.
- Strefa czasowa i jej etykieta, na przykład "20:30 (МСК)" (czas moskiewski).

### Функции (Funkcje)

Każda funkcja bota to osobny blok z przełącznikiem. Rozwiń blok, żeby skonfigurować szczegóły:

- **Poziomy** - ile wiadomości potrzeba na poziom;
- **Urodziny** - o której godzinie wysyłać życzenia;
- **Podania do obsługi** - po ilu dniach można złożyć podanie ponownie;
- **Ochrona** - progi floodu, timeouty, ochrona przed rajdami;
- **Muzyka** - klucz VKontakte do playlist;
- **Przekazywanie newsów** - lista kanałów źródłowych.

### Игры и отделы (Gry i działy)

Lista gier do ankiety: emoji na przycisku, nazwa, rola, dodatkowe role działu. Dla każdej gry bot tworzy kategorię z
kanałami i rolę administratora działu. Jeśli gra ma już własną kategorię, podaj jej ID: bot jej nie przebudowuje,
tylko dodaje uprawnienia administratora działu.

### Роли (Role)

- Nazwy ról administracji i członków, role płci.
- Role za wiadomości, osiągnięcia z warunkami.
- Role z nazwami i ich właściciele.
- Podpowiedzi "komu nadać" dla panelu administratora.
- Role innych botów, które muszą zostać pod wszystkimi pozostałymi.

### Каналы (Kanały)

Nazwy wszystkich kategorii i kanałów, pogrupowane według funkcji. Dla ważnych kanałów możesz podać ID: wtedy kanał
można przemianować w Discordzie, a bot nadal go znajdzie.

### Правила (Regulamin)

Treść regulaminu: wstęp, sekcje z punktami, kary, podpis. Symbole zastępcze:

| Symbol zastępczy | Co jest wstawiane |
|---|---|
| `{server}` | nazwa serwera |
| `{games}` | lista gier |
| `{welcome}` | link do kanału z ankietą |
| `{girls}`, `{boys}` | kanały 18+ |

Przycisk **Опубликовать в Discord** (Opublikuj na Discordzie) ponownie publikuje regulamin na kanale z regulaminem.

### Оформление (Wygląd)

Tło, kolory i napisy karty nowego członka z podglądem na żywo. Te same kolory są używane w kartach filmów.

### Компьютеры (Komputery)

Tryb kilku komputerów i hostingu. Więcej w [osobnej sekcji](#kilka-komputerów-i-hosting).

### Обслуживание (Konserwacja)

- Sprawdzanie i budowanie serwera, publikowanie regulaminu.
- Aktualizacje: wersja kodu, rozsyłanie na inne komputery, sprawdzanie.
- Kopie zapasowe bazy danych.
- Autostart z Windows, skrót na pulpicie, szybki dostęp do plików.

### Журнал (Dziennik)

Logi bota, dyspozytora i samego panelu. Wyszukiwanie, filtr "Только ошибки" (Tylko błędy), aktualizacja w czasie
rzeczywistym.

### Po zapisaniu

Bot stosuje nowe ustawienia po ponownym uruchomieniu. Po **Сохранить** (Zapisz) panel proponuje **Перезапустить
сейчас** (Uruchom ponownie teraz). Jeśli komputerów jest kilka, ustawienia od razu trafiają także do pozostałych.

---

## Co bot tworzy na serwerze

Nazwy można zmienić w sekcji **Каналы** (Kanały). Jeśli kanał o takiej nazwie już istnieje, bot go używa. Nazwy
kanałów są po rosyjsku; tabela podaje tłumaczenia.

| Kategoria | Kanały |
|---|---|
| **Informacje** | regulamin, start (ankieta), nowi, newsy |
| **Czat** | czat ogólny, memy; kanały 18+, jeśli włączone |
| **Aktywność** | kalendarz, poziomy, osiągnięcia, pomysły, najlepsze |
| **Głos** | zarządzanie pokojami, "Создать канал" (Utwórz kanał), licznik członków |
| **Gra** (po jednej na grę) | newsy, czat, screenshoty, "Создать канал" (Utwórz kanał) |
| **Kino** | afisz, wybór, sala kinowa |
| **Podania do obsługi** | złóż podanie, podania, oczekiwanie na rozmowę |
| **Rodzina** | jeśli włączona |
| **Administracja** | panel administratora, minipanel, panel moderatora, czaty, logi, oceny, ustawienia kina |

Role: członek, nowa osoba bez ankiety, główny administrator, główny moderator, administracja, moderator, role płci,
role gier i administratorzy działów, poziomy, osiągnięcia, solenizant, kinoman.

Uprawnienia:

- nowa osoba bez ankiety widzi tylko regulamin, kanał z ankietą i powitania;
- kategorię gry widzą tylko ci, którzy wybrali tę grę;
- administrator działu moderuje tylko swój dział;
- strefę administracji widzą tylko administracja i główny moderator; moderatorzy widzą swój panel moderatora i czat
  moderatorów.

---

## Kilka komputerów i hosting

Bota można zainstalować na kilku komputerach (Twoim, kolegów - do pięciu i więcej) oraz na hostingu. W danej chwili
działa dokładnie **jedna kopia**:

- jeśli komputer, na którym działa bot, się wyłączy, po około minucie bot kontynuuje pracę na innym;
- **najmniej obciążony komputer** (domyślnie włączone): każdy komputer zgłasza swoje obciążenie. Jeśli ktoś zacznie
  grać na komputerze z botem i jest on mocno obciążony, a inny jest wyraźnie mniej, bot przenosi się tam. Przeniesienie
  następuje nie częściej niż raz na 10 minut i nigdy podczas muzyki;
- bez tego trybu bot działa ściśle według **numeru w kolejce**: nr 1 zawsze przejmuje bota, nr 2 go zastępuje;
- tryb **"Только по кнопке"** (Tylko na przycisk): taki komputer nigdy sam nie przejmie bota. Bot przeniesie się na
  niego tylko wtedy, gdy klikniesz **Забрать бота сюда** (Zabierz bota tutaj);
- baza danych (poziomy, urodziny, filmy), ustawienia i aktualizacje przenoszą się razem z botem.

Wszystko to odbywa się przez prywatny kanał serwisowy `bot-sync` na Twoim serwerze, bez usług zewnętrznych.

<p align="center">
  <img src="docs/manager_computers.pl.png" width="88%" alt="Sekcja Komputery">
</p>

**Jak to włączyć**

1. Sekcja **Компьютеры** (Komputery) → **Включить синхронизацию** (Włącz synchronizację), a potem zgódź się na
   ponowne uruchomienie bota.
2. W bloku "Установщик для другого компьютера" (Instalator dla innego komputera) podaj nazwę, typ, numer w kolejce i
   tryb, i kliknij **Собрать на рабочий стол** (Zbuduj na pulpit).
3. Przekaż archiwum na tamten komputer osobiście (pendrive, prywatna wiadomość): zawiera klucz bota.
4. Tam rozpakuj archiwum i uruchom `УСТАНОВИТЬ.bat`. Nic więcej nie jest potrzebne.

**Możesz zarządzać z dowolnego komputera.** Sekcja "Компьютеры" (Komputery) pokazuje wszystkie komputery: gdzie działa
bot, kto jest w rezerwie, kto jest offline i jak bardzo każdy jest obciążony. Przyciski działają niezależnie od tego,
gdzie jest bot:

| Przycisk | Co robi |
|---|---|
| Перезапустить бота (Uruchom bota ponownie) | restartuje bota tam, gdzie obecnie działa |
| Забрать бота на этот компьютер (Zabierz bota na ten komputer) | przenosi bota tutaj i go przypina: kolejka i obciążenie nie obowiązują |
| Вернуть по приоритету (Wróć do priorytetu) | zdejmuje przypięcie |
| Опубликовать обновление (Opublikuj aktualizację; sekcja "Обслуживание" (Konserwacja)) | wysyła kod i ustawienia na wszystkie komputery |

W Discordzie to samo pokazuje komenda `/status`.

### Hosting i Linux

Bot działa też bez Windows: na VPS, w Dockerze lub na hostingu z panelem dla botów. Hostingiem może być jeden z
komputerów w kolejce (na przykład zawsze włączony nr 1) albo jedyne miejsce, gdzie działa bot.

W sekcji **Компьютеры** (Komputery) wybierz typ "Хостинг или сервер" (Hosting lub serwer) i zbuduj archiwum. W środku
jest `ПРОЧТИ-ХОСТИНГ.txt` (READ-HOSTING.txt):

| Opcja | Jak uruchomić |
|---|---|
| **VPS** (Ubuntu, Debian) | rozpakuj i uruchom `bash install/install.sh`: skrypt instaluje wszystko i włącza autostart (usługa `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Hosting z panelem** (Pterodactyl i podobne) | wgraj pliki, plik startowy to `supervisor.py`, zależności są w `requirements.txt` |

Jeśli synchronizacja nie jest włączona, bot będzie działał tylko na hostingu. Na własnym komputerze trzeba go wtedy
zatrzymać, w przeciwnym razie uruchomią się dwa boty.

Można też bez archiwum: skopiuj `.env.example` do `.env` i wpisz klucz bota oraz ID serwera. Nazwę i numer w kolejce
ustawia się zmiennymi środowiskowymi `HOST_NAME` i `HOST_PRIORITY`.

---

## Komendy bota

Większość funkcji działa na przyciskach na kanałach: ankieta, panel administratora, pokoje, kino.

| Dla wszystkich | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | muzyka |
| `/picks` (`mine: True` dla własnych) | kolekcje utworów: wspólna i Twoja |
| `/contracts-report` | kontrakty rodziny z tygodnia: rachunki, pieniądze, skarbiec |
| `/cinema-remote` | pilot sali kinowej (tryb ciszy i udzielanie głosu są dla prowadzących) |
| `/room ...` | Twój własny pokój głosowy: nazwa, limit, blokada, zaproszenie, wyrzucenie |
| `/rank` `/top` `/achievements` | poziom, ranking, osiągnięcia |
| `/birthday set` `/birthday list` `/birthday privacy` | urodziny |
| `/remind` | przypomnienie: `30м`, `2ч`, `1д` lub `18:30` (minuty, godziny, dni) |

| Dla administracji | |
|---|---|
| `/setup` | zbudować lub dokończyć budowanie serwera (to samo co w panelu) |
| `/setup-check` | pokazać, co utworzy `/setup`, niczego nie zmieniając |
| `/rules` | opublikować regulamin ponownie |
| `/panels` | opublikować panel ankiety ponownie |
| `/dept-admin add` / `remove` | mianować lub odwołać administratora działu |
| `/birthday add` / `remove` | urodziny dla członka |
| `/digest` | podsumowanie tygodnia od razu |
| `/status` | gdzie działa bot, wszystkie komputery |
| `/welcome-test` | karta powitalna na sobie |

---

## Aktualizacja

Pobierz nowy ZIP z tej strony i skopiuj pliki do folderu bota, zastępując stare. **Nie zastępuj**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- folderu `runtime`.

Potem w panelu: **Обзор → Перезапустить** (Przegląd → Uruchom ponownie).

Jeśli komputerów jest kilka, zaktualizuj jeden i kliknij **Обслуживание → Опубликовать обновление** (Konserwacja →
Opublikuj aktualizację): pozostałe zaktualizują się same w ciągu minuty.

---

## Rozwiązywanie problemów

| Problem | Co zrobić |
|---|---|
| Bot jest offline | **Обзор → Запустить** (Przegląd → Uruchom). Szczegóły są w sekcji **Журнал** (Dziennik) |
| "Ключ не подходит" (Klucz nie pasuje) | W portalu: Bot → **Reset Token**, wklej nowy klucz w **Подключение** (Połączenie) |
| Bot nie widzi członków ani treści wiadomości | Server Members Intent i Message Content Intent nie są włączone (krok 1). **Подключение** (Połączenie) pokazuje, który z nich jest wyłączony |
| Bot nie nadaje ról | Rola bota musi być powyżej ról, które nadaje: Server Settings → Roles |
| Brak komend ukośnikowych | Poczekaj minutę po pierwszym uruchomieniu i zrestartuj Discorda (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube blokuje serwer bota (najczęściej na hostingu). Bot sam szuka wtedy utworu na VK i SoundCloud. Żeby przywrócić YouTube: zaloguj się w YouTube w przeglądarce, wyeksportuj ciasteczka do `cookies.txt` rozszerzeniem takim jak "Get cookies.txt LOCALLY", połóż plik obok bota i wpisz jego ścieżkę w **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` w `.env`) |
| Muzyka z VK nie gra | Potrzebny jest klucz VKontakte (**Функции → Музыка**). "Token is invalid" oznacza, że potrzebujesz nowego klucza |
| Członek wrócił na serwer, a ankieta mówi "już wypełniona" | Bot pamięta teraz role członków, którzy odchodzą, i oddaje je po powrocie. Nie oddaje ról administratora ani moderatora: te nadaje administracja |
| Muzyka nie gra | Instalator sam instaluje FFmpeg. Jeśli się nie udało: `winget install Gyan.FFmpeg` i uruchom komputer ponownie. Ścieżkę do FFmpeg można ustawić w **Функции → Музыка** (Funkcje → Muzyka) |
| Obrazki się nie rysują po włączeniu bez internetu | Windows (Smart App Control) czasem blokuje bibliotekę obrazów bez sieci. Uruchom bota ponownie, gdy wróci internet |
| Błędy bota | Bot zapisuje je na kanale logów w strefie administracji oraz w **Журнал** (Dziennik) |

---

## Pliki i ręczna konfiguracja

Wszystko poniżej zmienia się w panelu. Pliki przydają się do kopii zapasowej lub przeniesienia na inny komputer.

| Plik | Co zawiera |
|---|---|
| `Запуск.bat` | otwiera panel sterowania |
| `УСТАНОВИТЬ.bat` | instalacja lub ponowna instalacja na tym komputerze |
| `settings.json` | Twoje ustawienia: tylko to, co różni się od `settings.example.json` |
| `settings.example.json` | wszystkie ustawienia z wartościami domyślnymi, nie zmieniaj go |
| `rules.json` | regulamin serwera, jeśli go zmieniłeś (w przeciwnym razie używany jest `rules.example.json`) |
| `.env` | klucz bota, ID serwera i dane usługi synchronizacji - **nikomu nie pokazuj** |
| `host.json` | nazwa tego komputera, numer w kolejce i tryb |
| `assets/welcome_bg.png` | Twoje tło karty nowego członka |
| `bot.db` | baza danych: poziomy, urodziny, filmy; kopie są w `runtime/backups` |

---

## Bezpieczeństwo

- Klucz bota (`.env`) i baza danych (`bot.db`) są przechowywane tylko na Twoich komputerach i nigdy nie trafiają do gita
  (zobacz `.gitignore`).
- Jeśli klucz mógł wyciec, kliknij **Reset Token** w portalu i wklej nowy klucz w panelu.
- Bot niczego nie usuwa na serwerze:
  - na istniejących kanałach tylko **dodaje** uprawnienia własnych ról (nowa osoba bez ankiety, administrator działu)
    i nie rusza innych uprawnień;
  - w pełni konfiguruje tylko własne kategorie serwisowe: strefę administracji i kategorie gier, które sam utworzył.

---

## Dla programistów

- Bot jest napisany w Pythonie z użyciem discord.py. Punkt wejścia to `bot.py`, funkcje są w `cogs/`.
- Dyspozytor wielu komputerów to `supervisor.py` i `sync.py`.
- Panel sterowania to pakiet `manager/` (Tkinter i motyw sv-ttk). Struktura panelu i zasady projektowe są opisane w
  [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Sprawdzenie sekcji panelu bez uruchamiania prawdziwego bota:
  `python -m manager.devtools check <section>`.
- Sprawdzenie, czy każde ustawienie da się edytować w panelu: `python -m manager.coverage`.
- Testy: `python -m pytest tests` (kontrakty, odtwarzacz, pokoje, pilot kina; Discord nie jest potrzebny).
- Ikony odtwarzacza: `python tools/make_icons.py` rysuje `assets/icons/*.png`; bot wgrywa je jako emoji aplikacji.

## Licencja

Kod jest na licencji [MIT](LICENSE). Czcionka Inter jest na licencji [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Ikony to Segoe Fluent Icons z Windows.
