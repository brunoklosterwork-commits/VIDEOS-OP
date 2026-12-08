"""Portadas de los reels (1080x1920, con el área 4:5 del feed protegida)."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V = [  # (carpeta, fracción del video, línea 1, línea 2, palabra celeste)
 ('01-medida-especial', 0.40, 'Puertas', 'a medida', 'medida'),
 ('02-como-medir', 0.60, 'Cómo medir', 'tu puerta', 'medir'),
 ('03-placa-vs-maciza', 0.20, '¿Placa', 'o maciza?', 'maciza?'),
 ('04-puerta-se-abre-sola', 0.40, '¿Tu puerta se', 'abre sola?', 'sola?'),
 ('05-hacia-afuera-o-adentro', 0.40, '¿Hacia afuera', 'o adentro?', 'afuera'),
 ('06-accesorios-aluminio', 0.20, 'Lo que no se ve', 'de tu ventana', 'ventana'),
 ('07-ventana-llora', 0.40, '¿Tu ventana', 'llora?', 'llora?'),
 ('08-aire-no-enfria', 0.36, 'El aire que', 'no enfría', 'enfría'),
 ('09-placard-no-alcanza', 0.60, 'El placard que', 'no alcanza', 'alcanza'),
]
F = '/usr/share/fonts/truetype/dm-sans/'
import glob
def fuente(peso):
    c = [f for f in glob.glob('/usr/share/fonts/**/*DMSans*', recursive=True) + glob.glob('/usr/share/fonts/**/*DM*Sans*', recursive=True)]
    for f in c:
        if peso.lower() in f.lower().replace('-', ''): return f
    return c[0]
FB = '/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf'
def negrita(tam):
    f = ImageFont.truetype(FB, tam); f.set_variation_by_axes([14, 800]); return f
CEL = (150, 192, 255)
logo = Image.open('../marca/logo-op-nuevo.png').convert('RGBA').crop((220, 220, 860, 840))
blanco = Image.new('RGBA', logo.size, (255, 255, 255, 255)); blanco.putalpha(logo.split()[3]); logo = blanco
for d, fr, l1, l2, acc in V:
    v = f'../videos/{d}/{d}.mp4'
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(dur * fr), '-i', v, '-frames:v', '1', '/tmp/f.png'])
    fr_img = Image.open('/tmp/f.png').convert('RGB')
    img = Image.new('RGB', (1080, 1920), (10, 14, 28))
    # fondo: el mismo cuadro, desenfocado y oscuro
    bg = fr_img.filter(ImageFilter.GaussianBlur(40)).point(lambda p: int(p * 0.35))
    img.paste(bg, (0, 0))
    # tarjeta con la escena
    card = fr_img.crop((0, 420, 1080, 1230)).resize((960, 720))
    m = Image.new('L', card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 960, 720), 44, fill=255)
    sombra = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); ImageDraw.Draw(sombra).rounded_rectangle((60, 790, 1020, 1510), 44, fill=(0, 0, 0, 160))
    img.paste(sombra.filter(ImageFilter.GaussianBlur(30)), (0, 20), sombra.filter(ImageFilter.GaussianBlur(30)))
    img.paste(card, (60, 790), m)
    ImageDraw.Draw(img).rounded_rectangle((60, 790, 1020, 1510), 44, outline=(255, 255, 255, 60), width=2)
    # logo
    lg = logo.resize((86, 83)); img.paste(lg, (497, 330), lg)
    # titular
    dr = ImageDraw.Draw(img)
    for i, linea in enumerate((l1, l2)):
        tam = 112
        f = negrita(tam)
        while dr.textlength(linea, font=f) > 960: tam -= 4; f = negrita(tam)
        w = dr.textlength(linea, font=f); x = (1080 - w) / 2; y = 470 + i * 135
        for pal in linea.split(' '):
            dr.text((x, y), pal, font=f, fill=CEL if pal == acc else (255, 255, 255))
            x += dr.textlength(pal + ' ', font=f)
    img.save(f'{d}.jpg', quality=92)
    print('ok', d)
