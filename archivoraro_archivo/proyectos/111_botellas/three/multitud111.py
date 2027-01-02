# multitud111.py multitud110.js soldados111.js salida.js → coge las PIEZAS de la multitud del 110 (cuerpos, pelos, prendas, «grupo») y les pone la lista de soldados del 111
import sys, re
s = open(sys.argv[1]).read(); q = open(sys.argv[2]).read()
i = s.index('  const LISTA = {'); j = s.index('  window.HINCHAS110 = Object.keys(LISTA);')
open(sys.argv[3], 'w').write(s[:i] + q + '\n' + s[j:])
