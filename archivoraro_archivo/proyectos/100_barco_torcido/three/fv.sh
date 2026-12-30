#!/bin/bash
# bash fv.sh TALLER → sincroniza, genera fV.json y pasa caras100.py
W=$1; H=$(cd "$(dirname "$0")" && pwd); bash $H/sync.sh $W; cd $W; python3 video100.py frames > fV.json && python3 caras100.py fV.json
