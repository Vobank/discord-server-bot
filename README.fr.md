# Bot pour un serveur Discord de jeux

[English](README.md) | [Deutsch](README.de.md) | [**Français**](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Un bot en russe qui construit lui-même le serveur et y fait régner l'ordre : un questionnaire pour les nouveaux, des
départements de jeux avec leurs propres administrateurs, de la musique, des salons vocaux personnels, des niveaux et
des succès, des anniversaires, un cinéma, des candidatures pour l'équipe, une protection anti-spam et bien plus
encore.

Tout se configure dans le **panneau de contrôle**, un programme Windows ordinaire, sans modifier de fichiers et sans
programmer. Le bot peut fonctionner sur plusieurs ordinateurs et sur un hébergeur : si l'un s'éteint, le bot continue
tout seul sur un autre.

Remarque : l'interface du bot elle-même (noms des salons et des rôles, boutons, messages) est en russe. Les noms russes
que vous voyez ou saisissez sont conservés tels quels ci-dessous, avec une explication en français entre parenthèses.

<p align="center">
  <img src="docs/manager_overview.fr.png" width="88%" alt="Panneau de contrôle : vue d'ensemble">
</p>
<p align="center"><sub>Sur ces captures, le texte du panneau est traduit ; le panneau lui-même est en russe.</sub></p>

<p align="center">
  <img src="docs/welcome.fr.png" width="44%" alt="Carte du nouveau membre">
  <img src="docs/film.fr.png" width="44%" alt="Carte de film dans le cinéma">
</p>

## Sommaire

1. [Fonctionnalités](#fonctionnalités)
2. [Prérequis](#prérequis)
3. [Installation](#installation)
4. [Panneau de contrôle](#panneau-de-contrôle)
5. [Ce que le bot crée sur le serveur](#ce-que-le-bot-crée-sur-le-serveur)
6. [Plusieurs ordinateurs et hébergement](#plusieurs-ordinateurs-et-hébergement)
7. [Commandes du bot](#commandes-du-bot)
8. [Mise à jour](#mise-à-jour)
9. [Dépannage](#dépannage)
10. [Fichiers et configuration manuelle](#fichiers-et-configuration-manuelle)
11. [Sécurité](#sécurité)
12. [Pour les développeurs](#pour-les-développeurs)

---

## Fonctionnalités

| Fonctionnalité | Ce qu'elle fait |
|---|---|
| **Questionnaire des nouveaux** | Un nouveau ne voit que le règlement et le salon du questionnaire. Il choisit son genre, sa date de naissance et ses jeux, puis le serveur s'ouvre. Le questionnaire ne peut pas être contourné : les rôles attribués par d'autres bots attendent qu'il soit rempli |
| **Départements de jeux** | Chaque jeu a son propre rôle, une catégorie de salons (actualités, discussion, captures d'écran, "Создать канал" (Créer un salon)) et son propre administrateur de département. Celui-ci ne modère que son département |
| **Panneau d'administration dans Discord** | Attribuer et retirer des rôles, avertissements, mises en sourdine temporaires, expulsion et bannissement avec un motif choisi dans le règlement, annonces, anniversaires des membres, suggestions « qui devrait recevoir quel rôle » |
| **Panneau des modérateurs** | Un panneau séparé pour les modérateurs : uniquement des sanctions, aucun bouton dangereux |
| **Carte du nouveau membre** | Une image d'accueil avec l'avatar et le numéro du membre. Votre propre arrière-plan et vos propres couleurs |
| **Musique** | `/play` par nom ou par lien (YouTube, VKontakte, SoundCloud), listes de lecture, genres, radio. Le lecteur tient sur une seule carte : pochette, titre, volume, avance rapide, répétition. Collections : une commune (tout ce qui a été joué) et une personnelle pour chaque membre |
| **Salons vocaux personnels** | Un membre rejoint "Создать канал" (Créer un salon) et obtient son propre salon : il peut le verrouiller (🔒 apparaît dans son nom), le renommer, fixer une limite, inviter ou expulser quelqu'un. Un salon vide est supprimé automatiquement |
| **Niveaux et succès** | Niveaux selon les messages, rôles selon l'activité, succès comme "Полуночник" (Oiseau de nuit) et "Меломан" (Mélomane), classements |
| **Anniversaires** | Félicitations dans le calendrier, un rôle d'anniversaire pour la journée, jours fériés |
| **Cinéma** | Séances avec annonce et rappels, une carte de film avec affiche, recherche d'un film par titre ou par acteur, une sélection de films avec vote, un événement dans "Мероприятия" (Événements). Une télécommande d'animateur dans la salle de cinéma : mode silencieux, « lever la main », donner la parole |
| **Candidatures pour l'équipe** | Un questionnaire pour les modérateurs et les administrateurs, examen avec des boutons, un salon vocal pour l'entretien |
| **Famille** | Pour GTA RP et les jeux similaires : candidatures à la famille, RH, une période d'essai, un parc de véhicules et des contrats : réunir une équipe avec un minuteur, parts des factures et de l'argent, une liste fantôme, un rapport hebdomadaire |
| **Protection** | Flood, répétitions, mentions de masse, liens de phishing, raids, nouveaux comptes |
| **Idées et tableau d'honneur** | Idées avec vote, meilleurs messages selon les réactions, un résumé hebdomadaire, rappels `/remind` |
| **Salons réservés aux photos** | Dans les salons de « captures d'écran », le bot supprime les messages sans images |
| **Compteur de membres** | Un salon vocal avec le nombre de membres |
| **Salons 18+** | Salons fermés pour les filles et les garçons de 18 ans et plus, accès d'après les données du questionnaire |
| **Transfert d'actualités** | Copie les publications d'un salon d'un autre serveur vers votre salon |
| **Pas de messages de fil** | Supprime dans tous les salons le message système « a commencé un fil » ; le fil lui-même reste |

Chaque fonctionnalité peut être désactivée. Une fonctionnalité désactivée n'est pas chargée et ne crée pas de salons.

---

## Prérequis

- Un ordinateur sous **Windows 10 ou 11** allumé presque en permanence : le bot fonctionne tant que l'ordinateur
  fonctionne. Vous pouvez ajouter d'autres ordinateurs ou un hébergeur, et le bot ne s'arrête alors jamais.
- Votre propre serveur Discord dont vous êtes le propriétaire ou un administrateur.
- 15 minutes. Python, FFmpeg et tout le reste sont installés par l'installateur.

Pas de Windows ? Le bot fonctionne aussi sur un serveur Linux ou dans Docker, voir [hébergement](#hébergement-et-linux).

---

## Installation

### Étape 1. Créer le bot dans Discord

1. Ouvrez [discord.com/developers/applications](https://discord.com/developers/applications) et connectez-vous.
2. Cliquez sur **New Application**, saisissez le nom du bot et cliquez sur **Create**.
3. Ouvrez la section **Bot** à gauche :
   - cliquez sur **Reset Token**, puis sur **Copy**. C'est la clé (jeton) du bot, vous en aurez besoin à l'étape 3.
     La clé donne un accès complet au bot : ne la montrez à personne ;
   - plus bas, dans le bloc **Privileged Gateway Intents**, activez **Server Members Intent** et
     **Message Content Intent**, puis cliquez sur **Save Changes**.
4. Facultatif : dans **General Information**, ajoutez un avatar et une description pour le bot.

### Étape 2. Télécharger et installer

1. En haut de cette page, cliquez sur **Code**, puis sur **Download ZIP**.
2. Décompressez l'archive : clic droit → **Extraire tout** ("Извлечь всё").
3. Dans le dossier décompressé, double-cliquez sur **`УСТАНОВИТЬ.bat`** (INSTALLER.bat).
   Si Windows affiche « Windows a protégé votre ordinateur » ("Система Windows защитила ваш компьютер"), cliquez sur
   **Informations complémentaires** ("Подробнее") → **Exécuter quand même** ("Выполнить в любом случае").
4. Patientez 5 à 10 minutes. L'installateur installe Python, FFmpeg, Deno et les bibliothèques du bot, puis copie le
   bot dans le dossier `C:\Users\<name>\DiscordBot`. À la fin, le **panneau de contrôle** s'ouvre et un raccourci
   apparaît sur le bureau.

> **Comment ouvrir le panneau plus tard.** Avec le raccourci du bureau ou le fichier **`Запуск.bat`** (Lancer.bat). Il
> se trouve dans le dossier du bot (`C:\Users\<name>\DiscordBot`) et dans le dossier téléchargé. Le `Запуск.bat`
> téléchargé trouve tout seul le bot installé.

### Étape 3. Connecter le bot

Le panneau s'ouvre sur la section **Подключение** (Connexion).

1. Collez la clé du bot obtenue à l'étape 1 et cliquez sur **Проверить** (Vérifier). Le panneau affiche le nom du bot
   et indique si les autorisations nécessaires sont activées.
2. Cliquez sur **Пригласить** (Inviter), choisissez votre serveur et confirmez. Le bot a besoin des droits
   d'administrateur pour créer des salons et des rôles.
3. Cliquez de nouveau sur **Проверить** (Vérifier) et choisissez le serveur dans la liste.
4. En bas de la fenêtre, cliquez sur **Сохранить** (Enregistrer) (ou Ctrl+S).

### Étape 4. Configurer pour votre serveur

Parcourez les sections à gauche. Chacune est décrite en détail plus bas, dans [Panneau de contrôle](#panneau-de-contrôle).

- **Основное** (Général) - le nom du bot, le nom du serveur, le fuseau horaire.
- **Функции** (Fonctionnalités) - ce qu'il faut activer et comment le configurer.
- **Игры и отделы** (Jeux et départements) - les jeux du questionnaire et leurs catégories.
- **Роли** (Rôles), **Каналы** (Salons) - les noms. Si le serveur a déjà un rôle ou un salon portant ce nom, le bot
  utilise celui qui existe.
- **Правила** (Règlement) - le texte du règlement du serveur.
- **Оформление** (Apparence) - l'arrière-plan et les couleurs de la carte du nouveau membre, avec aperçu.

Les modifications ne sont retenues qu'après **Сохранить** (Enregistrer). Jusque-là, vous pouvez les annuler avec le
bouton **Отменить** (Annuler) en bas de la fenêtre.

### Étape 5. Construire le serveur

1. Ouvrez **Обслуживание** (Maintenance) → **Что создаст бот** (Ce que le bot va créer) → **Проверить** (Vérifier). Une
   liste des rôles et des salons manquants apparaît. Rien n'est modifié.
2. Cliquez sur **Построить сервер** (Construire le serveur). Le bot crée ce qui manque et place les panneaux avec des
   boutons. Il ne supprime rien et ne touche pas aux salons existants.
3. Dans Discord, ouvrez **Paramètres du serveur → Rôles** et faites glisser le rôle du bot le plus haut possible, sous
   le rôle du propriétaire. Le bot ne peut attribuer que des rôles situés sous le sien.
4. Cliquez encore une fois sur **Построить сервер** (Construire le serveur) : le bot range les rôles dans l'ordre.

### Étape 6. Démarrer le bot

Ouvrez **Обзор** (Vue d'ensemble) et cliquez sur **Запустить** (Démarrer). Au bout de quelques secondes, l'état sous
le nom du bot passe à "Работает на этом ПК" (Fonctionne sur ce PC). Ensuite, le bot démarre tout seul avec Windows.

Vérifiez le résultat : rejoignez le serveur avec un second compte et remplissez le questionnaire comme un nouveau.

---

## Panneau de contrôle

Le panneau s'ouvre avec le raccourci du bureau ou le fichier `Запуск.bat`. Les sections sont à gauche, et sous le nom
du bot figure son état actuel.
Le thème suit Windows (clair ou sombre) ; on peut le changer dans la section "О программе" (À propos).

<p align="center">
  <img src="docs/manager_features.fr.png" width="88%" alt="La section Fonctionnalités">
</p>

### Обзор (Vue d'ensemble)

L'écran principal : si le bot fonctionne et où, depuis combien de temps sans interruption, la version du code, quand la
base de données a été sauvegardée pour la dernière fois. Boutons **Запустить** (Démarrer), **Перезапустить**
(Redémarrer) et **Остановить** (Arrêter).

Tant que le bot n'est pas entièrement configuré, une liste "Первые шаги" (Premiers pas) s'affiche ici, avec un accès
direct à la bonne section. S'il y a plusieurs ordinateurs, vous voyez lesquels sont en ligne et leur charge.

### Подключение (Connexion)

- La clé du bot : vérification de la clé, une indication s'il manque des autorisations.
- Choix du serveur et invitation du bot.

La clé n'est stockée que sur cet ordinateur (le fichier `.env`).

### Основное (Général)

- Le nom du bot : affiché dans le panneau, les raccourcis et les installateurs.
- Le nom du serveur : utilisé dans les messages d'accueil, le règlement et sur les images.
- Le pseudo du bot sur le serveur.
- Le fuseau horaire et son libellé, par exemple "20:30 (МСК)" (heure de Moscou).

### Функции (Fonctionnalités)

Chaque fonctionnalité du bot est un bloc distinct avec un interrupteur. Déployez le bloc pour régler les détails :

- **Niveaux** - combien de messages sont nécessaires par niveau ;
- **Anniversaires** - à quelle heure envoyer les félicitations ;
- **Candidatures pour l'équipe** - au bout de combien de jours on peut postuler de nouveau ;
- **Protection** - seuils de flood, mises en sourdine, protection contre les raids ;
- **Musique** - la clé VKontakte pour les listes de lecture ;
- **Transfert d'actualités** - la liste des salons sources.

### Игры и отделы (Jeux et départements)

La liste des jeux du questionnaire : l'émoji du bouton, le nom, le rôle, les rôles supplémentaires du département. Pour
chaque jeu, le bot crée une catégorie avec des salons et un rôle d'administrateur de département. Si un jeu a déjà sa
propre catégorie, saisissez son ID : le bot ne la reconstruit pas, il ajoute seulement les droits de l'administrateur
de département.

### Роли (Rôles)

- Noms des rôles d'administration et de membre, rôles de genre.
- Rôles selon les messages, succès avec conditions.
- Rôles nommés avec leurs titulaires.
- Suggestions « à qui l'attribuer » pour le panneau d'administration.
- Rôles d'autres bots qui doivent rester sous tous les autres.

### Каналы (Salons)

Noms de toutes les catégories et de tous les salons, regroupés par fonctionnalité. Pour les salons importants, vous
pouvez saisir un ID : le salon peut alors être renommé dans Discord et le bot le retrouvera quand même.

### Правила (Règlement)

Le texte du règlement : une introduction, des sections avec des points, des sanctions, une signature. Variables :

| Variable | Ce qui est inséré |
|---|---|
| `{server}` | le nom du serveur |
| `{games}` | la liste des jeux |
| `{welcome}` | un lien vers le salon du questionnaire |
| `{girls}`, `{boys}` | les salons 18+ |

Le bouton **Опубликовать в Discord** (Publier dans Discord) republie le règlement dans le salon du règlement.

### Оформление (Apparence)

L'arrière-plan, les couleurs et les légendes de la carte du nouveau membre avec aperçu en direct. Les mêmes couleurs
sont utilisées dans les cartes de film.

### Компьютеры (Ordinateurs)

Le mode multi-ordinateurs et l'hébergement. Plus de détails dans la [section dédiée](#plusieurs-ordinateurs-et-hébergement).

### Обслуживание (Maintenance)

- Vérification et construction du serveur, publication du règlement.
- Mises à jour : la version du code, diffusion vers les autres ordinateurs, vérification.
- Sauvegardes de la base de données.
- Démarrage automatique avec Windows, un raccourci sur le bureau, accès rapide aux fichiers.

### Журнал (Journal)

Journaux du bot, du répartiteur et du panneau lui-même. Recherche, un filtre "Только ошибки" (Erreurs uniquement),
mise à jour en temps réel.

### Après l'enregistrement

Le bot applique les nouveaux paramètres après un redémarrage. Après **Сохранить** (Enregistrer), le panneau propose
**Перезапустить сейчас** (Redémarrer maintenant). S'il y a plusieurs ordinateurs, les paramètres sont aussitôt
envoyés aussi aux autres.

---

## Ce que le bot crée sur le serveur

Les noms peuvent être modifiés dans la section **Каналы** (Salons). Si un salon portant ce nom existe déjà, le bot
l'utilise. Les noms des salons sont en russe ; le tableau donne les traductions.

| Catégorie | Salons |
|---|---|
| **Information** | règlement, départ (le questionnaire), nouveaux, actualités |
| **Discussion** | discussion générale, mèmes ; salons 18+, si activés |
| **Activité** | calendrier, niveaux, succès, idées, meilleurs |
| **Vocal** | gestion des salons, "Создать канал" (Créer un salon), compteur de membres |
| **Jeu** (une par jeu) | actualités, discussion, captures d'écran, "Создать канал" (Créer un salon) |
| **Cinéma** | affiche, sélection, salle de cinéma |
| **Candidatures pour l'équipe** | postuler, candidatures, attente de l'entretien |
| **Famille** | si activée |
| **Admin** | panneau d'administration, mini-panneau, panneau des modérateurs, discussions, journaux, notes, paramètres du cinéma |

Rôles : membre, nouveau sans questionnaire, administrateur en chef, modérateur en chef, administration, modérateur,
rôles de genre, rôles de jeu et administrateurs de département, niveaux, succès, anniversaire du jour, cinéphile.

Autorisations :

- un nouveau sans questionnaire ne voit que le règlement, le salon du questionnaire et les messages d'accueil ;
- la catégorie d'un jeu n'est visible que par ceux qui ont choisi ce jeu ;
- un administrateur de département ne modère que son propre département ;
- la zone d'administration n'est visible que par l'administration et le modérateur en chef ; les modérateurs voient
  leur propre panneau des modérateurs et la discussion des modérateurs.

---

## Plusieurs ordinateurs et hébergement

Le bot peut être installé sur plusieurs ordinateurs (les vôtres, ceux de vos amis - jusqu'à cinq et plus) et sur un
hébergeur. À tout instant, exactement **une copie** fonctionne :

- si l'ordinateur sur lequel tourne le bot s'éteint, au bout d'une minute environ le bot continue sur un autre ;
- **l'ordinateur le moins chargé** (activé par défaut) : chaque ordinateur signale sa charge. Si quelqu'un se met à
  jouer sur l'ordinateur qui héberge le bot et qu'il est fortement chargé alors qu'un autre est nettement plus libre,
  le bot s'y déplace. Le déplacement a lieu au plus une fois toutes les 10 minutes et jamais pendant la musique ;
- sans ce mode, le bot fonctionne strictement par **numéro d'ordre** : le n° 1 prend toujours le bot, le n° 2 le
  remplace ;
- le mode **"Только по кнопке"** (Uniquement par bouton) : un tel ordinateur ne prend jamais le bot de lui-même. Le
  bot ne s'y déplace que si vous cliquez sur **Забрать бота сюда** (Prendre le bot ici) ;
- la base de données (niveaux, anniversaires, films), les paramètres et les mises à jour se déplacent avec le bot.

Tout cela passe par le salon de service privé `bot-sync` de votre serveur, sans services tiers.

<p align="center">
  <img src="docs/manager_computers.fr.png" width="88%" alt="La section Ordinateurs">
</p>

**Comment l'activer**

1. La section **Компьютеры** (Ordinateurs) → **Включить синхронизацию** (Activer la synchronisation), puis acceptez de
   redémarrer le bot.
2. Dans le bloc "Установщик для другого компьютера" (Installateur pour un autre ordinateur), saisissez le nom, le
   type, le numéro d'ordre et le mode, puis cliquez sur **Собрать на рабочий стол** (Créer sur le bureau).
3. Remettez l'archive en main propre à cet ordinateur (clé USB, message privé) : elle contient la clé du bot.
4. Là-bas, décompressez l'archive et lancez `УСТАНОВИТЬ.bat`. Rien d'autre n'est nécessaire.

**Vous pouvez gérer depuis n'importe quel ordinateur.** La section "Компьютеры" (Ordinateurs) affiche tous les
ordinateurs : où le bot fonctionne, lesquels sont en réserve, lesquels sont hors ligne et quelle est la charge de
chacun. Les boutons agissent là où se trouve le bot :

| Bouton | Ce qu'il fait |
|---|---|
| Перезапустить бота (Redémarrer le bot) | redémarre le bot là où il fonctionne actuellement |
| Забрать бота на этот компьютер (Prendre le bot sur cet ordinateur) | déplace le bot ici et l'y épingle : l'ordre et la charge ne s'appliquent plus |
| Вернуть по приоритету (Rendre selon la priorité) | retire l'épinglage |
| Опубликовать обновление (Publier la mise à jour ; section "Обслуживание" (Maintenance)) | envoie le code et les paramètres à tous les ordinateurs |

Dans Discord, la commande `/status` affiche la même chose.

### Hébergement et Linux

Le bot fonctionne aussi sans Windows : sur un VPS, dans Docker ou sur un hébergeur avec un panneau pour bots.
L'hébergeur peut être l'un des ordinateurs de la file (par exemple un n° 1 toujours allumé) ou le seul endroit où
tourne le bot.

Dans la section **Компьютеры** (Ordinateurs), choisissez le type "Хостинг или сервер" (Hébergeur ou serveur) et
créez l'archive. À l'intérieur se trouve `ПРОЧТИ-ХОСТИНГ.txt` (LISEZ-MOI-HEBERGEMENT.txt) :

| Option | Comment lancer |
|---|---|
| **VPS** (Ubuntu, Debian) | décompressez et exécutez `bash install/install.sh` : le script installe tout et active le démarrage automatique (le service `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Hébergeur avec panneau** (Pterodactyl et similaires) | envoyez les fichiers, le fichier de démarrage est `supervisor.py`, les dépendances sont dans `requirements.txt` |

Si la synchronisation n'est pas activée, le bot ne fonctionnera que sur l'hébergeur. Sur votre propre ordinateur, il
faut alors l'arrêter, sinon deux bots démarreront.

C'est aussi possible sans l'archive : copiez `.env.example` vers `.env` et saisissez la clé du bot et l'ID du serveur.
Le nom et le numéro d'ordre se définissent avec les variables d'environnement `HOST_NAME` et `HOST_PRIORITY`.

---

## Commandes du bot

La plupart des fonctionnalités passent par des boutons dans les salons : le questionnaire, le panneau
d'administration, les salons, le cinéma.

| Pour tout le monde | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | musique |
| `/picks` (`mine: True` pour les vôtres) | collections de morceaux : la commune et la vôtre |
| `/contracts-report` | contrats de la famille pour une semaine : factures, argent, trésorerie |
| `/cinema-remote` | télécommande de la salle de cinéma (le mode silencieux et la prise de parole sont réservés aux animateurs) |
| `/room ...` | votre propre salon vocal : nom, limite, verrouillage, invitation, expulsion |
| `/rank` `/top` `/achievements` | niveau, classement, succès |
| `/birthday set` `/birthday list` `/birthday privacy` | anniversaires |
| `/remind` | un rappel : `30м`, `2ч`, `1д` ou `18:30` (minutes, heures, jours) |

| Pour l'administration | |
|---|---|
| `/setup` | construire ou terminer la construction du serveur (comme dans le panneau) |
| `/setup-check` | montrer ce que `/setup` va créer, sans rien modifier |
| `/rules` | republier le règlement |
| `/panels` | republier le panneau du questionnaire |
| `/dept-admin add` / `remove` | nommer ou retirer un administrateur de département |
| `/birthday add` / `remove` | un anniversaire pour un membre |
| `/digest` | le résumé de la semaine tout de suite |
| `/status` | où le bot fonctionne, tous les ordinateurs |
| `/welcome-test` | la carte d'accueil sur vous-même |

---

## Mise à jour

Téléchargez le nouveau ZIP depuis cette page et copiez les fichiers dans le dossier du bot en remplaçant les
existants. **Ne remplacez pas** :

- `.env`, `settings.json`, `rules.json`, `host.json` ;
- `bot.db` ;
- le dossier `runtime`.

Ensuite, dans le panneau : **Обзор → Перезапустить** (Vue d'ensemble → Redémarrer).

S'il y a plusieurs ordinateurs, mettez-en un à jour et cliquez sur **Обслуживание → Опубликовать обновление**
(Maintenance → Publier la mise à jour) : les autres se mettent à jour d'eux-mêmes en une minute.

---

## Dépannage

| Problème | Que faire |
|---|---|
| Le bot est hors ligne | **Обзор → Запустить** (Vue d'ensemble → Démarrer). Les détails sont dans la section **Журнал** (Journal) |
| "Ключ не подходит" (La clé ne convient pas) | Sur le portail : Bot → **Reset Token**, collez la nouvelle clé dans **Подключение** (Connexion) |
| Le bot ne voit pas les membres ni le texte des messages | Server Members Intent et Message Content Intent ne sont pas activés (étape 1). **Подключение** (Connexion) indique lequel est désactivé |
| Le bot n'attribue pas de rôles | Le rôle du bot doit être au-dessus des rôles qu'il attribue : Paramètres du serveur → Rôles |
| Pas de commandes slash | Attendez une minute après le premier démarrage et redémarrez Discord (Ctrl+R) |
| YouTube : "Sign in to confirm you're not a bot" | YouTube bloque le serveur du bot (le plus souvent chez un hébergeur). Le bot cherche alors le morceau tout seul sur VK et SoundCloud. Pour retrouver YouTube : connectez-vous à YouTube dans un navigateur, exportez les cookies vers `cookies.txt` avec une extension comme "Get cookies.txt LOCALLY", placez le fichier à côté du bot et indiquez son chemin dans **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` dans `.env`) |
| La musique VK ne se lit pas | Il faut une clé VKontakte (**Функции → Музыка**). "Token is invalid" signifie qu'il faut une nouvelle clé |
| Un membre est revenu et le questionnaire indique « déjà rempli » | Le bot mémorise désormais les rôles des membres qui partent et les rend au retour. Il ne rend pas les rôles d'administrateur ou de modérateur : c'est l'administration qui les attribue |
| La musique ne se lit pas | L'installateur installe FFmpeg lui-même. En cas d'échec : `winget install Gyan.FFmpeg` puis redémarrez. Le chemin de FFmpeg peut être défini dans **Функции → Музыка** (Fonctionnalités → Musique) |
| Les images ne sont pas dessinées après une activation sans internet | Windows (Smart App Control) bloque parfois la bibliothèque d'images sans réseau. Redémarrez le bot quand internet est revenu |
| Erreurs du bot | Le bot les écrit dans le salon des journaux de la zone d'administration et dans le **Журнал** (Journal) |

---

## Fichiers et configuration manuelle

Tout ce qui suit se modifie dans le panneau. Les fichiers sont utiles pour une sauvegarde ou pour un transfert vers un
autre ordinateur.

| Fichier | Ce qu'il contient |
|---|---|
| `Запуск.bat` | ouvre le panneau de contrôle |
| `УСТАНОВИТЬ.bat` | installation ou réinstallation sur cet ordinateur |
| `settings.json` | vos paramètres : uniquement ce qui diffère de `settings.example.json` |
| `settings.example.json` | tous les paramètres avec leurs valeurs par défaut, ne le modifiez pas |
| `rules.json` | le règlement du serveur si vous l'avez modifié (sinon `rules.example.json` est utilisé) |
| `.env` | la clé du bot, l'ID du serveur et les données du service de synchronisation - **ne le montrez à personne** |
| `host.json` | le nom, le numéro d'ordre et le mode de cet ordinateur |
| `assets/welcome_bg.png` | votre arrière-plan de la carte du nouveau membre |
| `bot.db` | la base de données : niveaux, anniversaires, films ; des copies se trouvent dans `runtime/backups` |

---

## Sécurité

- La clé du bot (`.env`) et la base de données (`bot.db`) ne sont stockées que sur vos ordinateurs et ne vont jamais
  dans git (voir `.gitignore`).
- Si la clé a pu fuiter, cliquez sur **Reset Token** sur le portail et collez la nouvelle clé dans le panneau.
- Le bot ne supprime rien sur le serveur :
  - dans les salons existants, il **ajoute** seulement les autorisations de ses propres rôles (nouveau sans
    questionnaire, administrateur de département) et ne touche pas aux autres autorisations ;
  - il ne configure entièrement que ses propres catégories de service : la zone d'administration et les catégories de
    jeux qu'il a créées.

---

## Pour les développeurs

- Le bot est en Python avec discord.py. Le point d'entrée est `bot.py`, les fonctionnalités sont dans `cogs/`.
- Le répartiteur multi-ordinateurs, ce sont `supervisor.py` et `sync.py`.
- Le panneau de contrôle est le paquet `manager/` (Tkinter et le thème sv-ttk). La structure du panneau et ses règles
  de conception sont décrites dans [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Vérifier une section du panneau sans lancer de vrai bot :
  `python -m manager.devtools check <section>`.
- Vérifier que chaque paramètre est modifiable dans le panneau : `python -m manager.coverage`.
- Tests : `python -m pytest tests` (contrats, lecteur, salons, télécommande du cinéma ; Discord n'est pas nécessaire).
- Icônes du lecteur : `python tools/make_icons.py` dessine `assets/icons/*.png` ; le bot les envoie comme émojis
  d'application.

## Licence

Le code est sous licence [MIT](LICENSE). La police Inter est sous [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Les icônes sont des Segoe Fluent Icons de Windows.
