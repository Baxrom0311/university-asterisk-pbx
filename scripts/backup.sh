#!/bin/bash
# ============================================
# UNIVERSITET PBX - BACKUP/RESTORE
# Cross-platform (Mac/Linux)
# ============================================

BACKUP_DIR="$(dirname "$0")/../backups"
CONFIG_DIR="$(dirname "$0")/../config"
DATA_DIR="$(dirname "$0")/../data"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p "$BACKUP_DIR"

case "$1" in
    backup)
        BACKUP_FILE="$BACKUP_DIR/pbx_backup_${TIMESTAMP}.tar.gz"
        echo "📦 Backup yaratilmoqda..."
        tar -czf "$BACKUP_FILE" \
            -C "$(dirname "$CONFIG_DIR")" \
            config/ data/ scripts/
        echo "✅ Backup tayyor: $BACKUP_FILE"
        echo "   Hajmi: $(du -h "$BACKUP_FILE" | cut -f1)"
        
        # Eski backuplarni o'chirish (7 kundan eski)
        find "$BACKUP_DIR" -name "*.tar.gz" -mtime +7 -delete
        ;;
    
    restore)
        if [ -z "$2" ]; then
            echo "Mavjud backuplar:"
            ls -la "$BACKUP_DIR"/*.tar.gz 2>/dev/null || echo "  Backup topilmadi"
            echo ""
            echo "Ishlatish: $0 restore <fayl_nomi>"
            exit 1
        fi
        
        echo "♻️  Tiklanmoqda: $2"
        tar -xzf "$2" -C "$(dirname "$CONFIG_DIR")"
        
        # Asterisk reload
        docker exec university-pbx asterisk -rx "core reload" 2>/dev/null
        echo "✅ Tiklandi va qayta yuklandi"
        ;;
    
    list)
        echo "📋 Mavjud backuplar:"
        ls -lh "$BACKUP_DIR"/*.tar.gz 2>/dev/null || echo "  Hech narsa yo'q"
        ;;
    
    *)
        echo "Universitet PBX Backup Tizimi"
        echo ""
        echo "Ishlatish:"
        echo "  $0 backup          - Yangi backup yaratish"
        echo "  $0 restore <fayl>  - Backupdan tiklash"
        echo "  $0 list            - Backuplar ro'yxati"
        ;;
esac
