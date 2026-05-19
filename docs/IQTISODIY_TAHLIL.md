# Iqtisodiy Samaradorlik Tahlili

## An'anaviy telefoniya vs IP-telefoniya xarajatlari

### Variant 1: An'anaviy ATS (analog)

| Xarajat turi | Narx (so'm) |
|-------------|-------------|
| Mini-ATS apparati (35 port) | 25,000,000 |
| Telefon apparatlari (35 dona × 500,000) | 17,500,000 |
| Kabel tortish (35 liniya) | 10,000,000 |
| O'rnatish ishlari | 5,000,000 |
| **JAMI boshlang'ich** | **57,500,000** |
| Oylik texnik xizmat | 2,000,000 |
| Oylik telefon to'lovi (operator) | 3,000,000 |
| **Yillik ekspluatatsiya** | **60,000,000** |

### Variant 2: Asterisk IP-telefoniya (bizning tizim)

| Xarajat turi | Narx (so'm) |
|-------------|-------------|
| Server (Dell PowerEdge T40) | 8,000,000 |
| L3 Switch (Cisco 2960) | 5,000,000 |
| IP telefonlar (35 × 800,000) | 28,000,000 |
| Tarmoq kabeli (mavjud LAN) | 0 |
| O'rnatish va sozlash | 3,000,000 |
| **JAMI boshlang'ich** | **44,000,000** |
| Oylik texnik xizmat | 500,000 |
| Oylik internet (mavjud) | 0 |
| **Yillik ekspluatatsiya** | **6,000,000** |

### Taqqoslash

| Ko'rsatkich | An'anaviy | IP-telefoniya | Farq |
|-------------|-----------|---------------|------|
| Boshlang'ich xarajat | 57.5 mln | 44 mln | **-23%** |
| Yillik xarajat | 60 mln | 6 mln | **-90%** |
| 3 yillik umumiy | 237.5 mln | 62 mln | **-74%** |
| Kengaytirish narxi (1 abonent) | 1.5 mln | 800,000 | **-47%** |

### Qo'shimcha tejash:

- Shaharlararo qo'ng'iroqlar: **BEPUL** (SIP trunk orqali)
- Filiallar arasi aloqa: **BEPUL** (VPN orqali)
- Konferensiya xonasi: **BEPUL** (qo'shimcha uskuna kerak emas)
- Voicemail: **BEPUL** (avtosekretar o'rniga)

### O'zini qoplash muddati:

```
Tejash = 60,000,000 - 6,000,000 = 54,000,000 so'm/yil
Qo'shimcha investitsiya = 0 (arzonroq)
O'zini qoplash = DARHOL (birinchi yildan foyda)
```

## Xulosa

IP-telefoniya tizimi 3 yil ichida **175.5 million so'm** tejaydi. Bundan tashqari, tizim cheksiz kengaytirilishi mumkin — yangi extension qo'shish 5 daqiqa vaqt oladi va qo'shimcha uskuna talab qilmaydi (softphone ishlatilsa).
