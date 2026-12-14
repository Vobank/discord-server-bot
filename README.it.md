# Bot per un server Discord di gaming

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [**Italiano**](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Un bot in lingua russa che costruisce da solo il server e vi mantiene l'ordine: un questionario per i nuovi arrivati,
reparti di gioco con i propri amministratori, musica, stanze vocali personali, livelli e traguardi, compleanni, un
cinema, candidature per lo staff, protezione dallo spam e molto altro.

Tutto si configura nel **pannello di controllo**, un normale programma per Windows, senza modificare file e senza
programmare. Il bot può funzionare su più computer e su un host: se uno si spegne, il bot continua da solo su un altro.

Nota: l'interfaccia del bot (nomi di canali e ruoli, pulsanti, messaggi) è in russo. I nomi russi che vedi o digiti
restano invariati qui sotto, con una spiegazione in italiano tra parentesi.

<p align="center">
  <img src="docs/manager_overview.it.png" width="88%" alt="Pannello di controllo: panoramica">
</p>
<p align="center"><sub>In questi screenshot il testo del pannello è tradotto; il pannello vero e proprio è in russo.</sub></p>

<p align="center">
  <img src="docs/welcome.it.png" width="44%" alt="Scheda del nuovo membro">
  <img src="docs/film.it.png" width="44%" alt="Scheda del film nel cinema">
</p>

## Indice

1. [Funzionalità](#funzionalità)
2. [Cosa serve](#cosa-serve)
3. [Installazione](#installazione)
4. [Pannello di controllo](#pannello-di-controllo)
5. [Cosa crea il bot sul server](#cosa-crea-il-bot-sul-server)
6. [Più computer e hosting](#più-computer-e-hosting)
7. [Comandi del bot](#comandi-del-bot)
8. [Aggiornamento](#aggiornamento)
9. [Risoluzione dei problemi](#risoluzione-dei-problemi)
10. [File e configurazione manuale](#file-e-configurazione-manuale)
11. [Sicurezza](#sicurezza)
12. [Per gli sviluppatori](#per-gli-sviluppatori)

---

## Funzionalità

| Funzionalità | Cosa fa |
|---|---|
| **Questionario per i nuovi arrivati** | Un nuovo arrivato vede solo il regolamento e il canale del questionario. Sceglie genere, data di nascita e giochi, e solo allora il server si apre. Il questionario non si può aggirare: i ruoli assegnati da altri bot restano in attesa finché non è compilato |
| **Reparti di gioco** | Ogni gioco ha un proprio ruolo, una categoria di canali (notizie, chat, screenshot, "Создать канал" (Crea canale)) e un proprio amministratore di reparto. Modera solo il suo reparto |
| **Pannello admin in Discord** | Assegnare e togliere ruoli, avvisi, timeout, kick e ban con un motivo scelto dal regolamento, annunci, compleanni dei membri, suggerimenti su «chi dovrebbe ricevere quale ruolo» |
| **Pannello moderatori** | Un pannello separato per i moderatori: solo punizioni, nessun pulsante pericoloso |
| **Scheda del nuovo membro** | Un'immagine di benvenuto con l'avatar e il numero del membro. Sfondo e colori personalizzati |
| **Musica** | `/play` per nome o link (YouTube, VKontakte, SoundCloud), playlist, generi, radio. Il player è un'unica scheda: copertina, titolo, volume, avanzamento, ripetizione. Raccolte: una comune (tutto ciò che è stato riprodotto) e una personale per ogni membro |
| **Stanze vocali personali** | Un membro entra in "Создать канал" (Crea canale) e ottiene una stanza tutta sua: può bloccarla (nel nome compare 🔒), rinominarla, impostare un limite, invitare o cacciare qualcuno. Una stanza vuota viene eliminata automaticamente |
| **Livelli e traguardi** | Livelli per i messaggi, ruoli per l'attività, traguardi come "Полуночник" (Nottambulo) e "Меломан" (Melomane), classifiche |
| **Compleanni** | Auguri nel calendario, un ruolo di compleanno per la giornata, festività |
| **Cinema** | Proiezioni con annuncio e promemoria, una scheda del film con copertina, ricerca di un film per titolo o per attore, una selezione di film con votazione, un evento in "Мероприятия" (Eventi). Un telecomando per il conduttore nella sala: modalità silenziosa, «alza la mano», dare la parola |
| **Candidature per lo staff** | Un questionario per moderatori e amministratori, revisione con pulsanti, un canale vocale per il colloquio |
| **Famiglia** | Per GTA RP e giochi simili: candidature alla famiglia, risorse umane, un periodo di prova, un parco veicoli e contratti: radunare una squadra con un timer, quote di conti e denaro, una lista ombra, un report settimanale |
| **Protezione** | Flood, ripetizioni, menzioni di massa, link di phishing, raid, account nuovi |
| **Idee e albo d'onore** | Idee con votazione, migliori messaggi in base alle reazioni, un riepilogo settimanale, promemoria `/remind` |
| **Canali solo foto** | Nei canali di «screenshot» il bot elimina i messaggi senza immagini |
| **Contatore dei membri** | Un canale vocale con il numero dei membri |
| **Canali 18+** | Canali chiusi per ragazze e ragazzi dai 18 anni in su, accesso in base ai dati del questionario |
| **Inoltro delle notizie** | Copia i post di un canale di un altro server nel tuo canale |
| **Niente messaggi di thread** | Rimuove in tutti i canali il messaggio di sistema «ha avviato un thread»; il thread rimane |

Ogni funzionalità si può disattivare. Una funzionalità disattivata non viene caricata e non crea canali.

---

## Cosa serve

- Un computer con **Windows 10 o 11** acceso quasi sempre: il bot funziona finché il computer è acceso.
  Puoi aggiungere altri computer o un host, e così il bot non si spegne mai.
- Un tuo server Discord di cui sei proprietario o amministratore.
- 15 minuti. Python, FFmpeg e tutto il resto vengono installati dal programma di installazione.

Non hai Windows? Il bot funziona anche su un server Linux o in Docker, vedi [hosting](#hosting-e-linux).

---

## Installazione

### Passo 1. Creare il bot in Discord

1. Apri [discord.com/developers/applications](https://discord.com/developers/applications) e accedi.
2. Clicca su **New Application**, inserisci il nome del bot e clicca su **Create**.
3. Apri la sezione **Bot** a sinistra:
   - clicca su **Reset Token**, poi su **Copy**. È la chiave (token) del bot, ti servirà nel passo 3.
     La chiave dà pieno accesso al bot: non mostrarla a nessuno;
   - più in basso, nel blocco **Privileged Gateway Intents**, attiva **Server Members Intent** e
     **Message Content Intent**, poi clicca su **Save Changes**.
4. Facoltativo: in **General Information** carica un avatar e una descrizione per il bot.

### Passo 2. Scaricare e installare

1. In alto in questa pagina clicca su **Code**, poi su **Download ZIP**.
2. Decomprimi l'archivio: clic destro → **Estrai tutto** ("Извлечь всё").
3. Nella cartella decompressa fai doppio clic su **`УСТАНОВИТЬ.bat`** (INSTALLA.bat).
   Se Windows mostra «Windows ha protetto il PC» ("Система Windows защитила ваш компьютер"), clicca su
   **Ulteriori informazioni** ("Подробнее") → **Esegui comunque** ("Выполнить в любом случае").
4. Aspetta 5-10 minuti. Il programma di installazione installa Python, FFmpeg, Deno e le librerie del bot, e copia il
   bot nella cartella `C:\Users\<name>\DiscordBot`. Alla fine si apre il **pannello di controllo** e sul desktop
   compare un collegamento.

> **Come aprire il pannello in seguito.** Con il collegamento sul desktop o con il file **`Запуск.bat`** (Avvia.bat).
> Si trova nella cartella del bot (`C:\Users\<name>\DiscordBot`) e nella cartella scaricata. Il `Запуск.bat` scaricato
> trova da solo il bot installato.

### Passo 3. Collegare il bot

Il pannello si apre sulla sezione **Подключение** (Connessione).

1. Incolla la chiave del bot ottenuta nel passo 1 e clicca su **Проверить** (Verifica). Il pannello mostra il nome del
   bot e se i permessi necessari sono attivi.
2. Clicca su **Пригласить** (Invita), scegli il tuo server e conferma. Il bot ha bisogno dei diritti di
   amministratore per creare canali e ruoli.
3. Clicca di nuovo su **Проверить** (Verifica) e scegli il server nell'elenco.
4. In fondo alla finestra clicca su **Сохранить** (Salva) (oppure Ctrl+S).

### Passo 4. Configurarlo per il tuo server

Scorri le sezioni a sinistra. Ognuna è descritta in dettaglio più sotto, in [Pannello di controllo](#pannello-di-controllo).

- **Основное** (Generale) - il nome del bot, il nome del server, il fuso orario.
- **Функции** (Funzionalità) - cosa attivare e come configurarlo.
- **Игры и отделы** (Giochi e reparti) - i giochi per il questionario e le loro categorie.
- **Роли** (Ruoli), **Каналы** (Canali) - i nomi. Se sul server esiste già un ruolo o un canale con quel nome, il bot
  usa quello esistente.
- **Правила** (Regolamento) - il testo del regolamento del server.
- **Оформление** (Aspetto) - lo sfondo e i colori della scheda del nuovo membro, con anteprima.

Le modifiche vengono memorizzate solo dopo **Сохранить** (Salva). Fino ad allora puoi annullarle con il pulsante
**Отменить** (Annulla) in fondo alla finestra.

### Passo 5. Costruire il server

1. Apri **Обслуживание** (Manutenzione) → **Что создаст бот** (Cosa creerà il bot) → **Проверить** (Verifica). Compare
   un elenco dei ruoli e dei canali mancanti. Non viene modificato nulla.
2. Clicca su **Построить сервер** (Costruisci il server). Il bot crea ciò che manca e posiziona i pannelli con i
   pulsanti. Non elimina nulla e non tocca i canali esistenti.
3. In Discord apri **Impostazioni server → Ruoli** e trascina il ruolo del bot il più in alto possibile, sotto il
   ruolo del proprietario. Il bot può assegnare solo ruoli che stanno sotto il suo.
4. Clicca ancora una volta su **Построить сервер** (Costruisci il server): il bot mette i ruoli in ordine.

### Passo 6. Avviare il bot

Apri **Обзор** (Panoramica) e clicca su **Запустить** (Avvia). Dopo qualche secondo lo stato sotto il nome del bot
diventa "Работает на этом ПК" (In esecuzione su questo PC). Dopodiché il bot si avvia da solo insieme a Windows.

Controlla il risultato: entra nel server da un secondo account e compila il questionario come nuovo arrivato.

---

## Pannello di controllo

Il pannello si apre con il collegamento sul desktop o con il file `Запуск.bat`. Le sezioni sono a sinistra, e sotto il
nome del bot c'è il suo stato attuale.
Il tema segue Windows (chiaro o scuro); si può cambiare nella sezione "О программе" (Informazioni).

<p align="center">
  <img src="docs/manager_features.it.png" width="88%" alt="La sezione Funzionalità">
</p>

### Обзор (Panoramica)

La schermata principale: se il bot è in funzione e dove, da quanto tempo senza interruzioni, la versione del codice,
quando è stato eseguito l'ultimo salvataggio del database. Pulsanti **Запустить** (Avvia), **Перезапустить**
(Riavvia) e **Остановить** (Arresta).

Finché il bot non è completamente configurato, qui viene mostrato un elenco "Первые шаги" (Primi passi) con un
collegamento alla sezione giusta. Se ci sono più computer, vedi quali sono online e quanto sono carichi.

### Подключение (Connessione)

- La chiave del bot: verifica della chiave, un suggerimento se mancano dei permessi.
- Scelta del server e invito del bot.

La chiave è conservata solo su questo computer (il file `.env`).

### Основное (Generale)

- Il nome del bot: mostrato nel pannello, nei collegamenti e nei programmi di installazione.
- Il nome del server: usato nei saluti, nel regolamento e nelle immagini.
- Il nickname del bot sul server.
- Il fuso orario e la sua etichetta, per esempio "20:30 (МСК)" (ora di Mosca).

### Функции (Funzionalità)

Ogni funzionalità del bot è un blocco a sé con un interruttore. Espandi il blocco per configurare i dettagli:

- **Livelli** - quanti messaggi servono per livello;
- **Compleanni** - a che ora inviare gli auguri;
- **Candidature per lo staff** - dopo quanti giorni ci si può candidare di nuovo;
- **Protezione** - soglie di flood, timeout, protezione dai raid;
- **Musica** - la chiave VKontakte per le playlist;
- **Inoltro delle notizie** - l'elenco dei canali di origine.

### Игры и отделы (Giochi e reparti)

L'elenco dei giochi per il questionario: l'emoji sul pulsante, il nome, il ruolo, i ruoli aggiuntivi del reparto. Per
ogni gioco il bot crea una categoria con canali e un ruolo di amministratore di reparto. Se un gioco ha già una sua
categoria, inserisci il suo ID: il bot non la ricostruisce, aggiunge solo i diritti dell'amministratore di reparto.

### Роли (Ruoli)

- Nomi dei ruoli di amministrazione e dei membri, ruoli di genere.
- Ruoli per i messaggi, traguardi con condizioni.
- Ruoli con nome e relativi titolari.
- Suggerimenti «a chi assegnarlo» per il pannello admin.
- Ruoli di altri bot che devono restare sotto tutti gli altri.

### Каналы (Canali)

Nomi di tutte le categorie e di tutti i canali, raggruppati per funzionalità. Per i canali importanti puoi inserire un
ID: così il canale può essere rinominato in Discord e il bot lo troverà comunque.

### Правила (Regolamento)

Il testo del regolamento: un'introduzione, sezioni con punti, punizioni, una firma. Segnaposto:

| Segnaposto | Cosa viene inserito |
|---|---|
| `{server}` | il nome del server |
| `{games}` | l'elenco dei giochi |
| `{welcome}` | un link al canale del questionario |
| `{girls}`, `{boys}` | i canali 18+ |

Il pulsante **Опубликовать в Discord** (Pubblica su Discord) ripubblica il regolamento nel canale del regolamento.

### Оформление (Aspetto)

Lo sfondo, i colori e le didascalie della scheda del nuovo membro con anteprima dal vivo. Gli stessi colori sono usati
nelle schede dei film.

### Компьютеры (Computer)

La modalità con più computer e l'hosting. Maggiori dettagli nella [sezione dedicata](#più-computer-e-hosting).

### Обслуживание (Manutenzione)

- Verifica e costruzione del server, pubblicazione del regolamento.
- Aggiornamenti: la versione del codice, distribuzione agli altri computer, verifica.
- Backup del database.
- Avvio automatico con Windows, un collegamento sul desktop, accesso rapido ai file.

### Журнал (Registro)

Registri del bot, del dispatcher e del pannello stesso. Ricerca, un filtro "Только ошибки" (Solo errori),
aggiornamento in tempo reale.

### Dopo il salvataggio

Il bot applica le nuove impostazioni dopo un riavvio. Dopo **Сохранить** (Salva) il pannello propone
**Перезапустить сейчас** (Riavvia ora). Se ci sono più computer, le impostazioni vengono inviate subito anche agli
altri.

---

## Cosa crea il bot sul server

I nomi si possono cambiare nella sezione **Каналы** (Canali). Se esiste già un canale con quel nome, il bot lo usa.
I nomi dei canali sono in russo; la tabella ne dà le traduzioni.

| Categoria | Canali |
|---|---|
| **Informazioni** | regolamento, inizio (il questionario), nuovi arrivati, notizie |
| **Chat** | chat generale, meme; canali 18+, se attivati |
| **Attività** | calendario, livelli, traguardi, idee, i migliori |
| **Vocale** | gestione delle stanze, "Создать канал" (Crea canale), contatore dei membri |
| **Gioco** (una per gioco) | notizie, chat, screenshot, "Создать канал" (Crea canale) |
| **Cinema** | locandina, selezione, sala del cinema |
| **Candidature per lo staff** | candidarsi, candidature, attesa del colloquio |
| **Famiglia** | se attivata |
| **Admin** | pannello admin, mini-pannello, pannello moderatori, chat, registri, valutazioni, impostazioni del cinema |

Ruoli: membro, nuovo arrivato senza questionario, capo amministratore, capo moderatore, amministrazione, moderatore,
ruoli di genere, ruoli dei giochi e amministratori di reparto, livelli, traguardi, festeggiato, cinefilo.

Permessi:

- un nuovo arrivato senza questionario vede solo il regolamento, il canale del questionario e i saluti;
- la categoria di un gioco è visibile solo a chi ha scelto quel gioco;
- un amministratore di reparto modera solo il proprio reparto;
- l'area admin è visibile solo all'amministrazione e al capo moderatore; i moderatori vedono il proprio pannello
  moderatori e la chat dei moderatori.

---

## Più computer e hosting

Il bot può essere installato su più computer (i tuoi, quelli dei tuoi amici - fino a cinque e oltre) e su un host. In
ogni momento funziona esattamente **una copia**:

- se il computer su cui gira il bot si spegne, dopo circa un minuto il bot continua su un altro;
- **il computer più libero** (attivo di default): ogni computer comunica il proprio carico. Se qualcuno si mette a
  giocare sul computer con il bot e questo è molto carico mentre un altro è sensibilmente più libero, il bot si
  sposta lì. Lo spostamento avviene al massimo una volta ogni 10 minuti e mai durante la musica;
- senza questa modalità il bot funziona rigorosamente per **numero d'ordine**: il n. 1 prende sempre il bot, il n. 2
  lo sostituisce;
- la modalità **"Только по кнопке"** (Solo con pulsante): un computer così non prende mai il bot da solo. Il bot si
  sposta lì solo se clicchi su **Забрать бота сюда** (Prendi il bot qui);
- il database (livelli, compleanni, film), le impostazioni e gli aggiornamenti si spostano insieme al bot.

Tutto questo passa dal canale di servizio privato `bot-sync` sul tuo server, senza servizi di terze parti.

<p align="center">
  <img src="docs/manager_computers.it.png" width="88%" alt="La sezione Computer">
</p>

**Come attivarlo**

1. La sezione **Компьютеры** (Computer) → **Включить синхронизацию** (Attiva la sincronizzazione), poi accetta di
   riavviare il bot.
2. Nel blocco "Установщик для другого компьютера" (Programma di installazione per un altro computer) inserisci nome,
   tipo, numero d'ordine e modalità, e clicca su **Собрать на рабочий стол** (Crea sul desktop).
3. Consegna l'archivio a quel computer di persona (una chiavetta USB, un messaggio privato): contiene la chiave del
   bot.
4. Lì decomprimi l'archivio ed esegui `УСТАНОВИТЬ.bat`. Non serve altro.

**Puoi gestire da qualsiasi computer.** La sezione "Компьютеры" (Computer) mostra tutti i computer: dove funziona il
bot, chi è in standby, chi è offline e quanto è carico ciascuno. I pulsanti agiscono dove si trova il bot:

| Pulsante | Cosa fa |
|---|---|
| Перезапустить бота (Riavvia il bot) | riavvia il bot dove gira al momento |
| Забрать бота на этот компьютер (Porta il bot su questo computer) | sposta qui il bot e lo blocca: ordine e carico non valgono |
| Вернуть по приоритету (Ripristina per priorità) | rimuove il blocco |
| Опубликовать обновление (Pubblica l'aggiornamento; sezione "Обслуживание" (Manutenzione)) | invia codice e impostazioni a tutti i computer |

In Discord il comando `/status` mostra la stessa cosa.

### Hosting e Linux

Il bot funziona anche senza Windows: su un VPS, in Docker o su un host con un pannello per bot. L'host può essere uno
dei computer in coda (per esempio un n. 1 sempre acceso) oppure l'unico posto in cui gira il bot.

Nella sezione **Компьютеры** (Computer) scegli il tipo "Хостинг или сервер" (Host o server) e crea l'archivio.
Dentro c'è `ПРОЧТИ-ХОСТИНГ.txt` (LEGGIMI-HOSTING.txt):

| Opzione | Come avviare |
|---|---|
| **VPS** (Ubuntu, Debian) | decomprimi ed esegui `bash install/install.sh`: lo script installa tutto e attiva l'avvio automatico (il servizio `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Host con pannello** (Pterodactyl e simili) | carica i file, il file di avvio è `supervisor.py`, le dipendenze sono in `requirements.txt` |

Se la sincronizzazione non è attiva, il bot funzionerà solo sull'host. Sul tuo computer va allora fermato, altrimenti
partiranno due bot.

Si può anche senza l'archivio: copia `.env.example` in `.env` e inserisci la chiave del bot e l'ID del server. Il nome
e il numero d'ordine si impostano con le variabili d'ambiente `HOST_NAME` e `HOST_PRIORITY`.

---

## Comandi del bot

Gran parte delle funzionalità si usa con i pulsanti nei canali: il questionario, il pannello admin, le stanze, il
cinema.

| Per tutti | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | musica |
| `/picks` (`mine: True` per le tue) | raccolte di brani: quella comune e la tua |
| `/contracts-report` | contratti della famiglia per una settimana: conti, denaro, cassa |
| `/cinema-remote` | telecomando della sala del cinema (modalità silenziosa e dare la parola sono per i conduttori) |
| `/room ...` | la tua stanza vocale: nome, limite, blocco, invito, kick |
| `/rank` `/top` `/achievements` | livello, classifica, traguardi |
| `/birthday set` `/birthday list` `/birthday privacy` | compleanni |
| `/remind` | un promemoria: `30м`, `2ч`, `1д` oppure `18:30` (minuti, ore, giorni) |

| Per l'amministrazione | |
|---|---|
| `/setup` | costruire o completare la costruzione del server (come nel pannello) |
| `/setup-check` | mostrare cosa creerà `/setup`, senza cambiare nulla |
| `/rules` | ripubblicare il regolamento |
| `/panels` | ripubblicare il pannello del questionario |
| `/dept-admin add` / `remove` | nominare o rimuovere un amministratore di reparto |
| `/birthday add` / `remove` | un compleanno per un membro |
| `/digest` | il riepilogo della settimana subito |
| `/status` | dove funziona il bot, tutti i computer |
| `/welcome-test` | la scheda di benvenuto su te stesso |

---

## Aggiornamento

Scarica il nuovo ZIP da questa pagina e copia i file nella cartella del bot, sostituendo quelli esistenti. **Non
sostituire**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- la cartella `runtime`.

Poi nel pannello: **Обзор → Перезапустить** (Panoramica → Riavvia).

Se ci sono più computer, aggiorna uno e clicca su **Обслуживание → Опубликовать обновление** (Manutenzione →
Pubblica l'aggiornamento): gli altri si aggiornano da soli entro un minuto.

---

## Risoluzione dei problemi

| Problema | Cosa fare |
|---|---|
| Il bot è offline | **Обзор → Запустить** (Panoramica → Avvia). I dettagli sono nella sezione **Журнал** (Registro) |
| "Ключ не подходит" (La chiave non va bene) | Sul portale: Bot → **Reset Token**, incolla la nuova chiave in **Подключение** (Connessione) |
| Il bot non vede i membri o il testo dei messaggi | Server Members Intent e Message Content Intent non sono attivi (passo 1). **Подключение** (Connessione) mostra quale dei due è disattivato |
| Il bot non assegna i ruoli | Il ruolo del bot deve stare sopra i ruoli che assegna: Impostazioni server → Ruoli |
| Nessun comando slash | Aspetta un minuto dopo il primo avvio e riavvia Discord (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube blocca il server del bot (più spesso su un hosting). Il bot allora cerca il brano da solo su VK e SoundCloud. Per riavere YouTube: accedi a YouTube in un browser, esporta i cookie in `cookies.txt` con un'estensione come "Get cookies.txt LOCALLY", metti il file accanto al bot e indica il suo percorso in **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` in `.env`) |
| La musica di VK non parte | Serve una chiave VKontakte (**Функции → Музыка**). "Token is invalid" significa che serve una nuova chiave |
| Un membro è rientrato e il questionario dice «già compilato» | Ora il bot ricorda i ruoli dei membri che escono e li restituisce al rientro. Non restituisce i ruoli di amministratore o moderatore: li assegna l'amministrazione |
| La musica non parte | Il programma di installazione installa FFmpeg da solo. Se non è riuscito: `winget install Gyan.FFmpeg` e riavvia. Il percorso di FFmpeg si può impostare in **Функции → Музыка** (Funzionalità → Musica) |
| Le immagini non vengono disegnate dopo l'attivazione senza internet | Windows (Smart App Control) a volte blocca la libreria delle immagini senza rete. Riavvia il bot quando internet torna |
| Errori del bot | Il bot li scrive nel canale dei registri nell'area admin e nel **Журнал** (Registro) |

---

## File e configurazione manuale

Tutto ciò che segue si modifica nel pannello. I file sono utili per un backup o per il trasferimento su un altro
computer.

| File | Cosa contiene |
|---|---|
| `Запуск.bat` | apre il pannello di controllo |
| `УСТАНОВИТЬ.bat` | installazione o reinstallazione su questo computer |
| `settings.json` | le tue impostazioni: solo ciò che differisce da `settings.example.json` |
| `settings.example.json` | tutte le impostazioni con i valori predefiniti, non modificarlo |
| `rules.json` | il regolamento del server se l'hai modificato (altrimenti si usa `rules.example.json`) |
| `.env` | la chiave del bot, l'ID del server e i dati del servizio di sincronizzazione - **non mostrarlo a nessuno** |
| `host.json` | il nome, il numero d'ordine e la modalità di questo computer |
| `assets/welcome_bg.png` | il tuo sfondo della scheda del nuovo membro |
| `bot.db` | il database: livelli, compleanni, film; le copie sono in `runtime/backups` |

---

## Sicurezza

- La chiave del bot (`.env`) e il database (`bot.db`) sono conservati solo sui tuoi computer e non finiscono mai in
  git (vedi `.gitignore`).
- Se la chiave potrebbe essere trapelata, clicca su **Reset Token** sul portale e incolla la nuova chiave nel pannello.
- Il bot non elimina nulla sul server:
  - nei canali esistenti **aggiunge** soltanto i permessi dei propri ruoli (nuovo arrivato senza questionario,
    amministratore di reparto) e non tocca gli altri permessi;
  - configura completamente solo le proprie categorie di servizio: l'area admin e le categorie di gioco che ha
    creato.

---

## Per gli sviluppatori

- Il bot è scritto in Python con discord.py. Il punto di ingresso è `bot.py`, le funzionalità sono in `cogs/`.
- Il dispatcher multi-computer sono `supervisor.py` e `sync.py`.
- Il pannello di controllo è il pacchetto `manager/` (Tkinter e il tema sv-ttk). La struttura del pannello e le regole
  di design sono descritte in [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Verificare una sezione del pannello senza avviare un bot reale:
  `python -m manager.devtools check <section>`.
- Verificare che ogni impostazione sia modificabile nel pannello: `python -m manager.coverage`.
- Test: `python -m pytest tests` (contratti, player, stanze, telecomando del cinema; Discord non serve).
- Icone del player: `python tools/make_icons.py` disegna `assets/icons/*.png`; il bot le carica come emoji
  dell'applicazione.

## Licenza

Il codice è [MIT](LICENSE). Il font Inter è [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Le icone sono Segoe Fluent Icons di Windows.
