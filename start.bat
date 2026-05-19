@echo off
REM ============================================
REM UNIVERSITET PBX - ISHGA TUSHIRISH
REM Windows uchun
REM ============================================

echo.
echo   ╔══════════════════════════════════════╗
echo   ║   UNIVERSITET PBX TIZIMI            ║
echo   ║   Asterisk + Web Panel              ║
echo   ╚══════════════════════════════════════╝
echo.

cd /d "%~dp0"

REM Docker tekshirish
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker ishlamayapti! Docker Desktop ni ishga tushiring.
    pause
    exit /b 1
)

echo [OK] Docker ishlayapti
echo.

REM Konteynerlarni ishga tushirish
echo Tizim ishga tushirilmoqda...
docker-compose up -d --build

echo.
echo [OK] Tizim tayyor!
echo.
echo   SIP Server:    127.0.0.1:5060
echo   Web Panel:     http://localhost:8080
echo.
echo   Softphone sozlamalari:
echo     Username: 101
echo     Password: Rektorat2024!
echo     Domain:   127.0.0.1
echo.
echo To'xtatish uchun: stop.bat
pause
