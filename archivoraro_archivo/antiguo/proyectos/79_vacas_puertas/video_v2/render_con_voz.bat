@echo off
REM 79 CON VOZ: render completo (los tiempos cambiaron con la voz) + montaje con la banda sonora
cd /d "%~dp0"
if exist frames rmdir /s /q frames
node render.js full 6
if errorlevel 1 goto fin
ffmpeg -y -framerate 30 -i frames/f%05d.png -i audio_final.m4a -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a copy -shortest -movflags +faststart 79_vacas_CON_VOZ.mp4
echo LISTO: 79_vacas_CON_VOZ.mp4
:fin
pause
