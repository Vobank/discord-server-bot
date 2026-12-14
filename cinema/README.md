# Cinema Hall: movies right inside Discord

**English** | [Русский](README.ru.md)

Your own player inside a voice channel, like the built-in "Watch Together", but for any movie available by link.

- Everyone in the channel watches the same spot in the movie.
- Pause and seek by one viewer apply to everyone.
- Works on desktop and on mobile.

Movies are loaded by link:

- a direct link to an MP4 or WebM file;
- a public link to a file on **Yandex Disk** (it gives 5-10 GB for free).

The cinema hall runs for free on Cloudflare Workers: no bank card needed.

> Only show movies you have the rights to: your own recordings, public-domain films, and so on.

Note: the bot's own interface is in Russian. Russian names that you see or type are kept as they are below, with an
English gloss in parentheses.

## How to use

There are two ways:

- **Scheduled screening.** In Discord, open the cinema settings → "Добавить сеанс" (Add screening) and paste a link
  to a video file or Yandex Disk. When the screening starts, the bot posts to the poster channel with a
  **«Смотреть в кинозале»** (Watch in the cinema hall) button.
- **Right now.** Join a voice channel and type `/kinozal link`.

YouTube links still open in the built-in "Watch Together".

Inside the cinema hall, any viewer can paste a link to another movie with the «Сменить фильм» (Change movie) button.

## Setup (once, about 15 minutes)

### 1. Cloudflare account

Sign up at [dash.cloudflare.com/sign-up](https://dash.cloudflare.com/sign-up). It is free.

### 2. Deploy the cinema hall

You need Node.js (`winget install OpenJS.NodeJS.LTS`). In the `cinema` folder:

1. Install the dependencies:
   ```
   npm install
   ```
2. Log in to Cloudflare. A browser opens; click "Allow":
   ```
   npx wrangler login
   ```
3. In `wrangler.toml`, set `CLIENT_ID` to the bot's Application ID
   (Developer Portal → your application → General Information).
4. Set the secret. Make up a long password of Latin letters and digits:
   ```
   npx wrangler secret put KINOZAL_SECRET
   ```
5. Publish the cinema hall:
   ```
   npx wrangler deploy
   ```

At the end you get an address like `https://kinozal.<name>.workers.dev`. This is the cinema hall's address.

### 3. Enable the cinema hall in Discord

[Developer Portal](https://discord.com/developers/applications) → the bot's application:

1. **Activities → Settings**: turn on **Enable Activities**.
2. **Activities → URL Mappings**: in the **Root Mapping** row (prefix `/`), enter the cinema hall's address without
   `https://`, for example `kinozal.name.workers.dev`. Click **Save**.

### 4. Connect it to the bot

Control panel → **Функции → Кинотеатр** (Features → Cinema):

1. Fill in **Адрес кинозала** (Cinema hall address) and **Ключ кинозала** (Cinema hall key; the same secret as in
   step 2).
2. Click **Сохранить** (Save), then **Перезапустить сейчас** (Restart now).

## AI (optional)

The bot's AI runs through the same server: it guesses a song from a description or a line of lyrics, fills in a
movie's year, country and description, looks up a poster on Wikipedia, and draws a cover if there is no poster.

- **Covers** are drawn by Cloudflare's free Workers AI. Nothing to configure.
- **Text** is written by Google's Gemini. You need a free key:
  1. Open [aistudio.google.com/apikey](https://aistudio.google.com/apikey) and click **Create API key**.
  2. In the `cinema` folder, run this and paste the key:
     ```
     npx wrangler secret put GEMINI_API_KEY
     ```

Google does not allow access to Gemini from Russia, so the server calls it from Western Europe. This does not affect
a bot running on a computer in Russia. The key is stored only on the Cloudflare server, not on the computers running
the bot.

## Troubleshooting

| Problem | What to do |
|---|---|
| The «Смотреть в кинозале» (Watch in the cinema hall) button does not appear | Check the address and key in the panel. The screening's link must not be a YouTube link |
| The cinema hall opens but there is no video | You need MP4 (H.264) or WebM. A Yandex Disk link must be public and point to a file, not a folder |
| «Не удалось открыть кинозал» (Could not open the cinema hall) | Activities are not enabled in the Developer Portal, or Root Mapping is not set |
| No sound | Click the video: browsers only enable sound after a click |

## How it works

- `public/` is the player page (`app.js`). `sdk.js` is the Discord Embedded App SDK 2.5.0 bundled into a single file (MIT).
- `src/worker.js` is the Cloudflare server:
  - viewer synchronization (Durable Objects, WebSocket);
  - the movie for a voice channel, which the bot supplies;
  - video streaming with seek support.
