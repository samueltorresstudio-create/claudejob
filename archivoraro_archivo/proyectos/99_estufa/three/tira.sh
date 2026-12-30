#!/bin/bash
# bash tira.sh TALLER ini fin hoja.jpg [paso=0.0667] [col=8] [ancho=245] → fotogramas seguidos
W=$1; L=$(python3 -c "
a,b,p=$2,$3,${5:-0.066667};n=int((b-a)/p+1e-6)+1;print(','.join('%.3f'%(a+i*p) for i in range(n)))"); bash $(dirname $0)/ver.sh $W "$L" $4 ${6:-8} ${7:-245} 2>&1 | grep -v "cara tapada\|TAPADOS\|^$"
