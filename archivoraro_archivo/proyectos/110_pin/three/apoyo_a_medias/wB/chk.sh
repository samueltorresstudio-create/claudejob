cd /home/user/claudejob/archivoraro_archivo/proyectos/110_pin/three; W=/tmp/claude-0/s/876868602753/scratchpad/wB; python3 video110.py frames sub > $W/fV2.json || exit 1; python3 pistas110.py $W/fV2.json 2>&1 >/dev/null | python3 -c "
import sys,re
for l in sys.stdin:
    q=[x for x in re.findall(r'(\d+)-(\d+)\(',l) if 565<=int(x[0])<=1112]
    if q: print(re.split(r' \d',l)[0], ' '.join(f'{a}-{b}' for a,b in q))"; python3 /home/user/claudejob/.claude/skills/archivoraro/scripts/pruebas_escena.py $W/fV2.json 2>&1 | grep -v "^ *[4-9][0-9]\.\|^ *[0-9]\." | cut -c1-230
