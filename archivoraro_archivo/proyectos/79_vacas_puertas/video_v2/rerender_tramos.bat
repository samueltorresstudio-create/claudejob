@echo off
REM Re-render SOLO de los tramos corregidos del 79 v2 (no borra frames/). Ejecutar dentro de video_v2.
echo Plano 3 la burla en la nieve: fotogramas 192-286
set R0=192
set R1=287
node render.js full 6
echo Plano 4 el pueblo nevado: fotogramas 283-366
set R0=283
set R1=367
node render.js full 6
echo Plano 6 vaca aburrida: fotogramas 445-517
set R0=445
set R1=518
node render.js full 6
echo Plano 8 la calle: fotogramas 592-665
set R0=592
set R1=666
node render.js full 6
echo Plano 9 el vecino y el pienso: fotogramas 661-821
set R0=661
set R1=822
node render.js full 6
echo Plano 13 paso al plano 13: fotogramas 1010-1034
set R0=1010
set R1=1035
node render.js full 6
echo Plano 14 dia uno: fotogramas 1056-1135
set R0=1056
set R1=1136
node render.js full 6
echo Plano 15 risa: fotogramas 1131-1192
set R0=1131
set R1=1193
node render.js full 6
echo Plano 20 vaca estresada: fotogramas 1476-1547
set R0=1476
set R1=1548
node render.js full 6
echo Plano 22 la hierba de mentira: fotogramas 1596-1704
set R0=1596
set R1=1705
node render.js full 6
echo Plano 25 establo largo: fotogramas 1850-1915
set R0=1850
set R1=1916
node render.js full 6
set R0=
set R1=
ffmpeg -y -framerate 30 -i frames/f%%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart 79_vacas_v2_SIN_AUDIO.mp4
echo LISTO
