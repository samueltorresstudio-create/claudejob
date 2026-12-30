@echo off
REM 80 · El cañón curvo CON VOZ: render completo + montaje con la banda sonora (audio.wav ya mezclado con tu voz)
cd /d "%~dp0"
if exist frames rmdir /s /q frames
node render.js full 6
if errorlevel 1 goto fin
ffmpeg -y -framerate 30 -i frames/f%%05d.png -i audio.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart 80_canon_curvo_CON_VOZ.mp4
echo LISTO: 80_canon_curvo_CON_VOZ.mp4
:fin
pause
