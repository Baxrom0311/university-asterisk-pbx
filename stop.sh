#!/bin/bash
cd "$(dirname "$0")"
echo "🛑 PBX tizimi to'xtatilmoqda..."
docker-compose down
echo "✅ To'xtatildi."
