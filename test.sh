#!/bin/bash
# ============================================
# UNIVERSITET PBX - TEST SKRIPTI
# Windows (Git Bash) va Mac uchun ishlaydi
# ============================================

echo "=========================================="
echo " UNIVERSITET PBX - SINOV NATIJALARI"
echo "=========================================="
echo ""
echo "Sana: $(date)"
echo ""

# 1. Container holati
echo "--- 1. Docker Container Holati ---"
docker ps --filter name=university-pbx --format "Status: {{.Status}}, Ports: {{.Ports}}"
echo ""

# 2. Asterisk versiyasi
echo "--- 2. Asterisk Versiyasi ---"
docker exec university-pbx asterisk -rx "core show version"
echo ""

# 3. SIP Extensionlar
echo "--- 3. Ro'yxatga olingan SIP Extensionlar ---"
docker exec university-pbx asterisk -rx "sip show peers"
echo ""

# 4. Dialplan
echo "--- 4. Dialplan (University kontekst) ---"
docker exec university-pbx asterisk -rx "dialplan show university" | grep "=>"
echo ""

# 5. Voicemail
echo "--- 5. Voicemail sozlamalari ---"
docker exec university-pbx asterisk -rx "voicemail show users"
echo ""

# 6. Codec sozlamalari
echo "--- 6. Qo'llab-quvvatlanadigan Codeclar ---"
docker exec university-pbx asterisk -rx "core show codecs audio"
echo ""

# 7. Ichki qo'ng'iroq testi
echo "--- 7. Ichki qo'ng'iroq testi (Echo) ---"
docker exec university-pbx asterisk -rx "channel originate Local/999@university application Wait 2"
sleep 3
CALLS=$(docker exec university-pbx asterisk -rx "core show calls" | grep "processed")
echo "Natija: $CALLS"
echo ""

echo "=========================================="
echo " SINOV YAKUNLANDI"
echo "=========================================="
