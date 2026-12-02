"""SFX del 08 (verano). Bajos y espaciados; render.py además los agacha bajo la voz."""
import json, sys
sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
T = json.load(open('tiempos.json')); DUR = T[7][1] + 1.6; p = Pista(DUR)
M = dict(ventana=3.34, burletes=5.46, vidrio=9.34, revisa=12.57, duros=13.95, cambialos=15.3, persiana=16.86, cambias=19.58, frena=22.51, guarda=25.45)
p.fx(0.35, archivo(S + 'switch-click-quick.mp3', 0.3), 0.2)      # se prende el aire
p.fx(0.5, archivo(S + 'swoosh-slow.mp3', 1.6), 0.08)             # sale el aire
p.fx(M['ventana'] - 0.1, archivo(S + 'air-woosh-quick.mp3', 0.5), 0.1)
p.fx(M['burletes'] + 0.3, archivo(S + 'sweep-short.mp3', 0.6), 0.12)  # calor que entra
p.fx(M['vidrio'] + 0.5, archivo(S + 'pencil-write-short.mp3', 0.5), 0.15)  # rótulo
p.fx(M['revisa'], archivo(S + 'air-woosh-quick.mp3', 0.5), 0.12)  # corte
p.fx(M['duros'], archivo(S + 'hit-weak.mp3', 0.4), 0.15)
p.fx(M['cambialos'], archivo(S + 'paper-slide.mp3', 0.7), 0.2)   # sale el viejo, entra el nuevo
p.fx(M['cambialos'] + 0.7, archivo(S + 'sparkle-touch.mp3', 0.8), 0.15)
p.fx(M['persiana'], archivo(S + 'air-woosh-quick.mp3', 0.5), 0.1)
p.fx(M['persiana'] + 0.4, archivo(S + 'paper-page-turn.mp3', 1.4), 0.18)  # baja la persiana
p.fx(M['cambias'], archivo(S + 'air-woosh-quick.mp3', 0.5), 0.12)
p.fx(M['frena'] + 0.1, archivo(S + 'hit-weak.mp3', 0.4), 0.15)
p.fx(M['guarda'] + 0.25, archivo(S + 'switch-tap.mp3', 0.4), 0.2)
p.fx(M['guarda'] + 1.25, archivo(S + 'sparkle-touch.mp3', 1.2), 0.18)
p.guardar('sfx.wav', voz='voz.mp3'); print('-> sfx.wav', round(DUR, 2))
