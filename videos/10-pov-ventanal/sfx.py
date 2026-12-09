"""SFX del 10 (sin voz; en Instagram se suma un audio de tendencia). Muy sutiles: solo acompañan."""
import sys; sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
p = Pista(9.0)
aire = archivo(S + 'air-woosh-quick.mp3', 0.45, agudos=5000)
p.fx(0.2, aire, 0.10)                                                   # entra el texto
p.fx(1.95, aire, 0.07)
p.fx(3.25, archivo(S + 'swoosh-slow.mp3', 1.4, agudos=6000), 0.55)       # barrido (el único protagonista)
p.fx(4.05, archivo(S + 'sparkle-touch.mp3', 1.2, agudos=5500), 0.10)     # se enciende el ambiente
p.fx(4.95, aire, 0.07)
p.fx(6.0, archivo(S + 'water-drop-cave.mp3', 0.5, agudos=4500), 0.14)    # aparece el botón
p.guardar('sfx.wav'); print('ok')
