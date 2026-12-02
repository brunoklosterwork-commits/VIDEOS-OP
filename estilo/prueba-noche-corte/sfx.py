import sys; sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
p = Pista(5.0)
p.fx(0.05, archivo(S + 'air-woosh-quick.mp3', 0.8), 0.18)        # frío de afuera
p.fx(0.55, archivo(S + 'switch-click-quick.mp3', 0.3), 0.55)     # se prende la lámpara
p.fx(0.6, archivo(S + 'bass-hit-short.mp3', 0.6), 0.2)
p.fx(1.2, archivo(S + 'swoosh-slow.mp3', 1.4), 0.25)             # cámara se acerca
p.fx(2.05, archivo(S + 'sparkle-touch.mp3', 0.6), 0.2)           # vidrio brilla
p.fx(2.4, archivo(S + 'pen-write-paper.mp3', 0.6), 0.3)          # cota
p.fx(3.0, archivo(S + 'switch-tap.mp3', 0.25), 0.3)              # titular
p.fx(3.25, archivo(S + 'switch-tap.mp3', 0.25), 0.3)
p.fx(3.6, archivo(S + 'hit-weak.mp3', 0.5), 0.3)                 # logo
p.guardar('sfx.wav'); print('ok')
