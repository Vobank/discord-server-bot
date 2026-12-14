# Bot para um servidor de Discord de jogos

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [Türkçe](README.tr.md) | [Русский](README.ru.md) | [**Português (Brasil)**](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Um bot em russo que monta o servidor sozinho e mantém a ordem: questionário para os recém-chegados, departamentos de
jogos com seus próprios administradores, música, salas de voz pessoais, níveis e conquistas, aniversários, um cinema,
candidaturas para a equipe, proteção contra spam e muito mais.

Tudo é configurado no **painel de controle**, um programa comum do Windows, sem editar arquivos e sem programar. O bot
pode rodar em vários computadores e em uma hospedagem: se um deles desligar, o bot continua em outro por conta própria.

Observação: a interface do próprio bot (nomes de canais e cargos, botões, mensagens) está em russo. Os nomes em russo
que você vê ou digita são mantidos como estão abaixo, com uma explicação em português entre parênteses.

<p align="center">
  <img src="docs/manager_overview.pt-BR.png" width="88%" alt="Painel de controle: visão geral">
</p>
<p align="center"><sub>Nestas capturas o texto do painel está traduzido; o painel em si é em russo.</sub></p>

<p align="center">
  <img src="docs/welcome.pt-BR.png" width="44%" alt="Cartão do novo membro">
  <img src="docs/film.pt-BR.png" width="44%" alt="Cartão de filme no cinema">
</p>

## Sumário

1. [Recursos](#recursos)
2. [O que você precisa](#o-que-você-precisa)
3. [Instalação](#instalação)
4. [Painel de controle](#painel-de-controle)
5. [O que o bot cria no servidor](#o-que-o-bot-cria-no-servidor)
6. [Vários computadores e hospedagem](#vários-computadores-e-hospedagem)
7. [Comandos do bot](#comandos-do-bot)
8. [Atualização](#atualização)
9. [Solução de problemas](#solução-de-problemas)
10. [Arquivos e configuração manual](#arquivos-e-configuração-manual)
11. [Segurança](#segurança)
12. [Para desenvolvedores](#para-desenvolvedores)

---

## Recursos

| Recurso | O que faz |
|---|---|
| **Questionário para recém-chegados** | O recém-chegado vê apenas as regras e o canal do questionário. Ele escolhe gênero, data de nascimento e jogos, e só então o servidor se abre. O questionário não pode ser contornado: cargos dados por outros bots ficam esperando até que ele seja concluído |
| **Departamentos de jogos** | Cada jogo tem seu próprio cargo, uma categoria de canais (notícias, bate-papo, capturas de tela, "Создать канал" (Criar canal)) e seu próprio administrador de departamento. Ele modera apenas o seu departamento |
| **Painel de administração no Discord** | Dar e remover cargos, avisos, timeouts, expulsar e banir com um motivo escolhido nas regras, anúncios, aniversários dos membros, dicas de "quem deve receber qual cargo" |
| **Painel de moderadores** | Um painel separado para moderadores: só punições, sem botões perigosos |
| **Cartão de novo membro** | Uma imagem de boas-vindas com o avatar e o número do membro. Com seu próprio fundo e suas cores |
| **Música** | `/play` por nome ou link (YouTube, VKontakte, SoundCloud), playlists, gêneros, rádio. O player é um único cartão: capa, título, volume, avançar, repetir. Coleções: uma compartilhada (tudo o que já tocou) e uma pessoal para cada membro |
| **Salas de voz pessoais** | Um membro entra em "Создать канал" (Criar canal) e ganha sua própria sala: pode trancá-la (aparece 🔒 no nome), renomeá-la, definir um limite, convidar ou expulsar alguém. Uma sala vazia é excluída automaticamente |
| **Níveis e conquistas** | Níveis por mensagens, cargos por atividade, conquistas como "Полуночник" (Coruja noturna) e "Меломан" (Melômano), rankings |
| **Aniversários** | Parabéns no calendário, um cargo de aniversariante para o dia, feriados |
| **Cinema** | Sessões com anúncio e lembretes, um cartão de filme com capa, busca de filme por título ou por ator, uma seleção de filmes com votação, um evento em "Мероприятия" (Eventos). Um controle remoto do anfitrião na sala de cinema: modo silencioso, "levantar a mão", passar a palavra |
| **Candidaturas para a equipe** | Um questionário para moderadores e administradores, avaliação com botões, um canal de voz para a entrevista |
| **Família** | Para GTA RP e jogos parecidos: candidaturas à família, RH, período de experiência, um pool de veículos e contratos: reunir uma equipe com cronômetro, partes das contas e do dinheiro, uma lista paralela, um relatório semanal |
| **Proteção** | Flood, repetições, menções em massa, links de phishing, raids, contas novas |
| **Ideias e hall da fama** | Ideias com votação, melhores mensagens por reações, um resumo semanal, lembretes com `/remind` |
| **Canais só de fotos** | Nos canais de "capturas de tela" o bot apaga mensagens sem imagens |
| **Contador de membros** | Um canal de voz com o número de membros |
| **Canais +18** | Canais fechados para meninas e meninos a partir de 18 anos, com acesso baseado nos dados do questionário |
| **Encaminhamento de notícias** | Copia as publicações de um canal de outro servidor para o seu canal |
| **Sem mensagens de tópico** | Remove a mensagem do sistema "iniciou um tópico" em todos os canais; o tópico em si permanece |

Qualquer recurso pode ser desativado. Um recurso desativado não é carregado e não cria canais.

---

## O que você precisa

- Um computador com **Windows 10 ou 11** que fique ligado quase o tempo todo: o bot funciona enquanto o computador
  funciona. Você pode adicionar mais computadores ou uma hospedagem, e aí o bot nunca desliga.
- Seu próprio servidor de Discord onde você seja o dono ou administrador.
- 15 minutos. Python, FFmpeg e todo o resto são instalados pelo instalador.

Não tem Windows? O bot também roda em um servidor Linux ou no Docker, veja [hospedagem](#hospedagem-e-linux).

---

## Instalação

### Passo 1. Crie o bot no Discord

1. Abra [discord.com/developers/applications](https://discord.com/developers/applications) e faça login.
2. Clique em **New Application**, digite o nome do bot e clique em **Create**.
3. Abra a seção **Bot** à esquerda:
   - clique em **Reset Token** e depois em **Copy**. Essa é a chave (token) do bot, você vai precisar dela no passo 3.
     A chave dá acesso total ao bot: não mostre a ninguém;
   - mais abaixo, no bloco **Privileged Gateway Intents**, ative **Server Members Intent** e
     **Message Content Intent**, e clique em **Save Changes**.
4. Opcional: em **General Information** envie um avatar e uma descrição para o bot.

### Passo 2. Baixe e instale

1. No topo desta página clique em **Code** e depois em **Download ZIP**.
2. Descompacte o arquivo: clique com o botão direito → **Extract All** ("Извлечь всё").
3. Na pasta descompactada, dê um duplo clique em **`УСТАНОВИТЬ.bat`** (INSTALL.bat).
   Se o Windows mostrar "Windows protected your PC" ("Система Windows защитила ваш компьютер"), clique em **More info**
   ("Подробнее") → **Run anyway** ("Выполнить в любом случае").
4. Espere de 5 a 10 minutos. O instalador instala Python, FFmpeg, Deno e as bibliotecas do bot, e copia o bot para a
   pasta `C:\Users\<name>\DiscordBot`. No final o **painel de controle** abre e um atalho aparece na área de trabalho.

> **Como abrir o painel depois.** O atalho da área de trabalho ou o arquivo **`Запуск.bat`** (Launch.bat). Ele fica na
> pasta do bot (`C:\Users\<name>\DiscordBot`) e na pasta baixada. O `Запуск.bat` baixado encontra o bot instalado por
> conta própria.

### Passo 3. Conecte o bot

O painel abre na seção **Подключение** (Conexão).

1. Cole a chave do bot do passo 1 e clique em **Проверить** (Verificar). O painel mostra o nome do bot e se as
   permissões necessárias estão ativadas.
2. Clique em **Пригласить** (Convidar), escolha seu servidor e confirme. O bot precisa de direitos de administrador
   para criar canais e cargos.
3. Clique em **Проверить** (Verificar) de novo e escolha o servidor na lista.
4. Na parte de baixo da janela clique em **Сохранить** (Salvar) (ou Ctrl+S).

### Passo 4. Configure para o seu servidor

Percorra as seções à esquerda. Cada uma é descrita em detalhes abaixo, em [Painel de controle](#painel-de-controle).

- **Основное** (Geral) - o nome do bot, o nome do servidor, o fuso horário.
- **Функции** (Recursos) - o que ativar e como configurar.
- **Игры и отделы** (Jogos e departamentos) - os jogos do questionário e suas categorias.
- **Роли** (Cargos), **Каналы** (Canais) - nomes. Se o servidor já tiver um cargo ou canal com esse nome, o bot usa o
  existente.
- **Правила** (Regras) - o texto das regras do servidor.
- **Оформление** (Aparência) - o fundo e as cores do cartão do novo membro, com pré-visualização.

As alterações só são guardadas depois de **Сохранить** (Salvar). Até lá você pode desfazê-las com o botão
**Отменить** (Cancelar) na parte de baixo da janela.

### Passo 5. Monte o servidor

1. Abra **Обслуживание** (Manutenção) → **Что создаст бот** (O que o bot vai criar) → **Проверить** (Verificar).
   Aparece uma lista de cargos e canais que faltam. Nada é alterado.
2. Clique em **Построить сервер** (Montar o servidor). O bot cria o que falta e coloca os painéis com botões. Ele não
   exclui nada e não mexe nos canais existentes.
3. No Discord abra **Server Settings → Roles** e arraste o cargo do bot o mais alto possível, abaixo do cargo do dono.
   O bot só consegue dar cargos que estejam abaixo do dele.
4. Clique mais uma vez em **Построить сервер** (Montar o servidor): o bot organiza os cargos em ordem.

### Passo 6. Inicie o bot

Abra **Обзор** (Visão geral) e clique em **Запустить** (Iniciar). Após alguns segundos o status sob o nome do bot muda
para "Работает на этом ПК" (Rodando neste PC). Depois disso o bot inicia sozinho junto com o Windows.

Confira o resultado: entre no servidor com uma segunda conta e passe pelo questionário como recém-chegado.

---

## Painel de controle

O painel abre com o atalho da área de trabalho ou com o arquivo `Запуск.bat`. As seções ficam à esquerda e, sob o nome
do bot, aparece o estado atual dele.
O tema acompanha o Windows (claro ou escuro); pode ser alterado na seção "О программе" (Sobre).

<p align="center">
  <img src="docs/manager_features.pt-BR.png" width="88%" alt="A seção Recursos">
</p>

### Обзор (Visão geral)

A tela principal: se o bot está rodando e onde, há quanto tempo sem interrupção, a versão do código, quando o banco de
dados foi salvo pela última vez. Botões **Запустить** (Iniciar), **Перезапустить** (Reiniciar) e **Остановить**
(Parar).

Enquanto o bot não estiver totalmente configurado, aparece aqui uma lista "Первые шаги" (Primeiros passos) com um
atalho para a seção certa. Se houver vários computadores, dá para ver quais estão online e quanta carga têm.

### Подключение (Conexão)

- A chave do bot: verificação da chave, uma dica se faltarem permissões.
- Escolha do servidor e convite do bot.

A chave é guardada apenas neste computador (o arquivo `.env`).

### Основное (Geral)

- O nome do bot: aparece no painel, nos atalhos e nos instaladores.
- O nome do servidor: usado em saudações, regras e imagens.
- O apelido do bot no servidor.
- O fuso horário e seu rótulo, por exemplo "20:30 (МСК)" (horário de Moscou).

### Функции (Recursos)

Cada recurso do bot é um bloco separado com uma chave liga/desliga. Expanda o bloco para configurar os detalhes:

- **Níveis** - quantas mensagens são necessárias por nível;
- **Aniversários** - a que horas enviar os parabéns;
- **Candidaturas para a equipe** - depois de quantos dias é possível se candidatar de novo;
- **Proteção** - limites de flood, timeouts, proteção contra raids;
- **Música** - a chave do VKontakte para as playlists;
- **Encaminhamento de notícias** - a lista de canais de origem.

### Игры и отделы (Jogos e departamentos)

A lista de jogos do questionário: o emoji do botão, o nome, o cargo, os cargos adicionais do departamento. Para cada
jogo o bot cria uma categoria com canais e um cargo de administrador de departamento. Se um jogo já tiver sua própria
categoria, informe o ID dela: o bot não a refaz, só adiciona os direitos do administrador do departamento.

### Роли (Cargos)

- Nomes dos cargos de administração e de membro, cargos de gênero.
- Cargos por mensagens, conquistas com condições.
- Cargos nomeados com seus donos.
- Dicas de "para quem dar" no painel de administração.
- Cargos de outros bots que devem ficar abaixo de todos os outros.

### Каналы (Canais)

Nomes de todas as categorias e canais, agrupados por recurso. Para os canais importantes você pode informar um ID:
assim o canal pode ser renomeado no Discord e o bot continuará encontrando-o.

### Правила (Regras)

O texto das regras: uma introdução, seções com itens, punições, uma assinatura. Marcadores:

| Marcador | O que é inserido |
|---|---|
| `{server}` | o nome do servidor |
| `{games}` | a lista de jogos |
| `{welcome}` | um link para o canal do questionário |
| `{girls}`, `{boys}` | os canais +18 |

O botão **Опубликовать в Discord** (Publicar no Discord) publica as regras de novo no canal de regras.

### Оформление (Aparência)

O fundo, as cores e as legendas do cartão do novo membro com pré-visualização ao vivo. As mesmas cores são usadas nos
cartões de filmes.

### Компьютеры (Computadores)

O modo de vários computadores e hospedagem. Mais na [seção separada](#vários-computadores-e-hospedagem).

### Обслуживание (Manutenção)

- Verificação e montagem do servidor, publicação das regras.
- Atualizações: a versão do código, distribuição para outros computadores, verificação.
- Backups do banco de dados.
- Inicialização automática com o Windows, um atalho na área de trabalho, acesso rápido aos arquivos.

### Журнал (Log)

Logs do bot, do despachante e do próprio painel. Busca, um filtro "Только ошибки" (Somente erros), atualização em
tempo real.

### Depois de salvar

O bot aplica as novas configurações após reiniciar. Depois de **Сохранить** (Salvar), o painel oferece
**Перезапустить сейчас** (Reiniciar agora). Se houver vários computadores, as configurações também são enviadas na
hora para os outros.

---

## O que o bot cria no servidor

Os nomes podem ser alterados na seção **Каналы** (Canais). Se já existir um canal com esse nome, o bot o usa. Os nomes
dos canais estão em russo; a tabela traz as traduções.

| Categoria | Canais |
|---|---|
| **Informações** | regras, início (o questionário), recém-chegados, notícias |
| **Bate-papo** | bate-papo geral, memes; canais +18, se ativados |
| **Atividade** | calendário, níveis, conquistas, ideias, melhores |
| **Voz** | controle de salas, "Создать канал" (Criar canal), contador de membros |
| **Jogo** (uma por jogo) | notícias, bate-papo, capturas de tela, "Создать канал" (Criar canal) |
| **Cinema** | cartaz, seleção, sala de cinema |
| **Candidaturas para a equipe** | candidatar-se, candidaturas, espera pela entrevista |
| **Família** | se ativada |
| **Administração** | painel de administração, minipainel, painel de moderadores, bate-papos, logs, avaliações, configurações do cinema |

Cargos: membro, recém-chegado sem questionário, administrador-chefe, moderador-chefe, administração, moderador,
cargos de gênero, cargos de jogos e administradores de departamento, níveis, conquistas, aniversariante, cinéfilo.

Permissões:

- um recém-chegado sem questionário vê apenas as regras, o canal do questionário e as saudações;
- a categoria de um jogo só é vista por quem escolheu esse jogo;
- um administrador de departamento modera apenas o seu próprio departamento;
- a área de administração só é vista pela administração e pelo moderador-chefe; os moderadores veem o seu próprio
  painel de moderadores e o bate-papo de moderadores.

---

## Vários computadores e hospedagem

O bot pode ser instalado em vários computadores (o seu, os de seus amigos - até cinco ou mais) e em uma hospedagem.
Exatamente **uma cópia** funciona a cada momento:

- se o computador em que o bot roda desligar, em cerca de um minuto o bot continua em outro;
- **o computador mais livre** (ativado por padrão): cada computador informa sua carga. Se alguém começar a jogar no
  computador onde está o bot e ele estiver muito carregado enquanto outro estiver bem mais livre, o bot se muda para lá.
  A mudança acontece no máximo uma vez a cada 10 minutos e nunca durante a música;
- sem esse modo o bot funciona estritamente por **número na fila**: o nº 1 sempre pega o bot, o nº 2 o substitui;
- o modo **"Только по кнопке"** (Somente pelo botão): um computador assim nunca pega o bot por conta própria. O bot só
  vai para ele se você clicar em **Забрать бота сюда** (Trazer o bot para cá);
- o banco de dados (níveis, aniversários, filmes), as configurações e as atualizações se movem junto com o bot.

Tudo isso passa pelo canal de serviço privado `bot-sync` do seu servidor, sem serviços de terceiros.

<p align="center">
  <img src="docs/manager_computers.pt-BR.png" width="88%" alt="A seção Computadores">
</p>

**Como ativar**

1. A seção **Компьютеры** (Computadores) → **Включить синхронизацию** (Ativar a sincronização), e depois concorde em
   reiniciar o bot.
2. No bloco "Установщик для другого компьютера" (Instalador para outro computador) informe o nome, o tipo, o número na
   fila e o modo, e clique em **Собрать на рабочий стол** (Gerar na área de trabalho).
3. Entregue o arquivo a esse computador pessoalmente (um pen drive, uma mensagem privada): ele contém a chave do bot.
4. Lá, descompacte o arquivo e execute `УСТАНОВИТЬ.bat`. Não precisa de mais nada.

**Você pode gerenciar de qualquer computador.** A seção "Компьютеры" (Computadores) mostra todos os computadores: onde
o bot está funcionando, quem está de reserva, quem está offline e quanta carga cada um tem. Os botões funcionam onde
quer que o bot esteja:

| Botão | O que faz |
|---|---|
| Перезапустить бота (Reiniciar o bot) | reinicia o bot onde ele está rodando agora |
| Забрать бота на этот компьютер (Trazer o bot para este computador) | move o bot para cá e o fixa: a fila e a carga não valem |
| Вернуть по приоритету (Voltar à prioridade) | remove a fixação |
| Опубликовать обновление (Publicar a atualização; seção "Обслуживание" (Manutenção)) | envia o código e as configurações para todos os computadores |

No Discord o comando `/status` mostra o mesmo.

### Hospedagem e Linux

O bot também funciona sem Windows: em uma VPS, no Docker ou em uma hospedagem com painel para bots. A hospedagem pode
ser um dos computadores da fila (por exemplo, um nº 1 sempre ligado) ou o único lugar onde o bot roda.

Na seção **Компьютеры** (Computadores) escolha o tipo "Хостинг или сервер" (Hospedagem ou servidor) e gere o
arquivo. Dentro há um `ПРОЧТИ-ХОСТИНГ.txt` (READ-HOSTING.txt):

| Opção | Como executar |
|---|---|
| **VPS** (Ubuntu, Debian) | descompacte e execute `bash install/install.sh`: o script instala tudo e ativa a inicialização automática (o serviço `discord-bot`) |
| **Docker** | `docker compose up -d --build` |
| **Hospedagem com painel** (Pterodactyl e similares) | envie os arquivos, o arquivo de inicialização é `supervisor.py`, as dependências estão em `requirements.txt` |

Se a sincronização não estiver ativada, o bot funcionará apenas na hospedagem. No seu próprio computador ele precisa
então ser parado; caso contrário, dois bots vão iniciar.

Também é possível sem o arquivo: copie `.env.example` para `.env` e informe a chave do bot e o ID do servidor. O nome e
o número na fila são definidos com as variáveis de ambiente `HOST_NAME` e `HOST_PRIORITY`.

---

## Comandos do bot

A maioria dos recursos funciona com botões nos canais: o questionário, o painel de administração, as salas, o cinema.

| Para todos | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | música |
| `/picks` (`mine: True` para as suas) | coleções de músicas: a compartilhada e as suas |
| `/contracts-report` | contratos da família de uma semana: contas, dinheiro, tesouraria |
| `/cinema-remote` | controle remoto da sala de cinema (modo silencioso e passar a palavra são para anfitriões) |
| `/room ...` | sua própria sala de voz: nome, limite, trava, convidar, expulsar |
| `/rank` `/top` `/achievements` | nível, ranking, conquistas |
| `/birthday set` `/birthday list` `/birthday privacy` | aniversários |
| `/remind` | um lembrete: `30м`, `2ч`, `1д` ou `18:30` (minutos, horas, dias) |

| Para a administração | |
|---|---|
| `/setup` | montar ou terminar de montar o servidor (igual ao do painel) |
| `/setup-check` | mostrar o que o `/setup` vai criar, sem alterar nada |
| `/rules` | publicar as regras de novo |
| `/panels` | publicar o painel do questionário de novo |
| `/dept-admin add` / `remove` | nomear ou remover um administrador de departamento |
| `/birthday add` / `remove` | um aniversário para um membro |
| `/digest` | o resumo da semana agora mesmo |
| `/status` | onde o bot está rodando, todos os computadores |
| `/welcome-test` | o cartão de boas-vindas em você mesmo |

---

## Atualização

Baixe o novo ZIP desta página e copie os arquivos para a pasta do bot, substituindo. **Não substitua**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- a pasta `runtime`.

Depois, no painel: **Обзор → Перезапустить** (Visão geral → Reiniciar).

Se houver vários computadores, atualize um e clique em **Обслуживание → Опубликовать обновление** (Manutenção →
Publicar a atualização): os outros se atualizam sozinhos em um minuto.

---

## Solução de problemas

| Problema | O que fazer |
|---|---|
| O bot está offline | **Обзор → Запустить** (Visão geral → Iniciar). Os detalhes estão na seção **Журнал** (Log) |
| "Ключ не подходит" (A chave não serve) | No portal: Bot → **Reset Token**, cole a nova chave em **Подключение** (Conexão) |
| O bot não vê os membros nem o texto das mensagens | Server Members Intent e Message Content Intent não estão ativados (passo 1). **Подключение** (Conexão) mostra qual deles está desligado |
| O bot não dá cargos | O cargo do bot precisa estar acima dos cargos que ele dá: Server Settings → Roles |
| Não há comandos de barra | Espere um minuto após o primeiro início e reinicie o Discord (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | O YouTube bloqueia o servidor do bot (na maioria das vezes em hospedagens). Então o bot procura a música no VK e no SoundCloud por conta própria. Para trazer o YouTube de volta: entre no YouTube em um navegador, exporte os cookies para `cookies.txt` com uma extensão como "Get cookies.txt LOCALLY", coloque o arquivo ao lado do bot e informe o caminho dele em **Функции → Музыка → Cookies YouTube** (`YT_COOKIES` no `.env`) |
| A música do VK não toca | É preciso uma chave do VKontakte (**Функции → Музыка**). "Token is invalid" significa que você precisa de uma chave nova |
| Um membro voltou ao servidor e o questionário diz "já preenchido" | Agora o bot lembra dos cargos dos membros que saem e os devolve na volta. Ele não devolve cargos de administrador nem de moderador: esses são dados pela administração |
| A música não toca | O instalador instala o FFmpeg sozinho. Se falhou: `winget install Gyan.FFmpeg` e reinicie. O caminho do FFmpeg pode ser definido em **Функции → Музыка** (Recursos → Música) |
| As imagens não são desenhadas após ativar sem internet | O Windows (Smart App Control) às vezes bloqueia a biblioteca de imagens sem rede. Reinicie o bot quando a internet voltar |
| Erros do bot | O bot os escreve no canal de logs da área de administração e no **Журнал** (Log) |

---

## Arquivos e configuração manual

Tudo o que está abaixo é alterado no painel. Os arquivos são úteis para um backup ou para mudar para outro computador.

| Arquivo | O que contém |
|---|---|
| `Запуск.bat` | abre o painel de controle |
| `УСТАНОВИТЬ.bat` | instalação ou reinstalação neste computador |
| `settings.json` | suas configurações: apenas o que difere de `settings.example.json` |
| `settings.example.json` | todas as configurações com valores padrão, não altere |
| `rules.json` | as regras do servidor, se você as alterou (senão, usa-se `rules.example.json`) |
| `.env` | a chave do bot, o ID do servidor e dados do serviço de sincronização - **não mostre a ninguém** |
| `host.json` | o nome, o número na fila e o modo deste computador |
| `assets/welcome_bg.png` | seu fundo do cartão do novo membro |
| `bot.db` | o banco de dados: níveis, aniversários, filmes; as cópias ficam em `runtime/backups` |

---

## Segurança

- A chave do bot (`.env`) e o banco de dados (`bot.db`) são guardados apenas nos seus computadores e nunca vão para o
  git (veja `.gitignore`).
- Se a chave pode ter vazado, clique em **Reset Token** no portal e cole a nova chave no painel.
- O bot não exclui nada no servidor:
  - nos canais existentes ele apenas **adiciona** as permissões de seus próprios cargos (recém-chegado sem
    questionário, administrador de departamento) e não mexe nas outras permissões;
  - ele configura por completo apenas as suas próprias categorias de serviço: a área de administração e as categorias
    de jogos que ele criou.

---

## Para desenvolvedores

- O bot é feito em Python e discord.py. O ponto de entrada é `bot.py`, os recursos estão em `cogs/`.
- O despachante de vários computadores é `supervisor.py` e `sync.py`.
- O painel de controle é o pacote `manager/` (Tkinter e o tema sv-ttk). A estrutura do painel e as regras de design
  estão descritas em [`manager/DEVELOPING.md`](manager/DEVELOPING.md).
- Verificar uma seção do painel sem iniciar um bot de verdade:
  `python -m manager.devtools check <section>`.
- Verificar se todas as configurações são editáveis no painel: `python -m manager.coverage`.
- Testes: `python -m pytest tests` (contratos, player, salas, controle remoto do cinema; não precisa de Discord).
- Ícones do player: `python tools/make_icons.py` desenha `assets/icons/*.png`; o bot os envia como emojis do
  aplicativo.

## Licença

O código é [MIT](LICENSE). A fonte Inter é [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt).
Os ícones são Segoe Fluent Icons do Windows.
