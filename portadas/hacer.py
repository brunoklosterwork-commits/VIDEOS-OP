"""Portadas formales de los reels (1080x1920, foto completa, texto dentro del recorte 4:5 del feed).

Uso: python3 hacer.py   (toma los cuadros limpios de cuadros/<carpeta>.jpg, renderizados sin subtítulos
desde videos/<carpeta>/portada.html con motor/render.py stills)
"""
from PIL import Image, ImageDraw, ImageFont, ImageStat

INTER = '/usr/share/fonts/opentype/inter/InterDisplay-{}.otf'
def f(peso, tam): return ImageFont.truetype(INTER.format(peso), tam)

P = [  # carpeta, número, título (líneas), rubro
    ('01-medida-especial', '01', ['Puertas placa', 'a medida'], 'Puertas · Fabricación'),
    ('02-como-medir', '02', ['Medición', 'de vanos'], 'Puertas · Relevamiento'),
    ('03-placa-vs-maciza', '03', ['Puerta placa y', 'puerta maciza'], 'Puertas · Comparativa'),
    ('04-puerta-se-abre-sola', '04', ['Desplome', 'del marco'], 'Puertas · Instalación'),
    ('05-hacia-afuera-o-adentro', '05', ['Sentido', 'de apertura'], 'Puertas · Normativa'),
    ('06-accesorios-aluminio', '06', ['Herrajes y', 'accesorios'], 'Aberturas · Aluminio'),
    ('07-ventana-llora', '07', ['Condensación', 'en carpinterías'], 'Aberturas · DVH'),
    ('08-aire-no-enfria', '08', ['Ganancia térmica', 'en verano'], 'Aberturas · Eficiencia'),
    ('09-placard-no-alcanza', '09', ['Diseño interior', 'de placares'], 'Muebles · Melamina'),
    ('11-desagues', '11', ['Desagües', 'en corredizas'], 'Aberturas · Detalle'),
    ('12-dos-ventanas', '12', ['Dos ventanas', 'idénticas'], 'Aberturas · Comparativa'),
]

logo = Image.open('../marca/logo-op-nuevo.png').convert('RGBA').crop((220, 220, 860, 840))

def teñido(color):
    c = Image.new('RGBA', logo.size, color + (255,)); c.putalpha(logo.split()[3]); return c

def espaciado(dr, xy, txt, fuente, fill, track):
    x, y = xy
    for ch in txt:
        dr.text((x, y), ch, font=fuente, fill=fill); x += dr.textlength(ch, font=fuente) + track

X0, Y_TEXTO = 84, 1250
for d, n, titulo, rubro in P:
    img = Image.open(f'cuadros/{d}.jpg').convert('RGB').resize((1080, 1920))
    zona = img.crop((0, 1150, 1080, 1640)).convert('L')
    claro = ImageStat.Stat(zona).mean[0] > 140
    tinta = (20, 23, 31) if claro else (255, 255, 255)
    # velo suave para leer el texto (claro sobre oscuro, oscuro sobre claro)
    velo = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); dv = ImageDraw.Draw(velo)
    base = (255, 255, 255) if claro else (4, 6, 12)
    for y in range(1050, 1920):
        a = min(1, (y - 1050) / 450) ** 1.6 * (0.78 if claro else 0.82)
        dv.line([(0, y), (1080, y)], fill=base + (int(255 * a),))
    img = Image.alpha_composite(img.convert('RGBA'), velo)
    dr = ImageDraw.Draw(img)
    # logo arriba a la izquierda (siempre blanco o negro)
    arriba_claro = ImageStat.Stat(img.crop((60, 300, 300, 420)).convert('L')).mean[0] > 140
    lg = teñido((20, 23, 31) if arriba_claro else (255, 255, 255)).resize((64, 62))
    img.alpha_composite(lg, (X0, 330))
    espaciado(dr, (X0 + 84, 346), 'OP SISTEMAS', f('Medium', 26), tinta, 5)
    # bloque de texto
    sec = tinta + (int(255 * 0.72),)
    espaciado(dr, (X0, Y_TEXTO), f'N.º {n}', f('Medium', 26), sec, 4)
    dr.line([(X0, Y_TEXTO + 52), (X0 + 72, Y_TEXTO + 52)], fill=tinta, width=3)
    y = Y_TEXTO + 82
    for linea in titulo:
        tam = 84
        while dr.textlength(linea, font=f('Medium', tam)) > 900: tam -= 2
        dr.text((X0 - 4, y), linea, font=f('Medium', tam), fill=tinta); y += int(tam * 1.08)
    espaciado(dr, (X0, y + 26), rubro.upper(), f('Medium', 24), sec, 4)
    img.convert('RGB').save(f'{d}.jpg', quality=93)
    print('ok', d, 'claro' if claro else 'oscuro')
