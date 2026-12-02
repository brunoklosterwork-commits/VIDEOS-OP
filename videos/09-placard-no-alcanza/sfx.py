"""SFX del 09 (placard). Bajos; render.py además los agacha bajo la voz."""
import json, sys
sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
T = json.load(open('tiempos.json')); DUR = T[7][1] + 1.2; p = Pista(DUR)
M = dict(espacio=2.74, pensado=4.6, camisas=6.66, abajo=9.47, zapatos=11.35, maleteros=13.32, cajones=16.96, op=20.86, guarda=26.94)
tap = archivo(S + 'switch-tap.mp3', 0.3)
p.fx(0.3, archivo(S + 'paper-slide.mp3', 0.6), 0.15)              # se corren las puertas
for i in range(5): p.fx(0.85 + i * 0.13, archivo(S + 'hit-weak.mp3', 0.3), 0.1 - i * 0.012)  # se cae la ropa
p.fx(M['espacio'] + 0.6, archivo(S + 'swoosh-slow.mp3', 1.2), 0.1)   # la ropa se va
p.fx(M['pensado'], archivo(S + 'pen-write-paper.mp3', 1.2), 0.12)   # plano del interior
for i in range(4): p.fx(M['camisas'] + 0.5 + i * 0.27, tap, 0.1)   # camisas
p.fx(M['abajo'], archivo(S + 'lock-quick.mp3', 0.4), 0.12)          # barral
for i in range(3): p.fx(M['zapatos'] + 0.3 + i * 0.16, tap, 0.1)
p.fx(M['maleteros'] + 0.5, archivo(S + 'paper-slide.mp3', 0.6), 0.14)
for i in range(3): p.fx(M['cajones'] + 0.5 + i * 0.25, archivo(S + 'sweep-short.mp3', 0.4), 0.1)
p.fx(M['op'] + 0.4, archivo(S + 'switch-click-quick.mp3', 0.3), 0.2)  # se prende el LED
p.fx(M['op'] + 0.5, archivo(S + 'sparkle-touch.mp3', 1.0), 0.12)
p.fx(M['op'] + 1.0, archivo(S + 'marker-pen-line.mp3', 0.8), 0.12)  # cotas
p.fx(M['guarda'] + 0.25, archivo(S + 'switch-tap.mp3', 0.4), 0.2)
p.fx(M['guarda'] + 1.25, archivo(S + 'sparkle-touch.mp3', 1.2), 0.18)
p.guardar('sfx.wav', voz='voz.mp3'); print('-> sfx.wav', round(DUR, 2))
