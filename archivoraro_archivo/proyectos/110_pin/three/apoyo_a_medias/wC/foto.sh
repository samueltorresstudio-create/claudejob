# bash foto.sh nombre "f0-f1/paso,…" → cola
cd $(dirname $0); python3 video110.py rango "$2" sub > cola/_$1.tmp && mv cola/_$1.tmp cola/$1.json
