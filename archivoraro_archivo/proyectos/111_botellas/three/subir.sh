#!/bin/bash
# subir.sh "mensaje" → guarda el 111 (y el contexto) en GitHub mezclando con lo que suba la otra sesión, SIN tocar los archivos de trabajo (una fusión normal escondía archivos del motor)
cd "$(dirname "$0")/../../../.." && git add --sparse -A archivoraro_archivo/proyectos/111_botellas archivoraro_archivo/CONTEXTO.md archivoraro_archivo/textos/publicar_111_botellas.txt .claude/skills/archivoraro 2>/dev/null
T='Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01YHrXZ4JCyqaEqF4jyyPkmK'
git diff --cached --quiet || git commit -qm "$1" -m "$T"
for k in 1 2 3 4; do git fetch -q origin claude/archivoraro-skill; C=$(git rev-parse HEAD); R=$(git rev-parse FETCH_HEAD)
 if ! git merge-base --is-ancestor $R $C; then A=$(git merge-tree --write-tree $C $R) || { echo "CHOQUE al mezclar: $A" | head -5; exit 1; }; C=$(git commit-tree $A -p $C -p $R -m "Mezcla con la otra sesión" -m "$T"); fi
 git push -q origin $C:refs/heads/claude/archivoraro-skill && { echo "SUBIDO $(git rev-parse --short $C)"; exit 0; }; sleep $((k*2)); done; echo NO_SUBIDO
