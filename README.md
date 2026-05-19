# Universitet IP-Telefoniya Tizimi (Asterisk PBX)

## Talablar
- Docker Desktop (Windows yoki Mac)
- Zoiper yoki Linphone (bepul softphone)

## Ishga tushirish

```bash
docker-compose up -d --build
```

## To'xtatish

```bash
docker-compose down
```

## Softphone sozlash (Zoiper)

1. Zoiper yuklab oling: https://www.zoiper.com/en/voip-softphone/download/current
2. Account qo'shing:
   - Username: `101` (yoki 102-108)
   - Password: `Rektorat2024!` (har bir extension uchun sip.conf da)
   - Domain/Host: `127.0.0.1` (yoki kompyuter IP manzili)

## Universitet bo'limlari

| Extension | Bo'lim | Parol |
|-----------|--------|-------|
| 101 | Rektorat | Rektorat2024! |
| 102 | Dekanat (IT fakultet) | Dekanat2024! |
| 103 | Kafedra mudiri | Kafedra2024! |
| 104 | O'quv bo'limi | Oquvbolim2024! |
| 105 | Kutubxona | Kutubxona2024! |
| 106 | IT bo'lim (texnik yordam) | ITbolim2024! |
| 107 | Qabul komissiyasi | Qabulkom2024! |
| 108 | Buxgalteriya | Buxgalter2024! |

## Maxsus raqamlar

| Raqam | Funksiya |
|-------|----------|
| 200 | IVR (ovozli menyu) |
| 300 | Ring Group - Dekanat |
| 301 | Ring Group - IT bo'lim |
| 400 | Konferensiya xonasi |
| 999 | Echo test (sinov) |
| *97 | Voicemail tekshirish |

## Test qilish

1. Zoiper'da 101 bilan kiring
2. Boshqa qurilmada 102 bilan kiring
3. 101 dan 102 ga qo'ng'iroq qiling
4. 999 ga qo'ng'iroq qiling (echo test)
