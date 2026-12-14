# Oyun odaklı Discord sunucusu için bot

[English](README.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Español](README.es.md) | [Polski](README.pl.md) | [**Türkçe**](README.tr.md) | [Русский](README.ru.md) | [Português (Brasil)](README.pt-BR.md) | [Українська](README.uk.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [한국어](README.ko.md)

Sunucuyu kendisi kuran ve düzeni koruyan Rusça bir bot: yeni gelenler için anket, kendi yöneticileri olan oyun
departmanları, müzik, kişisel ses odaları, seviyeler ve başarımlar, doğum günleri, sinema salonu, yetkili
başvuruları, spam koruması ve çok daha fazlası.

Her şey **kontrol panelinde** ayarlanır; bu, sıradan bir Windows programıdır. Dosya düzenlemek ya da programlama
bilmek gerekmez. Bot birkaç bilgisayarda ve bir hostta çalışabilir: biri kapanırsa bot kendiliğinden diğerinde devam
eder.

Not: botun kendi arayüzü (kanal ve rol adları, düğmeler, mesajlar) Rusçadır. Gördüğünüz veya yazacağınız Rusça adlar
aşağıda olduğu gibi bırakılmıştır, yanlarında parantez içinde Türkçe karşılıkları verilmiştir.

<p align="center">
  <img src="docs/manager_overview.tr.png" width="88%" alt="Kontrol paneli: genel bakış">
</p>
<p align="center"><sub>Bu ekran görüntülerinde panelin metni çevrilmiştir; panelin kendisi Rusçadır.</sub></p>

<p align="center">
  <img src="docs/welcome.tr.png" width="44%" alt="Yeni üye kartı">
  <img src="docs/film.tr.png" width="44%" alt="Sinema salonunda film kartı">
</p>

## İçindekiler

1. [Özellikler](#özellikler)
2. [Gerekenler](#gerekenler)
3. [Kurulum](#kurulum)
4. [Kontrol paneli](#kontrol-paneli)
5. [Bot sunucuda neler oluşturur](#bot-sunucuda-neler-oluşturur)
6. [Birden fazla bilgisayar ve hosting](#birden-fazla-bilgisayar-ve-hosting)
7. [Bot komutları](#bot-komutları)
8. [Güncelleme](#güncelleme)
9. [Sorun giderme](#sorun-giderme)
10. [Dosyalar ve manuel kurulum](#dosyalar-ve-manuel-kurulum)
11. [Güvenlik](#güvenlik)
12. [Geliştiriciler için](#geliştiriciler-için)

---

## Özellikler

| Özellik | Ne yapar |
|---|---|
| **Yeni gelenler için anket** | Yeni gelen yalnızca kuralları ve anket kanalını görür. Cinsiyetini, doğum tarihini ve oyunlarını seçer, ardından sunucu açılır. Anket atlanamaz: diğer botların verdiği roller anket tamamlanana kadar bekler |
| **Oyun departmanları** | Her oyunun kendi rolü, kanal kategorisi (haberler, sohbet, ekran görüntüleri, "Создать канал" (Kanal oluştur)) ve kendi departman yöneticisi vardır. Yalnızca kendi departmanını yönetir |
| **Discord'da yönetici paneli** | Rol verme ve alma, uyarılar, zaman aşımı, kurallardan seçilen gerekçeyle atma ve yasaklama, duyurular, üyelerin doğum günleri, "kime hangi rol verilmeli" ipuçları |
| **Moderatör paneli** | Moderatörler için ayrı bir panel: yalnızca cezalar, tehlikeli düğmeler yok |
| **Yeni üye kartı** | Avatar ve üye numarası olan bir karşılama görseli. Kendi arka planınız ve renkleriniz |
| **Müzik** | Ada veya bağlantıya göre `/play` (YouTube, VKontakte, SoundCloud), çalma listeleri, türler, radyo. Oynatıcı tek bir karttır: kapak, başlık, ses, ileri/geri sarma, tekrar. Koleksiyonlar: ortak (çalınan her şey) ve her üye için kişisel |
| **Kişisel ses odaları** | Üye "Создать канал" (Kanal oluştur) kanalına katılır ve kendi odasını alır: kilitleyebilir (adında 🔒 görünür), yeniden adlandırabilir, limit koyabilir, birini davet edebilir veya atabilir. Boş oda otomatik silinir |
| **Seviyeler ve başarımlar** | Mesajlara göre seviyeler, etkinliğe göre roller, "Полуночник" (Gece Kuşu) ve "Меломан" (Müzik Tutkunu) gibi başarımlar, sıralama tabloları |
| **Doğum günleri** | Takvimde tebrikler, gün boyunca doğum günü rolü, tatiller |
| **Sinema salonu** | Duyuru ve hatırlatmalı gösterimler, kapaklı film kartı, filmi ada veya oyuncuya göre bulma, oylamalı film seçkisi, "Мероприятия" (Etkinlikler) içinde etkinlik. Sinema salonunda sunucu kumandası: sessiz mod, "el kaldır", söz verme |
| **Yetkili başvuruları** | Moderatör ve yöneticiler için anket, düğmelerle inceleme, mülakat için ses kanalı |
| **Aile** | GTA RP ve benzeri oyunlar için: aile başvuruları, İK, deneme süresi, araç havuzu ve sözleşmeler: zamanlayıcıyla ekip toplama, faturaların ve paranın payları, gölge listesi, haftalık rapor |
| **Koruma** | Flood, tekrarlar, toplu etiketleme, oltalama bağlantıları, baskınlar, yeni hesaplar |
| **Fikirler ve onur listesi** | Oylamalı fikirler, tepkilere göre en iyi mesajlar, haftalık özet, `/remind` hatırlatmaları |
| **Yalnızca fotoğraf kanalları** | "Ekran görüntüleri" kanallarında bot resimsiz mesajları siler |
| **Üye sayacı** | Üye sayısını gösteren bir ses kanalı |
| **18+ kanallar** | 18 yaş ve üzeri kızlar ve erkekler için kapalı kanallar, erişim anket verilerine göre verilir |
| **Haber aktarımı** | Başka bir sunucunun kanalındaki gönderileri sizin kanalınıza kopyalar |
| **Konu mesajı yok** | Tüm kanallarda sistemin "konu başlattı" mesajını kaldırır; konunun kendisi kalır |

Her özellik kapatılabilir. Kapalı bir özellik yüklenmez ve kanal oluşturmaz.

---

## Gerekenler

- Neredeyse her zaman açık olan **Windows 10 veya 11** yüklü bir bilgisayar: bot, bilgisayar çalıştığı sürece çalışır.
  Daha fazla bilgisayar veya bir host ekleyebilirsiniz, o zaman bot hiç kapanmaz.
- Sahibi ya da yöneticisi olduğunuz kendi Discord sunucunuz.
- 15 dakika. Python, FFmpeg ve geri kalan her şey kurulum programıyla yüklenir.

Windows yok mu? Bot bir Linux sunucusunda veya Docker'da da çalışır, bkz. [hosting](#hosting-ve-linux).

---

## Kurulum

### Adım 1. Botu Discord'da oluşturun

1. [discord.com/developers/applications](https://discord.com/developers/applications) adresini açın ve giriş yapın.
2. **New Application**'a tıklayın, botun adını girin ve **Create**'e tıklayın.
3. Soldaki **Bot** bölümünü açın:
   - **Reset Token**'a, sonra **Copy**'ye tıklayın. Bu, botun anahtarıdır (token), 3. adımda lazım olacak.
     Anahtar botun üzerinde tam yetki verir: kimseye göstermeyin;
   - aşağıdaki **Privileged Gateway Intents** bölümünde **Server Members Intent** ve
     **Message Content Intent**'i açın, sonra **Save Changes**'e tıklayın.
4. İsteğe bağlı: **General Information** bölümünde bota bir avatar ve açıklama yükleyin.

### Adım 2. İndirin ve kurun

1. Bu sayfanın üstünde **Code**'a, sonra **Download ZIP**'e tıklayın.
2. Arşivi açın: sağ tık → **Extract All** ("Извлечь всё").
3. Açılan klasörde **`УСТАНОВИТЬ.bat`** (INSTALL.bat) dosyasına çift tıklayın.
   Windows "Windows protected your PC" ("Система Windows защитила ваш компьютер") uyarısı gösterirse **More info**
   ("Подробнее") → **Run anyway** ("Выполнить в любом случае") seçeneklerine tıklayın.
4. 5-10 dakika bekleyin. Kurulum programı Python, FFmpeg, Deno ve botun kütüphanelerini yükler ve botu
   `C:\Users\<ad>\DiscordBot` klasörüne kopyalar. Sonunda **kontrol paneli** açılır ve masaüstünde bir kısayol belirir.

> **Paneli sonradan nasıl açarsınız.** Masaüstü kısayolu veya **`Запуск.bat`** (Launch.bat) dosyası. Bu dosya botun
> klasöründe (`C:\Users\<ad>\DiscordBot`) ve indirdiğiniz klasörde bulunur. İndirdiğiniz `Запуск.bat`, kurulu botu
> kendisi bulur.

### Adım 3. Botu bağlayın

Panel **Подключение** (Bağlantı) bölümünde açılır.

1. 1. adımdaki bot anahtarını yapıştırın ve **Проверить** (Kontrol et)'e tıklayın. Panel botun adını ve gerekli
   izinlerin açık olup olmadığını gösterir.
2. **Пригласить** (Davet et)'e tıklayın, sunucunuzu seçin ve onaylayın. Bot, kanal ve rol oluşturmak için yönetici
   yetkisine ihtiyaç duyar.
3. **Проверить** (Kontrol et)'e tekrar tıklayın ve listeden sunucuyu seçin.
4. Pencerenin altında **Сохранить** (Kaydet)'e tıklayın (veya Ctrl+S).

### Adım 4. Sunucunuza göre ayarlayın

Soldaki bölümleri sırayla gezin. Her biri aşağıda, [Kontrol paneli](#kontrol-paneli) başlığında ayrıntılı anlatılır.

- **Основное** (Genel) - botun adı, sunucunun adı, saat dilimi.
- **Функции** (Özellikler) - nelerin açılacağı ve nasıl ayarlanacağı.
- **Игры и отделы** (Oyunlar ve departmanlar) - anket için oyunlar ve kategorileri.
- **Роли** (Roller), **Каналы** (Kanallar) - adlar. Sunucuda bu adda bir rol veya kanal zaten varsa bot mevcut olanı
  kullanır.
- **Правила** (Kurallar) - sunucu kurallarının metni.
- **Оформление** (Görünüm) - yeni üye kartının arka planı ve renkleri, önizlemeyle birlikte.

Değişiklikler yalnızca **Сохранить** (Kaydet)'ten sonra saklanır. O ana kadar pencerenin altındaki **Отменить**
(İptal) düğmesiyle geri alabilirsiniz.

### Adım 5. Sunucuyu kurun

1. **Обслуживание** (Bakım) → **Что создаст бот** (Bot neler oluşturacak) → **Проверить** (Kontrol et) bölümünü açın.
   Eksik rollerin ve kanalların listesi görünür. Hiçbir şey değişmez.
2. **Построить сервер** (Sunucuyu kur)'a tıklayın. Bot eksikleri oluşturur ve düğmeli panelleri yerleştirir.
   Hiçbir şey silmez ve mevcut kanallara dokunmaz.
3. Discord'da **Server Settings → Roles** bölümünü açın ve botun rolünü sahibin rolünün altına, mümkün olduğunca
   yukarı sürükleyin. Bot yalnızca kendi rolünün altındaki rolleri verebilir.
4. **Построить сервер** (Sunucuyu kur)'a bir kez daha tıklayın: bot rolleri sıraya dizer.

### Adım 6. Botu başlatın

**Обзор** (Genel bakış) bölümünü açın ve **Запустить** (Başlat)'a tıklayın. Birkaç saniye sonra botun adı altındaki
durum "Работает на этом ПК" (Bu bilgisayarda çalışıyor) olur. Bundan sonra bot Windows ile birlikte kendiliğinden
başlar.

Sonucu kontrol edin: ikinci bir hesapla sunucuya katılın ve anketi yeni gelen olarak doldurun.

---

## Kontrol paneli

Panel, masaüstü kısayoluyla veya `Запуск.bat` dosyasıyla açılır. Bölümler solda, botun adının altında ise
şu anki durumu yer alır.
Tema Windows'u izler (açık veya koyu); "О программе" (Hakkında) bölümünden değiştirilebilir.

<p align="center">
  <img src="docs/manager_features.tr.png" width="88%" alt="Özellikler bölümü">
</p>

### Обзор (Genel bakış)

Ana ekran: botun çalışıp çalışmadığı ve nerede çalıştığı, kesintisiz ne kadar süredir çalıştığı, kod sürümü,
veritabanının en son ne zaman kaydedildiği. **Запустить** (Başlat), **Перезапустить** (Yeniden başlat) ve
**Остановить** (Durdur) düğmeleri.

Bot tam olarak ayarlanana kadar burada doğru bölüme geçiş bağlantılı bir "Первые шаги" (İlk adımlar) listesi
gösterilir. Birden fazla bilgisayar varsa hangilerinin çevrimiçi olduğunu ve ne kadar yüklü olduklarını görebilirsiniz.

### Подключение (Bağlantı)

- Botun anahtarı: anahtar kontrolü, izin eksikse ipucu.
- Sunucu seçimi ve botu davet etme.

Anahtar yalnızca bu bilgisayarda saklanır (`.env` dosyası).

### Основное (Genel)

- Botun adı: panelde, kısayollarda ve kurulum programlarında görünür.
- Sunucunun adı: karşılamalarda, kurallarda ve görsellerde kullanılır.
- Botun sunucudaki takma adı.
- Saat dilimi ve etiketi, örneğin "20:30 (МСК)" (Moskova saati).

### Функции (Özellikler)

Botun her özelliği, anahtarı olan ayrı bir bloktur. Ayrıntıları ayarlamak için bloğu genişletin:

- **Seviyeler** - bir seviye için kaç mesaj gerektiği;
- **Doğum günleri** - tebriklerin hangi saatte gönderileceği;
- **Yetkili başvuruları** - kaç gün sonra tekrar başvurulabileceği;
- **Koruma** - flood eşikleri, zaman aşımları, baskın koruması;
- **Müzik** - çalma listeleri için VKontakte anahtarı;
- **Haber aktarımı** - kaynak kanalların listesi.

### Игры и отделы (Oyunlar ve departmanlar)

Anket için oyun listesi: düğmedeki emoji, ad, rol, departmanın ek rolleri. Bot her oyun için kanallı bir kategori ve
bir departman yöneticisi rolü oluşturur. Bir oyunun zaten kendi kategorisi varsa kimliğini (ID) girin: bot onu yeniden
kurmaz, yalnızca departman yöneticisinin yetkilerini ekler.

### Роли (Roller)

- Yönetim ve üye rollerinin, cinsiyet rollerinin adları.
- Mesaj rolleri, koşullu başarımlar.
- Sahipleri olan adlandırılmış roller.
- Yönetici paneli için "Kime verilmeli" ipuçları.
- Diğer botların, tüm diğerlerinin altında kalması gereken rolleri.

### Каналы (Kanallar)

Tüm kategorilerin ve kanalların adları, özelliğe göre gruplanmış. Önemli kanallar için bir ID girebilirsiniz: böylece
kanal Discord'da yeniden adlandırılsa bile bot onu bulur.

### Правила (Kurallar)

Kuralların metni: giriş, maddeli bölümler, cezalar, imza. Yer tutucular:

| Yer tutucu | Ne eklenir |
|---|---|
| `{server}` | sunucunun adı |
| `{games}` | oyunların listesi |
| `{welcome}` | anket kanalının bağlantısı |
| `{girls}`, `{boys}` | 18+ kanallar |

**Опубликовать в Discord** (Discord'da yayınla) düğmesi kuralları kurallar kanalına yeniden gönderir.

### Оформление (Görünüm)

Yeni üye kartının arka planı, renkleri ve yazıları, canlı önizlemeyle. Aynı renkler film kartlarında da kullanılır.

### Компьютеры (Bilgisayarlar)

Birden fazla bilgisayar ve hosting modu. Ayrıntılar [ayrı bölümde](#birden-fazla-bilgisayar-ve-hosting).

### Обслуживание (Bakım)

- Sunucuyu kontrol etme ve kurma, kuralları yayınlama.
- Güncellemeler: kod sürümü, diğer bilgisayarlara dağıtım, kontrol.
- Veritabanı yedekleri.
- Windows ile otomatik başlatma, masaüstü kısayolu, dosyalara hızlı erişim.

### Журнал (Günlük)

Botun, dağıtıcının ve panelin kendisinin günlükleri. Arama, "Только ошибки" (Yalnızca hatalar) filtresi, gerçek
zamanlı güncelleme.

### Kaydettikten sonra

Bot yeni ayarları yeniden başlatıldıktan sonra uygular. **Сохранить** (Kaydet)'ten sonra panel **Перезапустить
сейчас** (Şimdi yeniden başlat) seçeneğini sunar. Birden fazla bilgisayar varsa ayarlar diğerlerine de hemen gönderilir.

---

## Bot sunucuda neler oluşturur

Adlar **Каналы** (Kanallar) bölümünden değiştirilebilir. Bu adda bir kanal zaten varsa bot onu kullanır. Kanal
adları Rusçadır; tabloda çevirileri verilmiştir.

| Kategori | Kanallar |
|---|---|
| **Bilgi** | kurallar, başlangıç (anket), yeni gelenler, haberler |
| **Sohbet** | genel sohbet, meme'ler; etkinse 18+ kanallar |
| **Etkinlik** | takvim, seviyeler, başarımlar, fikirler, en iyiler |
| **Ses** | oda kontrolü, "Создать канал" (Kanal oluştur), üye sayacı |
| **Oyun** (her oyun için bir tane) | haberler, sohbet, ekran görüntüleri, "Создать канал" (Kanal oluştur) |
| **Sinema salonu** | afiş, seçki, sinema salonu |
| **Yetkili başvuruları** | başvur, başvurular, mülakat bekleme |
| **Aile** | etkinse |
| **Yönetim** | yönetici paneli, mini panel, moderatör paneli, sohbetler, günlükler, puanlamalar, sinema ayarları |

Roller: üye, anketsiz yeni gelen, baş yönetici, baş moderatör, yönetim, moderatör, cinsiyet rolleri, oyun rolleri ve
departman yöneticileri, seviyeler, başarımlar, doğum günü sahibi, sinema meraklısı.

İzinler:

- anketsiz yeni gelen yalnızca kuralları, anket kanalını ve karşılamaları görür;
- bir oyunun kategorisini yalnızca o oyunu seçenler görür;
- departman yöneticisi yalnızca kendi departmanını yönetir;
- yönetim alanını yalnızca yönetim ve baş moderatör görür; moderatörler kendi moderatör panelini ve moderatör
  sohbetini görür.

---

## Birden fazla bilgisayar ve hosting

Bot birkaç bilgisayara (sizin, arkadaşlarınızın - beş ve daha fazlasına kadar) ve bir hosta kurulabilir. Her an tam
olarak **tek bir kopya** çalışır:

- botun çalıştığı bilgisayar kapanırsa yaklaşık bir dakika içinde bot başka bir bilgisayarda devam eder;
- **en boştaki bilgisayar** (varsayılan olarak açık): her bilgisayar yükünü bildirir. Biri botun olduğu bilgisayarda
  oyun açarsa ve bilgisayar ağır yüklenirse, başka biri belirgin şekilde daha boşsa bot oraya geçer. Geçiş 10 dakikada
  birden sık olmaz ve müzik sırasında asla olmaz;
- bu mod olmadan bot kesin olarak **sıra numarasına** göre çalışır: 1 numara botu her zaman alır, 2 numara onun
  yedeğidir;
- **"Только по кнопке"** (Yalnızca düğmeyle) modu: böyle bir bilgisayar botu asla kendiliğinden almaz. Bot oraya
  yalnızca **Забрать бота сюда** (Botu buraya al)'a tıklarsanız geçer;
- veritabanı (seviyeler, doğum günleri, filmler), ayarlar ve güncellemeler botla birlikte taşınır.

Bunların hepsi sunucunuzdaki özel `bot-sync` servis kanalı üzerinden, üçüncü taraf hizmetler olmadan çalışır.

<p align="center">
  <img src="docs/manager_computers.tr.png" width="88%" alt="Bilgisayarlar bölümü">
</p>

**Nasıl etkinleştirilir**

1. **Компьютеры** (Bilgisayarlar) bölümü → **Включить синхронизацию** (Senkronizasyonu aç), ardından botun yeniden
   başlatılmasını onaylayın.
2. "Установщик для другого компьютера" (Başka bir bilgisayar için kurulum programı) bloğuna adı, türü, sıra numarasını
   ve modu girin, **Собрать на рабочий стол** (Masaüstüne oluştur)'a tıklayın.
3. Arşivi o bilgisayara elden teslim edin (flash bellek, özel mesaj): içinde botun anahtarı vardır.
4. Orada arşivi açın ve `УСТАНОВИТЬ.bat` dosyasını çalıştırın. Başka bir şey gerekmez.

**Herhangi bir bilgisayardan yönetebilirsiniz.** "Компьютеры" (Bilgisayarlar) bölümü tüm bilgisayarları gösterir: bot
nerede çalışıyor, kim beklemede, kim çevrimdışı ve her birinin yükü ne kadar. Düğmeler botun bulunduğu yerden bağımsız
çalışır:

| Düğme | Ne yapar |
|---|---|
| Перезапустить бота (Botu yeniden başlat) | botu şu an çalıştığı yerde yeniden başlatır |
| Забрать бота на этот компьютер (Botu bu bilgisayara al) | botu buraya taşır ve sabitler: sıra ve yük dikkate alınmaz |
| Вернуть по приоритету (Önceliğe göre geri ver) | sabitlemeyi kaldırır |
| Опубликовать обновление (Güncellemeyi yayınla; "Обслуживание" (Bakım) bölümü) | kodu ve ayarları tüm bilgisayarlara gönderir |

Discord'da `/status` komutu aynısını gösterir.

### Hosting ve Linux

Bot Windows olmadan da çalışır: VPS'te, Docker'da veya bot paneli olan bir hostta. Host, sıradaki bilgisayarlardan biri
(örneğin her zaman açık olan 1 numara) ya da botun çalıştığı tek yer olabilir.

**Компьютеры** (Bilgisayarlar) bölümünde "Хостинг или сервер" (Host veya sunucu) türünü seçin ve arşivi oluşturun.
İçinde `ПРОЧТИ-ХОСТИНГ.txt` (READ-HOSTING.txt) bulunur:

| Seçenek | Nasıl çalıştırılır |
|---|---|
| **VPS** (Ubuntu, Debian) | arşivi açın ve `bash install/install.sh` çalıştırın: betik her şeyi kurar ve otomatik başlatmayı açar (`discord-bot` servisi) |
| **Docker** | `docker compose up -d --build` |
| **Panelli host** (Pterodactyl ve benzerleri) | dosyaları yükleyin, başlangıç dosyası `supervisor.py`, bağımlılıklar `requirements.txt` |

Senkronizasyon etkin değilse bot yalnızca hostta çalışır. Kendi bilgisayarınızda o zaman durdurulmalıdır, aksi hâlde
iki bot başlar.

Arşivsiz de mümkündür: `.env.example` dosyasını `.env` olarak kopyalayın ve botun anahtarını ile sunucu kimliğini
girin. Ad ve sıra numarası `HOST_NAME` ve `HOST_PRIORITY` ortam değişkenleriyle ayarlanır.

---

## Bot komutları

Özelliklerin çoğu kanallardaki düğmelerle çalışır: anket, yönetici paneli, odalar, sinema salonu.

| Herkes için | |
|---|---|
| `/play` `/genre` `/radio` `/skip` `/pause` `/queue` `/volume` `/stop` | müzik |
| `/picks` (kendinizinkiler için `mine: True`) | şarkı koleksiyonları: ortak olan ve sizinki |
| `/contracts-report` | bir haftalık aile sözleşmeleri: faturalar, para, kasa |
| `/cinema-remote` | sinema salonu kumandası (sessiz mod ve söz verme sunucular içindir) |
| `/room ...` | kendi ses odanız: ad, limit, kilit, davet, atma |
| `/rank` `/top` `/achievements` | seviye, sıralama, başarımlar |
| `/birthday set` `/birthday list` `/birthday privacy` | doğum günleri |
| `/remind` | hatırlatma: `30м`, `2ч`, `1д` veya `18:30` (dakika, saat, gün) |

| Yönetim için | |
|---|---|
| `/setup` | sunucuyu kurar veya kurulumu tamamlar (panelde olanla aynı) |
| `/setup-check` | `/setup`'ın neler oluşturacağını hiçbir şeyi değiştirmeden gösterir |
| `/rules` | kuralları yeniden gönderir |
| `/panels` | anket panelini yeniden gönderir |
| `/dept-admin add` / `remove` | departman yöneticisi atar veya kaldırır |
| `/birthday add` / `remove` | bir üyenin doğum günü |
| `/digest` | haftanın özetini hemen verir |
| `/status` | botun nerede çalıştığı, tüm bilgisayarlar |
| `/welcome-test` | karşılama kartını kendiniz üzerinde gösterir |

---

## Güncelleme

Bu sayfadan yeni ZIP'i indirin ve dosyaları botun klasörüne üzerine yazarak kopyalayın. **Üzerine yazmayın**:

- `.env`, `settings.json`, `rules.json`, `host.json`;
- `bot.db`;
- `runtime` klasörü.

Sonra panelde: **Обзор → Перезапустить** (Genel bakış → Yeniden başlat).

Birden fazla bilgisayar varsa birini güncelleyin ve **Обслуживание → Опубликовать обновление** (Bakım → Güncellemeyi
yayınla)'a tıklayın: diğerleri bir dakika içinde kendiliğinden güncellenir.

---

## Sorun giderme

| Sorun | Ne yapmalı |
|---|---|
| Bot çevrimdışı | **Обзор → Запустить** (Genel bakış → Başlat). Ayrıntılar **Журнал** (Günlük) bölümünde |
| "Ключ не подходит" (Anahtar uymuyor) | Portalda: Bot → **Reset Token**, yeni anahtarı **Подключение** (Bağlantı) bölümüne yapıştırın |
| Bot üyeleri veya mesaj metnini görmüyor | Server Members Intent ve Message Content Intent açık değil (adım 1). **Подключение** (Bağlantı) hangisinin kapalı olduğunu gösterir |
| Bot rol vermiyor | Botun rolü, verdiği rollerin üstünde olmalıdır: Server Settings → Roles |
| Slash komutları yok | İlk başlatmadan sonra bir dakika bekleyin ve Discord'u yeniden başlatın (Ctrl+R) |
| YouTube: "Sign in to confirm you're not a bot" | YouTube botun sunucusunu engelliyor (çoğunlukla hostingde). Bot bu durumda şarkıyı kendisi VK ve SoundCloud'da arar. YouTube'u geri getirmek için: tarayıcıda YouTube'a giriş yapın, çerezleri "Get cookies.txt LOCALLY" gibi bir eklentiyle `cookies.txt` dosyasına aktarın, dosyayı botun yanına koyun ve yolunu **Функции → Музыка → Cookies YouTube** bölümüne girin (`.env` içinde `YT_COOKIES`) |
| VK müziği çalmıyor | VKontakte anahtarı gerekir (**Функции → Музыка**). "Token is invalid" yeni bir anahtar gerektiği anlamına gelir |
| Bir üye yeniden katıldı ve anket "zaten dolduruldu" diyor | Bot artık ayrılan üyelerin rollerini hatırlıyor ve geri döndüklerinde veriyor. Yönetici veya moderatör rollerini geri vermez: bunları yönetim verir |
| Müzik çalmıyor | Kurulum programı FFmpeg'i kendisi yükler. Olmadıysa: `winget install Gyan.FFmpeg` ve yeniden başlatın. FFmpeg yolu **Функции → Музыка** (Özellikler → Müzik) bölümünde ayarlanabilir |
| İnternetsiz açıldıktan sonra görseller çizilmiyor | Windows (Smart App Control) bazen ağ yokken görsel kütüphanesini engeller. İnternet gelince botu yeniden başlatın |
| Bot hataları | Bot bunları yönetim alanındaki günlük kanalına ve **Журнал** (Günlük) bölümüne yazar |

---

## Dosyalar ve manuel kurulum

Aşağıdakilerin hepsi panelden değiştirilir. Dosyalar yedekleme veya başka bir bilgisayara taşıma için işe yarar.

| Dosya | İçinde ne var |
|---|---|
| `Запуск.bat` | kontrol panelini açar |
| `УСТАНОВИТЬ.bat` | bu bilgisayara kurulum veya yeniden kurulum |
| `settings.json` | ayarlarınız: yalnızca `settings.example.json`'dan farklı olanlar |
| `settings.example.json` | varsayılan değerleriyle tüm ayarlar, değiştirmeyin |
| `rules.json` | değiştirdiyseniz sunucu kuralları (aksi hâlde `rules.example.json` kullanılır) |
| `.env` | botun anahtarı, sunucu kimliği ve senkronizasyon servis verileri - **kimseye göstermeyin** |
| `host.json` | bu bilgisayarın adı, sıra numarası ve modu |
| `assets/welcome_bg.png` | yeni üye kartının kendi arka planınız |
| `bot.db` | veritabanı: seviyeler, doğum günleri, filmler; kopyalar `runtime/backups` içindedir |

---

## Güvenlik

- Botun anahtarı (`.env`) ve veritabanı (`bot.db`) yalnızca sizin bilgisayarlarınızda saklanır ve asla git'e girmez
  (bkz. `.gitignore`).
- Anahtarın sızmış olma ihtimali varsa portalda **Reset Token**'a tıklayın ve yeni anahtarı panele yapıştırın.
- Bot sunucuda hiçbir şey silmez:
  - mevcut kanallarda yalnızca kendi rollerinin (anketsiz yeni gelen, departman yöneticisi) izinlerini **ekler**,
    diğer izinlere dokunmaz;
  - yalnızca kendi servis kategorilerini tam olarak yapılandırır: yönetim alanını ve oluşturduğu oyun kategorilerini.

---

## Geliştiriciler için

- Bot Python ve discord.py ile yazılmıştır. Giriş noktası `bot.py`, özellikler `cogs/` içindedir.
- Çok bilgisayarlı dağıtıcı `supervisor.py` ve `sync.py`'dir.
- Kontrol paneli `manager/` paketidir (Tkinter ve sv-ttk teması). Panelin yapısı ve tasarım kuralları
  [`manager/DEVELOPING.md`](manager/DEVELOPING.md) dosyasında anlatılır.
- Gerçek bir bot başlatmadan panel bölümünü kontrol etme:
  `python -m manager.devtools check <section>`.
- Her ayarın panelde düzenlenebilir olduğunu kontrol etme: `python -m manager.coverage`.
- Testler: `python -m pytest tests` (sözleşmeler, oynatıcı, odalar, sinema kumandası; Discord gerekmez).
- Oynatıcı simgeleri: `python tools/make_icons.py` `assets/icons/*.png` dosyalarını çizer; bot bunları uygulama
  emojileri olarak yükler.

## Lisans

Kod [MIT](LICENSE) lisanslıdır. Inter yazı tipi [SIL Open Font License 1.1](assets/fonts/Inter-OFL.txt) lisanslıdır.
Simgeler Windows'tan Segoe Fluent Icons'tır.
