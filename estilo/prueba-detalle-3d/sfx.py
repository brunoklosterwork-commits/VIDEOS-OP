import sys; sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
p = Pista(11.0)
aire = archivo(S + 'air-woosh-quick.mp3', 0.45, agudos=5000)
p.fx(0.15, aire, 0.10)
p.fx(3.1, archivo(S + 'swoosh-slow.mp3', 1.4, agudos=6000), 0.35)     # la cámara entra
p.fx(3.6, archivo(S + 'liquid-bubble.mp3', 0.8, agudos=4500), 0.10)   # caen los granos
p.fx(5.2, archivo(S + 'sparkle-touch.mp3', 1.0, agudos=5500), 0.12)   # resalte
p.fx(7.2, archivo(S + 'switch-tap.mp3', 0.25, agudos=5000), 0.12)     # toque en "Seguir"
p.fx(8.9, archivo(S + 'swoosh-slow.mp3', 1.4, agudos=6000), 0.25)     # la cámara sale
p.fx(9.6, archivo(S + 'water-drop-cave.mp3', 0.5, agudos=4500), 0.12)
p.guardar('sfx.wav'); print('ok')
