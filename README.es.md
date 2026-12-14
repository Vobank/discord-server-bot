# Bot para un servidor de Discord de juegos

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [**Español**](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Un bot en ruso que construye el servidor por sí solo y mantiene el orden: cuestionario para los recién llegados,
departamentos de juegos con sus propios administradores, música, salas de voz personales, niveles y logros,
cumpleaños, un cine, solicitudes para el staff, protección contra spam y mucho más.

Todo se configura en el **panel de control**, un programa normal de Windows, sin editar archivos y sin programar. El
bot puede funcionar en varios equipos y en un hosting: si uno se apaga, el bot sigue en otro por sí mismo.

Nota: la interfaz del propio bot (nombres de canales y roles, botones, mensajes) está en ruso. Los nombres en ruso que
ves o escribes se mantienen tal cual aparecen más abajo, con una glosa en español entre paréntesis.

<p align="center">
  <img src="docs/manager_overview.es.png" width="88%" alt="Panel de control: resumen">
</p>
<p align="center"><sub>En estas capturas el texto del panel está traducido; el panel en sí está en ruso.</sub></p>

<p align="center">
  <img src="docs/welcome.es.png" width="44%" alt="Tarjeta del nuevo miembro">
  <img src="docs/film.es.png" width="44%" alt="Tarjeta de película en el cine">
</p>

## Contenido

1. [Funciones](#funciones)
2. [Qué necesitas](#qué-necesitas)
3. [Instalación](#instalación)
4. [Panel de control](#panel-de-control)
5. [Qué crea el bot en el servidor](#qué-crea-el-bot-en-el-servidor)
6. [Varios equipos y alojamiento](#varios-equipos-y-alojamiento)
7. [Comandos del bot](#comandos-del-bot)
8. [Actualización](#actualización)
9. [Solución de problemas](#solución-de-problemas)
10. [Archivos y configuración manual](#archivos-y-configuración-manual)
11. [Seguridad](#seguridad)
12. [Para desarrolladores](#para-desarrolladores)

---

## Funciones

| Función | Qué hace |
|---|---|
| **Cuestionario para recién llegados** | Un recién llegado solo ve las reglas y el canal del cuestionario. Elige género, fecha de nacimiento y juegos, y entonces se abre el servidor. El cuestionario no se puede saltar: los roles que dan otros bots esperan hasta que se complete |
| **Departamentos de juegos** | Cada juego tiene su propio rol, una categoría de canales (noticias, chat, capturas, "Создать канал" (Crear canal)) y su propio administrador de departamento. Solo modera su departamento |
| **Panel de administración en Discord** | Dar y quitar roles, advertencias, timeouts, expulsar y banear con un motivo elegido de las reglas, anuncios, cumpleaños de los miembros, sugerencias de "quién debe recibir qué rol" |
| **Panel de moderadores** | Un panel aparte para moderadores: solo sanciones, sin botones peligrosos |
| **Tarjeta de nuevo miembro** | Una imagen de bienvenida con el avatar y el número de miembro. Con tu propio fondo y colores |
| **Música** | `/play` por nombre o enlace (YouTube, VKontakte, SoundCloud), listas de reproducción, géneros, radio. El reproductor es una sola tarjeta: carátula, título, volumen, avance, repetición. Colecciones: una común (todo lo que se ha reproducido) y una personal para cada miembro |
| **Salas de voz personales** | Un miembro entra en "Создать канал" (Crear canal) y obtiene su propia sala: puede bloquearla (aparece 🔒 en el nombre), renombrarla, fijar un límite, invitar o expulsar a alguien. Una sala vacía se elimina automáticamente |
| **Niveles y logros** | Niveles por mensajes, roles por actividad, logros como "Полуночник" (Noctámbulo) y "Меломан" (Melómano), clasificaciones |
| **Cumpleaños** | Felicitaciones en el calendario, un rol de cumpleañero para ese día, festivos |
| **Cine** | Proyecciones con anuncio y recordatorios, una tarjeta de película con carátula, búsqueda de películas por título o por actor, una selección de películas con votación, un evento en "Мероприятия" (Eventos). Un mando del anfitrión en la sala de cine: modo silencio, "levantar la mano", dar la palabra |
| **Solicitudes para el staff** | Un cuestionario para moderadores y administradores, revisión con botones, un canal de voz para la entrevista |
| **Familia** | Para GTA RP y juegos similares: solicitudes a la familia, RR. HH., periodo de prueba, un parque de vehículos y contratos: reunir un equipo con temporizador, partes de facturas y dinero, una lista en la sombra, un informe semanal |
| **Protección** | Flood, repeticiones, menciones masivas, enlaces de phishing, raids, cuentas nuevas |
| **Ideas y salón de la fama** | Ideas con votación, mejores mensajes por reacciones, un resumen semanal, recordatorios con `/remind` |
| **Canales solo de fotos** | En los canales de "capturas" el bot borra los mensajes sin imágenes |
| **Contador de miembros** | Un canal de voz con el número de miembros |
| **Canales +18** | Canales cerrados para chicas y chicos mayores de 18 años, con acceso según los datos del cuestionario |
| **Reenvío de noticias** | Copia las publicaciones de un canal de otro servidor a tu canal |
| **Sin mensajes de hilo** | Elimina el mensaje del sistema "inició un hilo" en todos los canales; el hilo en sí se conserva |

Cualquier función se puede desactivar. Una función desactivada no se carga y no crea canales.

---

## Qué necesitas

- Un ordenador con **Windows 10 u 11** que esté encendido casi todo el tiempo: el bot funciona mientras funciona el
  ordenador. Puedes añadir más equipos o un hosting, y entonces el bot nunca se apaga.
- Tu propio servidor de Discord donde seas propietario o administrador.
- 15 minutos. Python, FFmpeg y todo lo demás lo instala el instalador.

¿No tienes Windows? El bot también funciona en un servidor Linux o en Docker, consulta [alojamiento](#alojamiento-y-linux).

---

## Instalación

### Paso 1. Crea el bot en Discord

1. Abre [discord.com/developers/applications](https://discord.com/developers/applications) e inicia sesión.
2. Haz clic en **New Application**, escribe el nombre del bot y haz clic en **Create**.
3. Abre la sección **Bot** a la izquierda:
   - haz clic en **Reset Token** y luego en **Copy**. Esta es la clave (token) del bot, la necesitarás en el paso 3.
     La clave da acceso total al bot: no se la enseñes a nadie;
   - más abajo, en el bloque **Privileged Gateway Intents**, activa **Server Members Intent** y
     **Message Content Intent**, y luego haz clic en **Save Changes**.
4. Opcional: en **General Information** sube un avatar y una descripción para el bot.

### Paso 2. Descarga e instala

1. En la parte superior de esta página haz clic en **Code** y luego en **Download ZIP**.
2. Descomprime el archivo: clic derecho → **Extract All** ("Извлечь всё").
3. En la carpeta descomprimida haz doble clic en **`УСТАНОВИТЬ.bat`** (INSTALL.bat).
   Si Windows muestra "Windows protected your PC" ("Система Windows защитила ваш компьютер"), haz clic en **More info**
   ("Подробнее") → **Run anyway** ("Выполнить в любом случае").
4. Espera de 5 a 10 minutos. El instalador instala Python, FFmpeg, Deno y las bibliotecas del bot, y copia el bot en la
   carpeta `C:\Users\<name>\DiscordBot`. Al final se abre el **panel de control** y aparece un acceso directo en el
   escritorio.

> **Cómo abrir el panel después.** El acceso directo del escritorio o el archivo **`Запуск.bat`** (Launch.bat). Está en
> la carpeta del bot (`C:\Users\<name>\DiscordBot`) y en la carpeta descargada. El `Запуск.bat` descargado encuentra
> por sí solo el bot instalado.

### Paso 3. Conecta el bot

El panel se abre en la sección **Подключение** (Conexión).

1. Pega la clave del bot del paso 1 y haz clic en **Проверить** (Comprobar). El panel muestra el nombre del bot y si
   están activados los permisos necesarios.
2. Haz clic en **Пригласить** (Invitar), elige tu servidor y confirma. El bot necesita derechos de administrador para
   crear canales y roles.
3. Haz clic otra vez en **Проверить** (Comprobar) y elige el servidor en la lista.
4. En la parte inferior de la ventana haz clic en **Сохранить** (Guardar) (o Ctrl+S).

### Paso 4. Configúralo para tu servidor

Recorre las secciones de la izquierda. Cada una se describe con detalle más abajo, en [Panel de control](#panel-de-control).

- **Основное** (General) - el nombre del bot, el nombre del servidor, la zona horaria.
- **Функции** (Funciones) - qué activar y cómo configurarlo.
- **Игры и отделы** (Juegos y departamentos) - los juegos para el cuestionario y sus categorías.
- **Роли** (Roles), **Каналы** (Canales) - nombres. Si el servidor ya tiene un rol o un canal con ese nombre, el bot
  usa el existente.
- **Правила** (Reglas) - el texto de las reglas del servidor.
- **Оформление** (Apariencia) - el fondo y los colores de la tarjeta del nuevo miembro, con vista previa.

Los cambios solo se recuerdan después de **Сохранить** (Guardar). Hasta entonces puedes deshacerlos con el botón
**Отменить** (Cancelar) en la parte inferior de la ventana.

### Paso 5. Construye el servidor

1. Abre **Обслуживание** (Mantenimiento) → **Что создаст бот** (Qué creará el bot) → **Проверить** (Comprobar). Aparece
   una lista de los roles y canales que faltan. No se cambia nada.
2. Haz clic en **Построить сервер** (Construir el servidor). El bot crea lo que falta y coloca los paneles con
   botones. No borra nada y no toca los canales existentes.
3. En Discord abre **Server Settings → Roles** y arrastra el rol del bot lo más arriba posible, debajo del rol del
   propietario. El bot solo puede dar roles que estén por debajo del suyo.
4. Haz clic una vez más en **Построить сервер** (Construir el servidor): el bot ordena los roles.

### Paso 6. Inicia el bot

Abre **Обзор** (Resumen) y haz clic en **Запустить** (Iniciar). Tras unos segundos, el estado bajo el nombre del bot
cambia a "Работает на этом ПК" (Funcionando en este PC). Después de eso, el bot se inicia por sí solo junto con Windows.

Comprueba el resultado: entra en el servidor con una segunda cuenta y pasa el cuestionario como recién llegado.

---

## Panel de control

El panel se abre con el acceso directo del escritorio o con el archivo `Запуск.bat`. Las secciones están a la
izquierda y, bajo el nombre del bot, aparece su estado actual.
El tema sigue a Windows (claro u oscuro); se puede cambiar en la sección "О программе" (Acerca de).

<p align="center">
  <img src="docs/manager_features.es.png" width="88%" alt="La sección Funciones">
</p>

### Обзор (Resumen)

La pantalla principal: si el bot está funcionando y dónde, cuánto tiempo lleva sin interrupciones, la versión del
código, cuándo se guardó la base de datos por última vez. Botones **Запустить** (Iniciar), **Перезапустить**
(Reiniciar) y **Остановить** (Detener).

Mientras el bot no esté totalmente configurado, aquí se muestra una lista "Первые шаги" (Primeros pasos) con un salto
a la sección correspondiente. Si hay varios equipos, puedes ver cuáles están en línea y cuánta carga tienen.

### Подключение (Conexión)

- La clave del bot: comprobación de la clave, una pista si faltan permisos.
- Elección del servidor e invitación del bot.

La clave se guarda solo en este equipo (el archivo `.env`).

### Основное (General)

- El nombre del bot: se muestra en el panel, los accesos directos y los instaladores.
- El nombre del servidor: se usa en saludos, reglas e imágenes.
- El apodo del bot en el servidor.
- La zona horaria y su etiqueta, por ejemplo "20:30 (МСК)" (hora de Moscú).

### Функции (Funciones)

Cada función del bot es un bloque aparte con un interruptor. Expande el bloque para configurar los detalles:

- **Niveles** - cuántos mensajes hacen falta por nivel;
- **Cumpleaños** - a qué hora enviar las felicitaciones;
- **Solicitudes para el staff** - después de cuántos días se puede volver a solicitar;
- **Protección** - umbrales de flood, timeouts, protección contra raids;
- **Música** - la clave de VKontakte para las listas de reproducción;
- **Reenvío de noticias** - la lista de canales de origen.

### Игры и отделы (Juegos y departamentos)

La lista de juegos para el cuestionario: el emoji del botón, el nombre, el rol, los roles adicionales del
departamento. Para cada juego el bot crea una categoría con canales y un rol de administrador de departamento. Si un
juego ya tiene su propia categoría, introduce su ID: el bot no la reconstruye, solo añade los derechos del
administrador del departamento.

### Роли (Roles)

- Nombres de los roles de administración y de miembro, roles de género.
- Roles por mensajes, logros con condiciones.
- Roles con nombre y sus titulares.
- Sugerencias de "a quién dárselo" para el panel de administración.
- Roles de otros bots que deben quedar por debajo de todos los demás.

### Каналы (Canales)

Nombres de todas las categorías y canales, agrupados por función. Para los canales importantes puedes introducir un
ID: así el canal se puede renombrar en Discord y el bot lo seguirá encontrando.

### Правила (Reglas)

El texto de las reglas: una introducción, secciones con puntos, sanciones, una firma. Marcadores:

| Marcador | Qué se inserta |
|---|---|
| `{server}` | el nombre del servidor |
| `{games}` | la lista de juegos |
| `{welcome}` | un enlace al canal del cuestionario |
| `{girls}`, `{boys}` | los canales +18 |

El botón **Опубликовать в Discord** (Publicar en Discord) vuelve a publicar las reglas en el canal de reglas.

### Оформление (Apariencia)

El fondo, los colores y los textos de la tarjeta del nuevo miembro con vista previa en vivo. Los mismos colores se
usan en las tarjetas de películas.

### Компьютеры (Equipos)

El modo de varios equipos y hosting. Más en la [sección aparte](#varios-equipos-y-alojamiento).

### Обслуживание (Mantenimiento)

- Comprobación y construcción del servidor, publicación de las reglas.
- Actualizaciones: la versión del código, distribución a otros equipos, comprobación.
- Copias de seguridad de la base de datos.
- Inicio automático con Windows, un acceso directo en el escritorio, acceso rápido a los archivos.

### Журнал (Registro)

Registros del bot, del despachador y del propio panel. Búsqueda, un filtro "Только ошибки" (Solo errores),
actualización en tiempo real.

### Después de guardar

El bot aplica la nueva configuración tras reiniciarse. Después de **Сохранить** (Guardar), el panel ofrece
**Перезапустить сейчас** (Reiniciar ahora). Si hay varios equipos, la configuración también se envía de inmediato a
los demás.

---

## Qué crea el bot en el servidor

Los nombres se pueden cambiar en la sección **Каналы** (Canales). Si ya existe un canal con ese nombre, el bot lo
usa. Los nombres de los canales están en ruso; la tabla da las traducciones.

| Categoría | Canales |
|---|---|
| **Información** | reglas, inicio (el cuestionario), recién llegados, noticias |
| **Chat** | chat general, memes; canales +18, si están activados |
| **Actividad** | calendario, niveles, logros, ideas, lo mejor |
| **Voz** | control de salas, "Создать канал" (Crear canal), contador de miembros |
| **Juego** (una por juego) | noticias, chat, capturas, "Создать канал" (Crear canal) |
| **Cine** | cartelera, selección, sala de cine |
| **Solicitudes para el staff** | solicitar, solicitudes, espera de la entrevista |
| **Familia** | si está activada |
| **Administración** | panel de administración, minipanel, panel de moderadores, chats, registros, valoraciones, ajustes del cine |

Roles: miembro, recién llegado sin cuestionario, administrador jefe, moderador jefe, administración, moderador,
roles de género, roles de juegos y administradores de departamento, niveles, logros, cumpleañero, cinéfilo.

Permisos:

- un recién llegado sin cuestionario solo ve las reglas, el canal del cuestionario y los saludos;
- la categoría de un juego solo la ven quienes eligieron ese juego;
- un administrador de departamento modera solo su propio departamento;
- la zona de administración solo la ven la administración y el moderador jefe; los moderadores ven su propio panel de
  moderadores y el chat de moderadores.

---

## Varios equipos y alojamiento

El bot se puede instalar en varios equipos (el tuyo, los de tus amigos: hasta cinco y más) y en un hosting.
**Una sola copia** funciona en cada momento:

- si el equipo donde funciona el bot se apaga, en aproximadamente un minuto el bot continúa en otro;
- **el equipo más libre** (activado por defecto): cada equipo informa de su carga. Si alguien se pone a jugar en el
  equipo donde está el bot y este está muy cargado mientras otro está claramente más libre, el bot se traslada allí. El
  traslado ocurre como máximo una vez cada 10 minutos y nunca durante la música;
- sin este modo el bot funciona estrictamente por **número de cola**: el n.º 1 siempre toma el bot, el n.º 2 lo
  suple;
- el modo **"Только по кнопке"** (Solo con el botón): un equipo así nunca toma el bot por sí mismo. El bot se traslada
  a él solo si haces clic en **Забрать бота сюда** (Traer el bot aquí);
- la base de datos (niveles, cumpleaños, películas), la configuración y las actualizaciones se mueven junto con el bot.

Todo esto pasa por el canal de servicio privado `bot-sync` de tu servidor, sin servicios de terceros.

<p align="center">
  <img src="docs/manager_computers.es.png" width="88%" alt="La sección Equipos">
</p>

**Cómo activarlo**

1. La sección **Компьютеры** (Equipos) → **Включить синхронизацию** (Activar la sincronización), y luego acepta
   reiniciar el bot.
2. En el bloque "Установщик для другого компьютера" (Instalador para otro equipo) introduce el nombre, el tipo, el
   número de cola y el modo, y haz clic en **Собрать на рабочий стол** (Generar en el escritorio).
3. Entrega el archivo a ese equipo en persona (un pendrive, un mensaje privado): contiene la clave del bot.
4. Allí, descomprime el archivo y ejecuta `УСТАНОВИТЬ.bat`. No hace falta nada más.

**Puedes gestionar desde cualquier equipo.** La sección "Компьютеры" (Equipos) muestra todos los equipos: dónde
funciona el bot, quién está en espera, quién está fuera de línea y cuánta carga tiene cada uno. Los botones funcionan
allí donde esté el bot:

| Botón | Qué hace |
|---|---|
| Перезапустить бота (Reiniciar el bot) | reinicia el bot donde esté funcionando ahora |
| Забрать бота на этот компьютер (Traer el bot a este equipo) | traslada el bot aquí y lo fija: la cola y la carga no se aplican |
| Вернуть по приоритету (Volver a la prioridad) | quita la fijación |
| Опубликовать обновление (Publicar la actualización; sección "Обслуживание" (Mantenimiento)) | envía el código y la configuración a todos los equipos |

En Discord, el comando `/status` muestra lo mismo.

### Alojamiento y Linux

El bot también funciona sin Windows: en un VPS, en Docker o en un hosting con panel para bots. El hosting puede ser uno
de los equipos de la cola (por ejemplo, un n.º 1 siempre encendido) o el único lugar donde funciona el bot.

En la sección **Компьютеры** (Equipos) elige el tipo "Хостинг или сервер" (Hosting o servidor) y genera el archivo.
Dentro hay un `ПРОЧТИ-ХОСТИНГ.txt` (READ-HOSTING.txt):

| Opción | Cómo ejecutarlo |
|---|---|
| **VPS** (Ubuntu, Debian) | descomprime y ejecuta `bash install/install.sh`: el script instala todo y activa el inicio automático (el servicio `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Hosting con panel** (Pterodactyl y similares) | sube los archivos, el archivo de inicio es `supervisor.py`, las dependencias están en `requirements.txt` |

Si la sincronización no está activada, el bot funcionará solo en el hosting. En tu propio ordenador hay que detenerlo
entonces; si no, se iniciarán dos bots.

También es posible sin el archivo: copia `.env.example` a `.env` e introduce la clave del bot y el ID del servidor. El
nombre y el número de cola se fijan con las variables de entorno `HOST_NAME` y `HOST_PRIORITY`.

---

## Comandos del bot

La mayoría de las funciones se manejan con botones en los canales: el cuestionario, el panel de administración, las
salas, el cine.

| Para todos | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | música |
| `/picks` (`mine: True` para las tuyas) | colecciones de canciones: la común y la tuya |
| `/contracts-report` | contratos de la familia de una semana: facturas, dinero, tesorería |
| `/cinema-remote` | mando de la sala de cine (el modo silencio y dar la palabra son para anfitriones) |
| `/room ...` | tu propia sala de voz: nombre, límite, bloqueo, invitar, expulsar |
| `/rank` `/top` `/achievements` | nivel, clasificación, logros |
| `/birthday set` `/birthday list` `/birthday privacy` | cumpleaños |
| `/remind` | un recordatorio: `30м`, `2ч`, `1д` o `18:30` (minutos, horas, días) |

| Para la administración | |
|---|---|
| `/setup` | construir o terminar de construir el servidor (igual que en el panel) |
| `/setup-check` | mostrar qué creará `/setup`, sin cambiar nada |
| `/rules` | volver a publicar las reglas |
| `/panels` | volver a publicar el panel del cuestionario |
| `/dept-admin add` / `remove` | nombrar o quitar a un administrador de departamento |
| `/birthday add` / `remove` | un cumpleaños para un miembro |
| `/digest` | el resumen de la semana ahora mismo |
| `/status` | dónde funciona el bot, todos los equipos |
| `/welcome-test` | la tarjeta de bienvenida contigo mismo |

---

## Actualización

Descarga el nuevo ZIP de esta página y copia los archivos en la carpeta del bot, reemplazando. **No reemplaces**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- la carpeta `runtime`.

Después, en el panel: **Обзор → Перезапустить** (Resumen → Reiniciar).

Si hay varios equipos, actualiza uno y haz clic en **Обслуживание → Опубликовать обновление** (Mantenimiento →
Publicar la actualización): los demás se actualizan solos en un minuto.

---

## Solución de problemas

| Problema | Qué hacer |
|---|---|
| El bot está fuera de línea | **Обзор → Запустить** (Resumen → Iniciar). Los detalles están en la sección **Журнал** (Registro) |
| "Ключ не подходит" (La clave no es válida) | En el portal: Bot → **Reset Token**, pega la nueva clave en **Подключение** (Conexión) |
| El bot no ve a los miembros ni el texto de los mensajes | Server Members Intent y Message Content Intent no están activados (paso 1). **Подключение** (Conexión) muestra cuál de ellos está desactivado |
| El bot no da roles | El rol del bot debe estar por encima de los roles que da: Server Settings → Roles |
| No hay comandos de barra | Espera un minuto tras el primer inicio y reinicia Discord (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube bloquea el servidor del bot (lo más habitual en un hosting). Entonces el bot busca la canción por sí solo en VK y SoundCloud. Para recuperar YouTube: inicia sesión en YouTube en un navegador, exporta las cookies a `cookies.txt` con una extensión como "Get cookies.txt LOCALLY", pon el archivo junto al bot e indica su ruta en **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` en `.env`) |
| La música de VK no se reproduce | Hace falta una clave de VKontakte (**Функции → Музыка**). "Token is invalid" significa que necesitas una clave nueva |
| Un miembro volvió a entrar y el cuestionario dice "ya rellenado" | Ahora el bot recuerda los roles de los miembros que se van y se los devuelve al volver. No devuelve roles de administrador ni de moderador: esos los da la administración |
| La música no se reproduce | El instalador instala FFmpeg por sí solo. Si falló: `winget install Gyan.FFmpeg` y reinicia. La ruta a FFmpeg se puede indicar en **Функции → Музыка** (Funciones → Música) |
| Las imágenes no se dibujan tras activar sin internet | Windows (Smart App Control) a veces bloquea la biblioteca de imágenes sin red. Reinicia el bot cuando vuelva internet |
| Errores del bot | El bot los escribe en el canal de registros de la zona de administración y en el **Журнал** (Registro) |

---

## Archivos y configuración manual

Todo lo que sigue se cambia en el panel. Los archivos son útiles para una copia de seguridad o para pasar a otro
equipo.

| Archivo | Qué contiene |
|---|---|
| `Запуск.bat` | abre el panel de control |
| `УСТАНОВИТЬ.bat` | instalación o reinstalación en este equipo |
| `settings.json` | tu configuración: solo lo que difiere de `settings.example.json` |
| `settings.example.json` | toda la configuración con valores por defecto, no lo cambies |
| `rules.json` | las reglas del servidor si las cambiaste (si no, se usa `rules.example.json`) |
| `.env` | la clave del bot, el ID del servidor y datos del servicio de sincronización - **no se lo enseñes a nadie** |
| `host.json` | el nombre, el número de cola y el modo de este equipo |
| `assets/welcome_bg.png` | tu fondo de la tarjeta del nuevo miembro |
| `bot.db` | la base de datos: niveles, cumpleaños, películas; las copias están en `runtime/backups` |

---

## Seguridad

- La clave del bot (`.env`) y la base de datos (`bot.db`) se guardan solo en tus equipos y nunca llegan a git
  (consulta `.gitignore`).
- Si la clave pudo haberse filtrado, haz clic en **Reset Token** en el portal y pega la nueva clave en el panel.
- El bot no borra nada en el servidor:
  - en los canales existentes solo **añade** los permisos de sus propios roles (recién llegado sin cuestionario,
    administrador de departamento) y no toca otros permisos;
  - solo configura por completo sus propias categorías de servicio: la zona de administración y las categorías de
    juegos que creó.

---

## Para desarrolladores

- El bot está hecho en Python y discord.py. El punto de entrada es `bot.py`, las funciones están en `cogs/`.
- El despachador de varios equipos es `supervisor.py` y `sync.py`.
- El panel de control es el paquete `manager/` (Tkinter y el tema sv-ttk). La estructura del panel y las reglas de
  diseño se describen en [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Comprobar una sección del panel sin iniciar un bot real:
  `python -m manager.devtools check <section>`.
- Comprobar que cada ajuste se puede editar en el panel: `python -m manager.coverage`.
- Tests: `python -m pytest tests` (contratos, reproductor, salas, mando del cine; no hace falta Discord).
- Iconos del reproductor: `python tools/make_icons.py` dibuja `assets/icons/*.png`; el bot los sube como emojis de
  aplicación.

## Licencia

El código es [MIT](LICENSE). La fuente Inter es [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Los iconos son Segoe Fluent Icons de Windows.
