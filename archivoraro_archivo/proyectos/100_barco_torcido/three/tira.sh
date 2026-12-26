#!/bin/bash
# bash tira.sh TALLER hoja.jpg columnas f0-f1/paso [f0-f1/paso …] → tiras de fotogramas seguidos
W=$1; O=$2; C=$3; shift 3; L=$(python3 -c "
import sys
print(','.join(str(round(q/30+.001,3)) for a in sys.argv[1:] for r,p in [a.split('/')] for x,y in [map(int,r.split('-'))] for q in range(x,y+1,int(p))))" "$@"); SC=${SC:-216} bash $(dirname $0)/ver.sh $W "$L" $O $C
