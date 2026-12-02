"""SFX del 07 (noche en corte). Pocos y bajos: nada fuerte al principio para no tapar la voz."""
import json, sys
sys.path.insert(0, '../../motor')
from sonidos import *
S = '../../sonidos/'
T = json.load(open('tiempos.json')); E = lambda i: T[i][1]
M = dict(rompiendo=2.54, aire=3.96, cocinas=6.44, banas=7.35, dormis=8.05, vapor=8.78, toca=10.61, vaso=13.2,
         solucion=15.27, ventila=16.37, cambias=18.34, doble=19.58, tibio=21.2, casiNo=23.26, guarda=24.91)
DUR = E(7) + 1.6; p = Pista(DUR)
gota = archivo(S + 'water-drop-cave.mp3', 0.45)
burbuja = archivo(S + 'liquid-bubble.mp3', 0.6)
aire = archivo(S + 'swoosh-slow.mp3', 1.8)
click = archivo(S + 'switch-click-quick.mp3', 0.3)
traba = archivo(S + 'switch-tap.mp3', 0.4)
brillo = archivo(S + 'sparkle-touch.mp3', 1.2)
corte = archivo(S + 'air-woosh-quick.mp3', 0.5)
# gancho: gotas muy suaves (la voz manda)
for i, tt in enumerate([0.6, 1.3, 2.25]): p.fx(tt, gota, 0.16 - i * 0.03)
p.fx(M['rompiendo'] + 0.1, aire, 0.1)                       # la cámara se abre
for tt in (4.5, M['cocinas'] - 0.1, M['banas'] - 0.1, M['dormis'] - 0.1): p.fx(tt, click, 0.22)  # luces
p.fx(M['cocinas'] + 0.2, burbuja, 0.15)                     # olla
p.fx(M['vapor'], aire, 0.12)                                # el vapor viaja
for i in range(3): p.fx(M['toca'] + 1.0 + i * 0.3, gota, 0.18 - i * 0.03)
p.fx(M['vaso'], corte, 0.15); p.fx(M['vaso'] + 0.3, burbuja, 0.15)
p.fx(M['solucion'], corte, 0.12)
p.fx(M['ventila'], traba, 0.25); p.fx(M['ventila'] + 0.3, aire, 0.15)
p.fx(M['doble'], corte, 0.15)
p.fx(M['tibio'] + 0.1, brillo, 0.12)
p.fx(M['guarda'] + 0.25, traba, 0.2)                        # marcador
p.fx(M['guarda'] + 1.25, brillo, 0.2)                       # corazón
p.guardar('sfx.wav', voz='voz.mp3'); print('-> sfx.wav', round(DUR, 2))
