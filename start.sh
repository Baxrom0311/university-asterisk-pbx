#!/bin/bash
# ============================================
# UNIVERSITET PBX - ISHGA TUSHIRISH
# Mac va Linux uchun
# ============================================

GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}"
echo "  ╔══════════════════════════════════════╗"
echo "  ║   🎓 UNIVERSITET PBX TIZIMI         ║"
echo "  ║   Asterisk + Web Panel              ║"
echo "  ╚══════════════════════════════════════╝"
echo -e "${NC}"

cd "$(dirname "$0")"

# Docker tekshirish
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker o'rnatilmagan! Yuklab oling: https://docker.com${NC}"
    exit 1
fi

if ! docker info &> /dev/null; then
    echo -e "${RED}❌ Docker ishlamayapti! Docker Desktop ni ishga tushiring.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Docker ishlayapti${NC}"
echo ""

# Konteynerlarni ishga tushirish
echo "🚀 PBX tizimi ishga tushirilmoqda..."
docker-compose up -d --build

echo ""
echo -e "${GREEN}✅ Tizim tayyor!${NC}"
echo ""
echo "  📞 SIP Server:    127.0.0.1:5060"
echo "  🌐 Web Panel:     http://localhost:8080"
echo ""
echo "  Softphone sozlamalari:"
echo "    Username: 101"
echo "    Password: Rektorat2024!"
echo "    Domain:   127.0.0.1"
echo ""
echo -e "${BLUE}To'xtatish uchun: ./stop.sh${NC}"
