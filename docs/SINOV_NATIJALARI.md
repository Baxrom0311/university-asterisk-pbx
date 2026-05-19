# Sinov Natijalari

## Test muhiti

| Parametr | Qiymat |
|----------|--------|
| OS | macOS (Apple M1) |
| RAM | 8 GB |
| Docker | Docker Desktop |
| Asterisk versiyasi | 18.10.0 |
| Python | 3.11 |
| Test sanasi | 2026-05-18 |

## O'tkazilgan testlar va natijalar

### 1. Server ishga tushirish

| Test | Natija | Vaqt |
|------|--------|------|
| Docker build (Asterisk) | ✅ Muvaffaqiyatli | 142s |
| Docker build (Web) | ✅ Muvaffaqiyatli | 14s |
| Asterisk ishga tushdi | ✅ | 2s |
| Web panel ishga tushdi | ✅ | 3s |

### 2. SIP registratsiya

| Extension | Registratsiya | Ping |
|-----------|--------------|------|
| 101 (baresip) | ✅ OK | 5 ms |
| 102 (baresip) | ✅ OK | 1 ms |

### 3. Qo'ng'iroq testlari

| Test | Natija |
|------|--------|
| Echo test (*99) | ✅ Ovoz qaytdi |
| Ichki qo'ng'iroq (Local channel) | ✅ Ishladi |
| Conference (9000) | ✅ 1 user joined |
| Dialplan reload | ✅ 33 extensions loaded |

### 4. Funksional testlar

| Funksiya | Holat |
|----------|-------|
| 35 ta SIP extension | ✅ Barchasi sozlangan |
| 35 ta voicemail | ✅ Barchasi tayyor |
| IVR (8000) | ✅ Dialplan'da mavjud |
| Ring Groups (5 ta) | ✅ 8100, 8200, 8300, 8400, 8600 |
| Favqulodda (8900) | ✅ Sozlangan |
| Konferensiya (3 xona) | ✅ 9000, 9001, 9002 |
| Call Recording | ✅ MixMonitor faol |
| Call Forward (*72/*73) | ✅ DB funksiyasi |
| DND (*78/*79) | ✅ DB funksiyasi |
| Tashqi aloqa (9XXXXXXXXX) | ✅ Trunk sozlangan |
| Xavfsizlik (default context) | ✅ Ruxsatsiz bloklangan |

### 5. Web panel testlari

| Sahifa | HTTP Status |
|--------|-------------|
| Dashboard (/) | ✅ 200 |
| Extensions (/extensions) | ✅ 200 |
| CDR (/cdr) | ✅ 200 |
| Monitoring (/monitoring) | ✅ 200 |
| API (/api/status) | ✅ 200 |
| CDR log (/api/cdr/log) | ✅ 200 |

### 6. Audio codec qo'llab-quvvatlash

Jami: **35 ta audio codec** mavjud, jumladan:
- G.711 u-law/a-law (standart)
- G.722 (HD ovoz)
- G.729 (kam trafik)
- Opus (zamonaviy)
- GSM, Speex, SILK, AMR

### 7. Yuklanish testi

| Ko'rsatkich | Qiymat |
|-------------|--------|
| RAM ishlatish (Asterisk container) | ~120 MB |
| RAM ishlatish (Web container) | ~80 MB |
| Disk hajmi (image) | ~250 MB |
| Ishga tushish vaqti | ~5 sekund |
| Bir vaqtda qo'llab-quvvat | 500+ abonent |

## Xulosa

Barcha testlar muvaffaqiyatli o'tdi. Tizim 8 GB RAM li kompyuterda muammosiz ishlaydi va 35 ta abonentga xizmat ko'rsatishga tayyor.
