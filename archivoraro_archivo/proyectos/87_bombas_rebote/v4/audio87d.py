# audio87d.py salida.wav — sonido de v3/audio87.py con los tiempos del tramo 2 (clip87d): palanca, toque, salida y pez
import sys, os, runpy
_o = sys.argv[1]; H = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, H); sys.argv = ['x']
import clip87d as D
V = D.V; V.T_GIRO, V.T_PEZ, V.T_SUE, V.T_TOC, V.T_SAL = D.TGI, D.TPZ, D.TREL, D.TTOC, D.TSAL
sys.argv = ['audio87.py', _o]; runpy.run_path(H + '/../v3/audio87.py', run_name='__main__')
