# Universitet IP-Telefoniya Tizimi — To'liq Hujjat

## 1. Tizim nima qiladi?

Bu tizim universitetdagi barcha bo'limlar (rektorat, fakultetlar, kafedralar, kutubxona, TTJ va h.k.) o'rtasida **bepul ichki telefon aloqasi** o'rnatadi. An'anaviy telefon liniyalari o'rniga **Internet (LAN tarmoq)** orqali ishlaydi.

**Oddiy qilib aytganda:** Universitet xodimlari kompyuter yoki IP-telefon orqali bir-biriga qo'ng'iroq qiladi, hech qanday telefon operatoriga pul to'lamaydi.

---

## 2. Tizim komponentlari

### 2.1 Asterisk PBX (Telefon stantsiyasi)

**Nima?** Ochiq kodli dasturiy telefon stantsiyasi. Xuddi universitetdagi eski telefon ATS apparati kabi ishlaydi, lekin bu — dastur.

**Nima qiladi:**
- Qo'ng'iroqlarni yo'naltiradi (101 → 200 ga qo'ng'iroq)
- Foydalanuvchilarni ro'yxatga oladi (kim online, kim offline)
- Ovozli pochta saqlaydi (javob bermasa xabar qoldirish)
- Qo'ng'iroqlarni yozib oladi
- IVR (ovozli menyu) ishlatadi

**Qayerda ishlaydi:** Docker konteyner ichida, port 5060 (SIP protokoli)

### 2.2 Web Admin Panel

**Nima?** Brauzerdan boshqarish paneli (http://localhost:8080)

**Nima qiladi:**
- Extension (foydalanuvchi) qo'shish/o'chirish
- Qo'ng'iroqlar tarixini ko'rish (CDR)
- Server holatini monitoring qilish
- Online/offline foydalanuvchilarni ko'rish

**Texnologiya:** Python Flask, SQLite database

### 2.3 Softphone (Zoiper/Linphone)

**Nima?** Kompyuter yoki telefonga o'rnatiladigan dastur — virtual telefon.

**Nima qiladi:** Asterisk serverga ulanadi va qo'ng'iroq qilish/qabul qilish imkonini beradi.

### 2.4 Docker

**Nima?** Konteynerlashtirish platformasi — dasturlarni izolyatsiyalangan muhitda ishga tushiradi.

**Nima uchun kerak:** Bitta buyruq bilan hammasi ishga tushadi, Windows'da ham Mac'da ham bir xil ishlaydi.

---

## 3. Konfiguratsiya fayllari tushuntirishi

### 3.1 `config/sip.conf` — Foydalanuvchilar ro'yxati

Bu fayl Asterisk'ga "kim ulanishi mumkin" deb aytadi.

```ini
[100]                    ; Extension raqami
type=friend              ; Qo'ng'iroq qilish va qabul qilish mumkin
secret=Rektor2024!       ; Parol (autentifikatsiya uchun)
host=dynamic             ; Istalgan IP dan ulanishi mumkin
context=university       ; Qaysi dialplan kontekstda ishlaydi
callerid="Rektor" <100>  ; Qo'ng'iroq qilganda ko'rinadigan ism
mailbox=100@default      ; Voicemail qutisi
qualify=yes              ; Har 60 sekundda "tirikmi?" tekshiradi
nat=force_rport,comedia  ; NAT orqasida ishlash uchun
```

**Raqamlash rejasi:**
- 1XX = Rektorat (100-109)
- 2XX = Informatika fakulteti (200-205)
- 3XX = Iqtisodiyot fakulteti (300-303)
- 4XX = Filologiya fakulteti (400-402)
- 5XX = Umumiy xizmatlar (500-504)
- 6XX = Texnik xizmatlar (600-603)
- 7XX = Talabalar turar joyi (700-702)

### 3.2 `config/extensions.conf` — Dialplan (qo'ng'iroq marshrutlash)

Bu fayl "qaysi raqamni terganda nima bo'ladi" ni belgilaydi. Asterisk'ning miyasi.

```ini
; Kimdir 1XX, 2XX, ... 7XX raqamni tersa:
exten => _1XX,1,NoOp(Qo'ng'iroq: ${CALLERID(num)} -> ${EXTEN})
 same => n,MixMonitor(...)        ; Qo'ng'iroqni yozib olish boshlaydi
 same => n,Dial(SIP/${EXTEN},30)  ; 30 sekund jiringlaydi
 same => n,VoiceMail(...)         ; Javob bermasa → voicemail
```

**Maxsus raqamlar:**
| Raqam | Nima bo'ladi |
|-------|-------------|
| 8000 | IVR menyu — "1 ni bosing rektorat, 2 ni bosing informatika..." |
| 8100 | Rektorat guruhi — 100, 101, 102 hammasi jiringlaydi |
| 8200 | Informatika fakulteti guruhi |
| 8900 | FAVQULODDA — qorovul + rektor + IT bir vaqtda |
| 9000 | Konferensiya xonasi — bir nechta kishi suhbatlashadi |
| *72 | Call Forward yoqish (qo'ng'iroqni boshqa raqamga yo'naltirish) |
| *78 | "Bezovta qilmang" rejimi |
| *97 | O'z voicemail'ingizni tinglash |
| *99 | Echo test — ovozingiz qaytadi |

### 3.3 `config/voicemail.conf` — Ovozli pochta

```ini
[default]
100 => 1234,Rektor,rektor@university.uz
; 100 = extension raqami
; 1234 = PIN kod (voicemail ochish uchun)
; Rektor = ism
; email = xabar kelganda email yuboradi
```

**Qanday ishlaydi:**
1. Siz 200 ga qo'ng'iroq qilasiz
2. Dekan javob bermaydi (30 sekund)
3. "Ovozli xabar qoldiring" deyiladi
4. Siz xabar qoldirasiz
5. Dekan *97 terib xabarni tinglaydi

### 3.4 `docker-compose.yml` — Konteynerlar

```yaml
services:
  asterisk:          # Telefon stantsiyasi
    ports: 5060      # SIP protokoli porti
    
  web:               # Admin panel
    ports: 8080      # Brauzerdan kirish
```

Bitta `docker-compose up -d` buyrug'i ikkalasini ham ishga tushiradi.

---

## 4. Qo'ng'iroq jarayoni (qadam-baqadam)

### Oddiy qo'ng'iroq: Rektor (100) → Dekan (200)

```
Qadam 1: Rektor Zoiper'da 200 ni teradi
         ↓
Qadam 2: Zoiper SIP INVITE xabarini Asterisk'ga yuboradi (UDP port 5060)
         ↓
Qadam 3: Asterisk extensions.conf ni tekshiradi:
         "_2XX" → university kontekst → Dial(SIP/200)
         ↓
Qadam 4: Asterisk Dekan'ning telefoniga SIP INVITE yuboradi
         ↓
Qadam 5: Dekan telefoni jiringlaydi (180 Ringing)
         ↓
Qadam 6: Dekan javob beradi (200 OK)
         ↓
Qadam 7: RTP oqimi boshlanadi (ovoz UDP port 10000-10050)
         ↓
Qadam 8: MixMonitor qo'ng'iroqni .wav faylga yozadi
         ↓
Qadam 9: Biri trubkani qo'yadi (BYE)
         ↓
Qadam 10: CDR bazaga yoziladi (kim, kimga, qancha vaqt)
```

### IVR (ovozli menyu): Tashqi qo'ng'iroq → 8000

```
Qadam 1: Qo'ng'iroqchi 8000 ni teradi
         ↓
Qadam 2: Asterisk javob beradi (Answer)
         ↓
Qadam 3: Audio fayl ijro etiladi:
         "1 ni bosing — Rektorat
          2 ni bosing — Informatika fakulteti
          3 ni bosing — Iqtisodiyot fakulteti..."
         ↓
Qadam 4: Qo'ng'iroqchi 2 ni bosadi
         ↓
Qadam 5: Asterisk → Goto(university,200,1)
         → Dekan telefoniga yo'naltiriladi
```

---

## 5. Protokollar

### SIP (Session Initiation Protocol) — Port 5060

**Vazifasi:** Qo'ng'iroqni BOSHLASH va TUGATISH (signalizatsiya)

```
INVITE  → "Salom, men qo'ng'iroq qilmoqchiman"
100 Trying → "Kutib turing..."
180 Ringing → "Jiringlayapti..."
200 OK → "Javob berdi!"
ACK → "Tushundim, gaplashamiz"
BYE → "Xayr, tugatdim"
```

SIP faqat "kim kimga qo'ng'iroq qilmoqchi" ni hal qiladi. Ovozni TASHIMAYDI.

### RTP (Real-time Transport Protocol) — Port 10000-10050

**Vazifasi:** OVOZNI uzatish (media oqimi)

SIP qo'ng'iroqni o'rnatgandan keyin, ovoz RTP orqali to'g'ridan-to'g'ri uzatiladi. Har 20ms da bitta ovoz paketi yuboriladi.

### Codec (kodek)

**Vazifasi:** Ovozni siqish/ochish

| Codec | Bandwidth | Sifat |
|-------|-----------|-------|
| G.711 (ulaw/alaw) | 64 kbps | Eng yaxshi |
| G.729 | 8 kbps | Yaxshi (kam trafik) |
| GSM | 13 kbps | O'rtacha |

Bizning tizimda: `ulaw`, `alaw`, `gsm` yoqilgan.

---

## 6. Xavfsizlik

| Himoya | Qanday ishlaydi |
|--------|----------------|
| Kuchli parollar | Har bir extension uchun 12+ belgili parol |
| Context isolation | `[default]` kontekst barcha ruxsatsiz qo'ng'iroqlarni bloklaydi |
| `allowguest=no` | Ro'yxatdan o'tmagan qurilmalar ulanolmaydi |
| `qualify=yes` | Har 60s da qurilma tirikligini tekshiradi |
| NAT sozlama | `force_rport,comedia` — NAT orqasida xavfsiz ishlash |

---

## 7. Ishga tushirish

### Mac/Linux:
```bash
cd asterisk-pbx
./start.sh
```

### Windows:
```
asterisk-pbx papkaga kiring
start.bat ni ikki marta bosing
```

### To'xtatish:
```bash
./stop.sh    # Mac
stop.bat     # Windows
```

---

## 8. Softphone sozlash (Zoiper)

1. Yuklab oling: https://www.zoiper.com/en/voip-softphone/download/current
2. O'rnating va oching
3. "Create Account" bosing
4. Kiriting:
   - **Username:** `100`
   - **Password:** `Rektor2024!`
   - **Domain:** `127.0.0.1`
5. Transport: UDP
6. "Register" bosing
7. Status: **Registered** bo'lsa — tayyor!

### Test:
- `*99` tering → ovozingiz qaytadi
- `200` tering → Dekan telefoni jiringlaydi
- `8000` tering → IVR menyu

---

## 9. Loyiha fayllari

```
asterisk-pbx/
├── docker-compose.yml      ← 2 konteyner ishga tushiradi
├── Dockerfile              ← Asterisk image yaratadi
├── start.sh / start.bat    ← Bir tugma bilan ishga tushirish
├── stop.sh / stop.bat      ← To'xtatish
├── test.sh                 ← Avtomatik test
├── README.md               ← Qisqa yo'riqnoma
├── config/
│   ├── sip.conf            ← 35 ta foydalanuvchi (extension)
│   ├── extensions.conf     ← Dialplan (33 ta qoida)
│   └── voicemail.conf      ← 35 ta ovozli pochta
├── web/
│   ├── app.py              ← Admin panel (Flask)
│   ├── Dockerfile          ← Web konteyner
│   ├── requirements.txt    ← Python kutubxonalar
│   └── templates/
│       ├── dashboard.html  ← Bosh sahifa
│       ├── extensions.html ← Foydalanuvchilar jadvali
│       ├── cdr.html        ← Qo'ng'iroqlar jurnali
│       └── monitoring.html ← Server holati
├── data/                   ← SQLite database
└── recordings/             ← Qo'ng'iroq yozuvlari (.wav)
```
