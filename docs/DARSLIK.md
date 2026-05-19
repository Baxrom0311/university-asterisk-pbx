# IP-Telefoniya — Noldan Tushuntirish

## 1-DARS: Oddiy telefon qanday ishlaydi?

```
Siz gapirasiz → Mikrofon ovozni elektr signalga aylantiradi → 
Sim orqali ketadi → Boshqa telefon signalni ovozga aylantiradi → 
Suhbatdosh eshitadi
```

**Muammo:** Har bir telefon uchun alohida sim kerak. 35 ta telefon = 35 ta sim = qimmat.

---

## 2-DARS: IP-telefoniya nima?

Xuddi shu narsa, lekin sim o'rniga **Internet (tarmoq kabeli)** ishlatiladi.

```
Siz gapirasiz → Mikrofon ovozni raqamga aylantiradi (0 va 1 lar) →
Tarmoq kabeli orqali paketlarda ketadi → 
Boshqa telefon raqamni ovozga aylantiradi → Suhbatdosh eshitadi
```

**Afzalligi:** Bitta tarmoq kabeli = cheksiz telefon. Bepul.

---

## 3-DARS: Asterisk nima?

**Asterisk = Dasturiy telefon stantsiyasi (ATS)**

An'anaviy ATS — bu katta shkaf, ichida simlar. Asterisk — bu **dastur**, kompyuterda ishlaydi.

U nima qiladi:
- Kim kimga qo'ng'iroq qilmoqchi — yo'naltiradi
- Kim online, kim offline — biladi
- Javob bermasa — voicemail yoqadi
- Qo'ng'iroqni yozib oladi

---

## 4-DARS: SIP protokoli (eng muhim!)

**SIP = telefon qo'ng'iroqni BOSHLASH va TUGATISH uchun til**

Xuddi telefon raqam terganingizdek — SIP "salom, men qo'ng'iroq qilmoqchiman" deydi.

```
Siz 200 ni terdingiz:

Sizning telefon → Asterisk'ga: "INVITE — men 200 ga qo'ng'iroq qilmoqchiman"
Asterisk → 200 ga: "INVITE — sizga qo'ng'iroq bor"
200 telefon: "180 RINGING — jiringlayapman"
200 javob berdi: "200 OK — gaplashamiz"
Siz: "ACK — tushundim"

... suhbat ...

Siz trubkani qo'ydingiz: "BYE — xayr"
200: "200 OK — xayr"
```

**SIP faqat "kim kimga" ni hal qiladi. Ovozni TASHIMAYDI.**

---

## 5-DARS: RTP protokoli (ovoz)

**RTP = ovozni tashiydi**

SIP qo'ng'iroqni o'rnatgandan keyin, ovoz RTP orqali ketadi.

```
Sizning ovoz → har 20 millisekund → bitta paket → tarmoq orqali → suhbatdosh
```

Bir sekundda 50 ta paket ketadi. Shuning uchun ovoz uzluksiz eshitiladi.

---

## 6-DARS: Extension nima?

**Extension = ichki telefon raqami**

Xuddi ofisdagi "101", "102" kabi. Har bir xodimga bitta raqam beriladi.

Bizning tizimda:
- 100 = Rektor
- 200 = Dekan
- 600 = IT bo'lim

---

## 7-DARS: Dialplan nima?

**Dialplan = "qaysi raqamni terganda nima bo'ladi" qoidalari**

Masalan:
```
Agar 200 terlsa → 200-extension telefonini jiringlat
Agar 8000 terlsa → IVR menyuni o'ynat
Agar *97 terlsa → voicemail'ni och
Agar 8900 terlsa → FAVQULODDA — hammani chaqir
```

Bu Asterisk'ning "miyasi".

---

## 8-DARS: Docker nima?

**Docker = dasturni "qutiga" solib ishga tushirish**

Tasavvur qiling: siz dastur o'rnatmoqchisiz, lekin u 100 ta kutubxona talab qiladi. Docker bularning hammasini bitta "quti" (konteyner) ichiga soladi.

```
docker-compose up    ← bitta buyruq = hammasi ishlaydi
docker-compose down  ← bitta buyruq = hammasi to'xtaydi
```

Sizning kompyuteringizga hech narsa o'rnatilmaydi — hammasi konteyner ichida.

---

## 9-DARS: NAT nima? (router bilan bog'liq)

**NAT = routerning "tarjimon"ligi**

```
Sizning kompyuter IP: 192.168.1.50 (ichki — faqat uy ichida ko'rinadi)
Router tashqi IP: 85.92.100.5 (tashqi — internet ko'radi)
```

Router ichki IP ni tashqi IP ga "tarjima" qiladi. Shuning uchun biz `nat=force_rport,comedia` yozamiz — Asterisk'ga "NAT bor, ehtiyot bo'l" deymiz.

---

## 10-DARS: Codec nima?

**Codec = ovozni siqish usuli**

Xuddi MP3 musiqa faylni siqgandek — codec ovozni siqadi, kam trafik sarflaydi.

| Codec | Sifat | Trafik |
|-------|-------|--------|
| G.711 | Eng yaxshi (CD sifat) | 100 kbps |
| G.729 | Yaxshi | 30 kbps |
| GSM | O'rtacha | 33 kbps |

Biz G.711 ishlatamiz — tarmoq tez bo'lsa, eng yaxshi sifat.

---

## 11-DARS: Voicemail nima?

**Voicemail = ovozli pochta**

```
Siz 200 ga qo'ng'iroq qildingiz → Dekan javob bermadi (30 sek) →
"Signal berganingizdan keyin xabar qoldiring" →
Siz gapirdingiz → Yozildi →
Dekan *97 terib xabarni tinglaydi
```

---

## 12-DARS: IVR nima?

**IVR = "1 ni bosing — rektorat, 2 ni bosing — dekanat..."**

Bankka qo'ng'iroq qilganingizda eshitasiz — xuddi shu narsa. Bizda 8000 raqamda.

---

## 13-DARS: Ring Group nima?

**Ring Group = bir nechta telefon bir vaqtda jiringlaydi**

Masalan 8200 terlsa → 200, 201, 202, 203, 204 HAMMASI jiringlaydi. Kim birinchi ko'tarsa — u javob beradi.

---

## 14-DARS: CDR nima?

**CDR = Call Detail Record = qo'ng'iroqlar jurnali**

Har bir qo'ng'iroq yoziladi:
- Kim qo'ng'iroq qildi
- Kimga
- Qancha vaqt gaplashdi
- Javob berdimi yoki yo'qmi

---

## 15-DARS: Bizning tizim qanday ishlaydi (xulosa)

```
1. docker-compose up → Asterisk + Web panel ishga tushadi
2. Zoiper (softphone) → 127.0.0.1:5060 ga ulanadi
3. Username: 100, Password: Rektor2024! → Registratsiya
4. 200 ni terasiz → Asterisk dialplan tekshiradi → 200 jiringlaydi
5. Javob bersa → RTP ovoz oqimi boshlanadi
6. Javob bermasa → Voicemail yoqiladi
7. Hammasi CDR ga yoziladi
8. http://localhost:8080 → Web panelda ko'rasiz
```

**TAMOM. Siz endi IP-telefoniyani tushunasiz.**
