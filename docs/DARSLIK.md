# IP-Telefoniya — To'liq O'rganish Rejasi

## O'RGANISH JADVALI (7 kun)

| Kun | Mavzu | Vaqt |
|-----|-------|------|
| 1-kun | Tarmoq asoslari (IP, Port, UDP/TCP) | 2 soat |
| 2-kun | SIP protokoli | 2 soat |
| 3-kun | Asterisk asoslari | 2 soat |
| 4-kun | Dialplan yozish | 2 soat |
| 5-kun | Docker + amaliy o'rnatish | 2 soat |
| 6-kun | Zoiper bilan test | 1 soat |
| 7-kun | Web panel + diplom tayyorlash | 2 soat |

---

# 1-KUN: TARMOQ ASOSLARI

## Nima o'rganasiz:
- IP manzil nima
- Port nima
- UDP va TCP farqi
- NAT nima
- LAN va WAN

## Tushuntirish:

### IP manzil
Har bir qurilmaning "uy manzili". Masalan: `192.168.1.50`

```
192.168.1.50 — sizning kompyuter
192.168.1.1  — router
192.168.1.10 — Asterisk server
```

Bir xil tarmoqdagi qurilmalar bir-birini ko'radi (ping o'tadi).

### Port
IP manzil = uy manzili, Port = eshik raqami.

```
192.168.1.10:5060  — SIP xizmati (telefon)
192.168.1.10:8080  — Web panel
192.168.1.10:80    — Oddiy web sayt
```

Bitta kompyuterda 65535 ta port bor. Har bir dastur o'z portida ishlaydi.

### UDP va TCP
- **TCP** = xat yuborish (yetib bordi-bormaganini tekshiradi, sekin)
- **UDP** = radio (tez, lekin tekshirmaydi)

VoIP ovoz uchun **UDP** ishlatadi — chunki tezlik muhim. 1 ta paket yo'qolsa ham farq sezilmaydi.

### NAT
Router ichki IP ni tashqi IP ga aylantiradi:
```
Ichki: 192.168.1.50 → Router → Tashqi: 85.92.100.5
```
Shuning uchun Asterisk'da `nat=force_rport,comedia` yozamiz.

## Amaliyot:
```bash
# O'z IP manzilni ko'rish (Mac):
ifconfig | grep "inet "

# Ping tekshirish:
ping 192.168.1.1

# Port tekshirish:
nc -zv 127.0.0.1 5060
```

## Resurslar:
- 📺 YouTube: "Computer Networking in 100 Seconds" — Fireship
  https://www.youtube.com/watch?v=keeqnciDVOo
- 📺 YouTube: "IP Address explained" (uzbek tilida izlang: "IP manzil nima")
- 📖 Qisqa: https://www.cloudflare.com/learning/network-layer/what-is-a-packet/

---

# 2-KUN: SIP PROTOKOLI

## Nima o'rganasiz:
- SIP nima va nima uchun kerak
- SIP xabarlari (INVITE, BYE, REGISTER)
- SIP registratsiya jarayoni
- RTP — ovoz uzatish

## Tushuntirish:

### SIP = Signalizatsiya
Telefon qo'ng'iroqni BOSHLASH va TUGATISH uchun. Ovozni tashimaydi!

### SIP xabarlari:
```
REGISTER — "Men 100-raqamman, manzilim shu"
INVITE   — "200 ga qo'ng'iroq qilmoqchiman"
180      — "Jiringlayapti"
200 OK   — "Javob berdi"
ACK      — "Tushundim"
BYE      — "Tugataman"
CANCEL   — "Bekor qilaman"
```

### To'liq qo'ng'iroq jarayoni:
```
Rektor (100)              Asterisk              Dekan (200)
    |                        |                      |
    |--- INVITE 200 -------->|                      |
    |                        |--- INVITE ---------> |
    |                        |<-- 180 Ringing ------| (jiringlayapti)
    |<-- 180 Ringing --------|                      |
    |                        |<-- 200 OK -----------| (javob berdi)
    |<-- 200 OK -------------|                      |
    |--- ACK --------------->|                      |
    |                        |--- ACK ------------->|
    |                        |                      |
    |<=============== RTP (ovoz) ==================>|
    |                        |                      |
    |--- BYE --------------->|                      | (trubka qo'ydi)
    |                        |--- BYE ------------->|
    |                        |<-- 200 OK -----------|
    |<-- 200 OK -------------|                      |
```

### RTP = Ovoz
SIP qo'ng'iroqni o'rnatgandan keyin, ovoz RTP orqali ketadi:
- Port: 10000-10050 (UDP)
- Har 20ms da 1 paket
- 1 sekund = 50 paket

### Codec = ovoz siqish
| Codec | Trafik | Sifat |
|-------|--------|-------|
| G.711 ulaw | 100 kbps | Eng yaxshi |
| G.729 | 30 kbps | Yaxshi |
| GSM | 33 kbps | O'rtacha |

## Amaliyot:
```bash
# SIP paketni ko'rish (sipsak bilan):
sipsak -s sip:100@127.0.0.1:5060 -v

# Asterisk ichida SIP debug:
docker exec university-pbx asterisk -rx "sip set debug on"
docker exec university-pbx asterisk -rx "sip set debug off"
```

## Resurslar:
- 📺 YouTube: "SIP Protocol Explained" — PowerCert
  https://www.youtube.com/watch?v=1FxEHfMVb_4
- 📺 YouTube: "VoIP and SIP" — Sunny Classroom
  https://www.youtube.com/watch?v=SJaAg0K8UMI
- 📖 RFC 3261 (SIP standart): https://www.ietf.org/rfc/rfc3261.txt
- 📖 Qisqa tushuntirish: https://www.voip-info.org/sip/

---

# 3-KUN: ASTERISK ASOSLARI

## Nima o'rganasiz:
- Asterisk nima
- Asosiy konfiguratsiya fayllari
- sip.conf tuzilishi
- Asterisk CLI buyruqlari

## Tushuntirish:

### Asterisk = Dasturiy PBX
Ochiq kodli, bepul. 2004 yildan beri ishlatiladi. Dunyodagi eng mashhur IP-PBX.

### Asosiy fayllar:
```
/etc/asterisk/sip.conf         — Kim ulanishi mumkin (foydalanuvchilar)
/etc/asterisk/extensions.conf  — Nima bo'ladi (dialplan)
/etc/asterisk/voicemail.conf   — Ovozli pochta
```

### sip.conf tuzilishi:
```ini
[general]           ← Umumiy sozlamalar
context=default     ← Yangi ulanganlar qaysi dialplan'ga tushadi
allowguest=no       ← Mehmonlar kirolmaydi
disallow=all        ← Barcha codeclarni o'chir
allow=ulaw          ← Faqat G.711 yoq

[100]               ← Extension raqami (login)
type=friend         ← Qo'ng'iroq qilish VA qabul qilish mumkin
secret=Parol123!    ← Parol
host=dynamic        ← Istalgan IP dan ulanishi mumkin
context=university  ← Qaysi dialplan kontekstda ishlaydi
callerid="Rektor" <100>  ← Qo'ng'iroq qilganda ko'rinadigan ism
qualify=yes         ← Har 60s tekshiradi (tirikmi?)
```

### type turlari:
- `friend` — qo'ng'iroq qilish va qabul qilish (eng ko'p ishlatiladi)
- `peer` — faqat qo'ng'iroq qabul qilish (trunk uchun)
- `user` — faqat qo'ng'iroq qilish

### Asterisk CLI buyruqlari:
```bash
# Asterisk konsoliga kirish:
docker exec -it university-pbx asterisk -rvvv

# Foydali buyruqlar:
sip show peers              # Kim online/offline
sip show peer 100           # 100 haqida batafsil
core show channels          # Hozirgi qo'ng'iroqlar
core show calls             # Qancha qo'ng'iroq bo'ldi
dialplan show university    # Dialplan qoidalari
sip reload                  # sip.conf qayta yuklash
dialplan reload             # extensions.conf qayta yuklash
core restart now            # Asterisk qayta ishga tushirish
```

## Amaliyot:
```bash
# 1. Asterisk ichiga kiring:
docker exec -it university-pbx asterisk -rvvv

# 2. Peer'larni ko'ring:
sip show peers

# 3. 100-extension haqida:
sip show peer 100

# 4. Chiqish:
quit
```

## Resurslar:
- 📺 YouTube: "Asterisk PBX Tutorial" — The Linux Channel
  https://www.youtube.com/watch?v=S3Mj-YMm0Gs
- 📖 Asterisk Wiki (rasmiy): https://wiki.asterisk.org/wiki/display/AST/Home
- 📖 Asterisk: The Definitive Guide (kitob, bepul):
  https://www.asteriskdocs.org/
- 📖 VoIP-info Asterisk: https://www.voip-info.org/asterisk/

---

# 4-KUN: DIALPLAN YOZISH

## Nima o'rganasiz:
- extensions.conf tuzilishi
- Context, Extension, Priority
- Asosiy ilovalar (Dial, Voicemail, Playback)
- Pattern matching (_1XX, _9XXXXXXXXX)

## Tushuntirish:

### Dialplan = Asterisk'ning miyasi
"Qaysi raqam terlsa — nima qilish kerak"

### Tuzilishi:
```ini
[context_nomi]                          ← Kontekst (guruh)
exten => raqam,prioritet,ilova(argument) ← Qoida
```

### Misol:
```ini
[university]
exten => 200,1,Dial(SIP/200,30)    
; 200 terlsa → 1-qadam → SIP/200 ni 30 sek jiringlat

exten => 200,2,VoiceMail(200@default,u)
; Javob bermasa → 2-qadam → Voicemail

exten => 200,3,Hangup()
; 3-qadam → Trubkani qo'y
```

### `same => n` — qisqartma:
```ini
exten => 200,1,Dial(SIP/200,30)
 same => n,VoiceMail(200@default,u)   ; n = keyingi raqam (2)
 same => n,Hangup()                    ; n = keyingi (3)
```

### Pattern matching:
```ini
_1XX    — 100 dan 199 gacha (X = 0-9)
_2XX    — 200 dan 299 gacha
_9XXXXXXXXX — 9 bilan boshlanuvchi 10 xonali raqam
_[12]XX — 100-199 yoki 200-299
```

### Asosiy ilovalar:
| Ilova | Nima qiladi |
|-------|-------------|
| `Dial(SIP/200,30)` | 200 ni 30 sek jiringlat |
| `VoiceMail(200@default,u)` | Voicemail yoq |
| `Playback(hello)` | Audio fayl o'ynat |
| `Background(menu)` | Audio o'ynat + tugma kutadi |
| `Answer()` | Qo'ng'iroqqa javob ber |
| `Hangup()` | Trubkani qo'y |
| `Goto(context,exten,pri)` | Boshqa joyga o't |
| `GotoIf(shart?ha:yo'q)` | Shartli o'tish |
| `MixMonitor(fayl.wav)` | Yozib olishni boshlash |
| `ConfBridge(1)` | Konferensiyaga qo'shish |
| `Set(o'zgaruvchi=qiymat)` | O'zgaruvchi belgilash |
| `NoOp(matn)` | Log yozish (debug uchun) |

### IVR misol:
```ini
exten => 8000,1,Answer()
 same => n,Background(main-menu)     ; "1-rektorat, 2-dekanat..."
 same => n,WaitExten(5)              ; 5 sek tugma kutadi

exten => 1,1,Goto(university,100,1)  ; 1 bosilsa → Rektor
exten => 2,1,Goto(university,200,1)  ; 2 bosilsa → Dekan
```

## Amaliyot:
```bash
# Dialplan'ni ko'rish:
docker exec university-pbx asterisk -rx "dialplan show university"

# O'zgartirish qilsangiz:
# 1. config/extensions.conf faylni tahrirlang
# 2. Qayta yuklang:
docker exec university-pbx asterisk -rx "dialplan reload"
```

## Resurslar:
- 📖 Asterisk Dialplan: https://wiki.asterisk.org/wiki/display/AST/Dialplan
- 📖 Dialplan misollari: https://www.voip-info.org/asterisk-config-extensionsconf/
- 📺 YouTube: "Asterisk Dialplan Basics"
  https://www.youtube.com/watch?v=wH4thJHnfFo

---

# 5-KUN: DOCKER + AMALIY O'RNATISH

## Nima o'rganasiz:
- Docker nima va qanday ishlaydi
- Dockerfile va docker-compose
- Loyihani ishga tushirish
- Loglarni o'qish

## Tushuntirish:

### Docker = "Quti" ichida dastur
```
Dockerfile        — "Quti"ni qanday yasash kerak (retsept)
docker-compose    — Bir nechta "quti"ni birga ishga tushirish
Container         — Ishlab turgan "quti"
Image             — "Quti" shabloni
```

### Bizning docker-compose:
```yaml
services:
  asterisk:        ← 1-konteyner: telefon stantsiyasi
    ports: 5060    ← SIP port
    
  web:             ← 2-konteyner: admin panel
    ports: 8080    ← Web port
```

### Asosiy buyruqlar:
```bash
# Ishga tushirish (birinchi marta — build qiladi):
docker-compose up -d --build

# Holatni ko'rish:
docker ps

# Loglarni ko'rish:
docker logs university-pbx
docker logs university-pbx-web

# To'xtatish:
docker-compose down

# Qayta ishga tushirish:
docker-compose restart
```

## Amaliyot:
```bash
# 1. Loyiha papkasiga o'ting:
cd asterisk-pbx

# 2. Ishga tushiring:
docker-compose up -d --build

# 3. Tekshiring:
docker ps

# 4. Asterisk ishlayaptimi:
docker exec university-pbx asterisk -rx "core show version"

# 5. Web panel:
open http://localhost:8080
```

## Resurslar:
- 📺 YouTube: "Docker in 100 Seconds" — Fireship
  https://www.youtube.com/watch?v=Gjnup-PuquQ
- 📺 YouTube: "Docker Compose Tutorial"
  https://www.youtube.com/watch?v=HG6yIjZapSA
- 📖 Docker docs: https://docs.docker.com/get-started/

---

# 6-KUN: ZOIPER BILAN TEST

## Nima o'rganasiz:
- Softphone o'rnatish
- SIP account sozlash
- Qo'ng'iroq qilish va qabul qilish
- Barcha funksiyalarni test qilish

## Qadam-baqadam:

### 1. Zoiper yuklab olish:
- Mac/Windows: https://www.zoiper.com/en/voip-softphone/download/current
- Telefon: App Store / Google Play da "Zoiper" izlang

### 2. Account sozlash:
```
Username:  100
Password:  Rektor2024!
Domain:    127.0.0.1
Port:      5060 (default)
Transport: UDP
```

### 3. Test raqamlar:
| Tering | Nima bo'ladi |
|--------|-------------|
| *99 | Echo test — ovozingiz qaytadi |
| 200 | Dekan telefoni jiringlaydi |
| 8000 | IVR menyu eshitiladi |
| 9000 | Konferensiya xonasiga kirasiz |
| *97 | Voicemail tekshirish (PIN: 1234) |

### 4. Ikki telefon bilan test:
- Kompyuterda: Zoiper → 100 (Rektor)
- Telefonda: Zoiper → 200 (Dekan), Domain: kompyuter IP
- 100 dan 200 ga qo'ng'iroq qiling

### Kompyuter IP ni topish:
```bash
# Mac:
ifconfig en0 | grep "inet "
# Natija: inet 192.168.1.50 ...
# Telefonda Domain: 192.168.1.50
```

## Resurslar:
- 📖 Zoiper sozlash: https://www.zoiper.com/en/support/home
- 📺 YouTube: "Zoiper SIP softphone setup"

---

# 7-KUN: WEB PANEL + DIPLOM

## Nima o'rganasiz:
- Web panel qanday ishlaydi
- Extension qo'shish/o'chirish
- CDR ko'rish
- Monitoring
- Diplom uchun screenshot olish

## Web panel sahifalari:

| URL | Nima |
|-----|------|
| http://localhost:8080 | Dashboard — umumiy holat |
| http://localhost:8080/extensions | Foydalanuvchilar boshqaruvi |
| http://localhost:8080/cdr | Qo'ng'iroqlar tarixi |
| http://localhost:8080/monitoring | Server monitoring |

## Diplom uchun screenshot olish:
1. Dashboard — online foydalanuvchilar soni
2. Extensions — 35 ta extension jadvali
3. Monitoring — SIP peers, codecs
4. Zoiper — registratsiya holati
5. Zoiper — qo'ng'iroq jarayoni
6. Terminal — `sip show peers` natijasi

## Resurslar:
- 📖 Flask (web panel texnologiyasi): https://flask.palletsprojects.com/
- 📖 Jinja2 (HTML shablonlar): https://jinja.palletsprojects.com/

---

# QOSHIMCHA RESURSLAR

## Video kurslar (bepul):
1. 📺 "Asterisk Tutorial for Beginners" (ingliz):
   https://www.youtube.com/playlist?list=PLF1Z1p7gHEFGBBMcKOAqJPdYMkGz_Ij4m

2. 📺 "VoIP Fundamentals" — CBT Nuggets (ingliz):
   https://www.youtube.com/watch?v=ID0RiGbSfQ8

3. 📺 "IP telefoniya asoslari" (rus tilida):
   YouTube'da "Asterisk настройка с нуля" izlang

## Kitoblar:
1. 📖 "Asterisk: The Definitive Guide" — O'Reilly (bepul online)
   https://www.asteriskdocs.org/

2. 📖 "VoIP: Voice over Internet Protocol" — Uyless Black

## Veb saytlar:
1. https://wiki.asterisk.org — Rasmiy hujjat
2. https://www.voip-info.org — VoIP entsiklopediya
3. https://community.asterisk.org — Forum (savol berish)

## Asboblar:
1. **Wireshark** — SIP paketlarni ko'rish (tarmoq analizator)
   https://www.wireshark.org/
2. **sngrep** — SIP qo'ng'iroqlarni real-time ko'rish
3. **sipsak** — SIP test vositasi (allaqachon o'rnatilgan)
