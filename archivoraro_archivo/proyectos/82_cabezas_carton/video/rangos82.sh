#!/bin/bash
# re-render solo de los tramos que cambiaron
cd "$(dirname "$0")"
for R in "184 760" "838 912" "1268 1400" "1652 2079"; do
  set -- $R
  for w in 0 1 2 3; do TMPDIR=/dev/shm/tmp FORCE=1 node render82.js full 4 $w $1 $2 > rr_$w.log 2>&1 & done; wait
  echo "tramo $1-$2 hecho" >> rangos.log
done
echo FIN >> rangos.log
