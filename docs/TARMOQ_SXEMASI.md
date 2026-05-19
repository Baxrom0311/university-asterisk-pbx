# Universitet Tarmoq Sxemasi

## Umumiy arxitektura

```
                        ┌─────────────────────┐
                        │   INTERNET (WAN)    │
                        └──────────┬──────────┘
                                   │
                        ┌──────────┴──────────┐
                        │   FIREWALL/ROUTER    │
                        │   192.168.1.1        │
                        └──────────┬──────────┘
                                   │
                 ┌─────────────────┼─────────────────┐
                 │                 │                  │
    ┌────────────┴───┐  ┌─────────┴────────┐  ┌─────┴──────────┐
    │  ASTERISK PBX  │  │  WEB SERVER      │  │  SWITCH (L3)   │
    │  192.168.1.10  │  │  192.168.1.11    │  │  192.168.1.2   │
    │  Port: 5060    │  │  Port: 8080      │  │                │
    └────────────────┘  └──────────────────┘  └───┬───┬───┬────┘
                                                  │   │   │
              ┌───────────────────────────────────┘   │   └──────────────┐
              │                                       │                  │
   ┌──────────┴──────────┐             ┌─────────────┴────┐   ┌────────┴────────┐
   │  VLAN 10 - REKTORAT │             │ VLAN 20 - IT FAK │   │ VLAN 30 - XIZMAT│
   │  192.168.10.0/24    │             │ 192.168.20.0/24  │   │ 192.168.30.0/24 │
   └──┬──┬──┬──┬──┬──┬──┘             └──┬──┬──┬──┬──┬──┘   └──┬──┬──┬──┬─────┘
      │  │  │  │  │  │                    │  │  │  │  │         │  │  │  │
     100 101 102 103 104                 200 201 202 203       500 501 502 503
```

## IP manzillar rejasi

| Tarmoq segmenti | VLAN | Subnet | Maqsad |
|-----------------|------|--------|--------|
| Boshqaruv | 1 | 192.168.1.0/24 | Serverlar, switch |
| Rektorat | 10 | 192.168.10.0/24 | Rektorat telefonlari (100-109) |
| Informatika fak. | 20 | 192.168.20.0/24 | IT fakultet (200-205) |
| Iqtisodiyot fak. | 21 | 192.168.21.0/24 | Iqtisod fakultet (300-303) |
| Filologiya fak. | 22 | 192.168.22.0/24 | Filologiya (400-402) |
| Umumiy xizmatlar | 30 | 192.168.30.0/24 | Kutubxona, oshxona (500-504) |
| Texnik xizmatlar | 40 | 192.168.40.0/24 | IT bo'lim (600-603) |
| TTJ | 50 | 192.168.50.0/24 | Turar joy (700-702) |

## Uskunalar ro'yxati

| Uskuna | Model (misol) | Soni | Vazifasi |
|--------|---------------|------|----------|
| PBX Server | Dell PowerEdge T40 | 1 | Asterisk ishlaydi |
| L3 Switch | Cisco Catalyst 2960 | 1 | VLAN, QoS |
| L2 Switch | TP-Link TL-SG108 | 7 | Har bir bino/qavat |
| IP Telefon | Yealink T31G | 35 | Ish stoli telefonlari |
| Router/Firewall | MikroTik RB750Gr3 | 1 | Internet, xavfsizlik |
| UPS | APC 1500VA | 2 | Uzluksiz elektr |

## QoS (Quality of Service) sozlamalari

VoIP trafik ustuvorligi:

| Trafik turi | DSCP | Prioritet | Bandwidth |
|-------------|------|-----------|-----------|
| SIP signaling | CS3 (24) | Yuqori | 100 kbps |
| RTP (ovoz) | EF (46) | Eng yuqori | 2 Mbps |
| Web/Email | BE (0) | Oddiy | Qolgan |

## Bitta qo'ng'iroq uchun kerakli bandwidth:

```
G.711 codec: 64 kbps + 40 kbps (IP/UDP/RTP header) = ~100 kbps
35 ta bir vaqtda qo'ng'iroq: 35 × 100 kbps = 3.5 Mbps
```

Universitet tarmog'i 100 Mbps bo'lsa — 3.5% band qiladi. Muammo bo'lmaydi.
