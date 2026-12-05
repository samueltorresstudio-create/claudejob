@echo off
REM 79 CON VOZ: re-render SOLO del plano 5 (11,3-14,2 s, hueco negro sobre la pared) + montaje
cd /d "%~dp0"
set R0=340
set R1=427
node render.js full 6
if errorlevel 1 goto fin
set R0=
set R1=
ffmpeg -y -framerate 30 -i frames/f%05d.png -i audio_final.m4a -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a copy -shortest -movflags +faststart 79_vacas_CON_VOZ.mp4
echo LISTO: 79_vacas_CON_VOZ.mp4
:fin
pause
