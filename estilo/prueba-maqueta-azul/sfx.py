import sys; sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
p = Pista(5.0)
p.fx(0.0, archivo(S + 'bass-hit-short.mp3', 0.6), 0.3)            # hub aparece
p.fx(0.35, archivo(S + 'sparkle-touch.mp3', 0.7), 0.25)           # isotipo se enciende
p.fx(0.3, archivo(S + 'swoosh-slow.mp3', 1.2), 0.3)               # cámara abre
for i, tt in enumerate([1.05, 1.35, 1.55, 1.80]):
    p.fx(tt, archivo(S + 'switch-tap.mp3', 0.25), 0.32)           # islas llegan
for i, tt in enumerate([2.05, 2.35, 2.55, 2.80]):
    p.fx(tt, archivo(S + 'water-bubble.mp3', 0.3), 0.12)          # acentos se encienden
p.fx(2.7, archivo(S + 'air-woosh-quick.mp3', 0.5), 0.3)           # titular
p.fx(3.5, archivo(S + 'sparkle-touch.mp3', 0.7), 0.3)             # logo
p.guardar('sfx.wav'); print('ok')
