// Fondos "infinitos": gradiente de estudio sin horizonte + líneas finas que fluyen + granulado suave.
// Todo determinístico (depende solo de t), para que el render cuadro a cuadro sea reproducible.
import { rgb, mix, rnd } from './noche.js';
const W = 1080, H = 1920;

// granulado: 4 texturas de ruido pregeneradas; cada cuadro usa una con un corrimiento distinto
const GR = [];
for (let s = 0; s < 4; s++) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'), im = x.createImageData(512, 512);
  let seed = 1234 + s * 777; const r = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
  x.putImageData(im, 0, 0); GR.push(c);
}
export function granulado(ctx, t, fuerza = 0.05) {
  const f = Math.floor(t * 30), c = GR[f % 4], ox = (f * 137) % 512, oy = (f * 311) % 512;
  ctx.save(); ctx.globalAlpha = fuerza; ctx.globalCompositeOperation = 'overlay';
  for (let y = -oy; y < H; y += 512) for (let x = -ox; x < W; x += 512) ctx.drawImage(c, x, y);
  ctx.restore();
}

// líneas: haz de curvas suaves que se desplazan lentamente (como hilos de luz)
export function lineas(ctx, t, { color = [255, 255, 255], alfa = 0.12, n = 14, y0 = 1100, amp = 260, vel = 0.12, ancho = 1.6, inclinacion = -0.18 } = {}) {
  ctx.save(); ctx.lineWidth = ancho; ctx.lineCap = 'round';
  for (let i = 0; i < n; i++) {
    const fase = i * 0.32 + t * vel * (1 + 0.15 * rnd(i)), a = alfa * (0.35 + 0.65 * Math.sin(Math.PI * (i + 0.5) / n));
    const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, rgb(color, 0)); g.addColorStop(0.5, rgb(color, a)); g.addColorStop(1, rgb(color, 0));
    ctx.strokeStyle = g; ctx.beginPath();
    for (let x = -40; x <= W + 40; x += 20) {
      const u = x / W, y = y0 + (i - n / 2) * 16 + inclinacion * (x - W / 2)
        + Math.sin(u * 3.1 + fase) * amp * 0.5 + Math.sin(u * 5.3 - fase * 1.3 + i * 0.2) * amp * 0.18;
      x < -30 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
    }
    ctx.stroke();
  }
  ctx.restore();
}

// gradiente infinito: arriba → abajo, con un foco de luz que deriva despacio y viñeta suave
export function infinito(ctx, t, { arriba, abajo, luz = [255, 255, 255], luzA = 0.35, cx = 540, cy = 820, vineta = 0.35 } = {}) {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, rgb(arriba)); g.addColorStop(0.55, rgb(mix(arriba, abajo, 0.5))); g.addColorStop(1, rgb(abajo));
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const x = cx + Math.sin(t * 0.21) * 90, y = cy + Math.cos(t * 0.17) * 60;
  const r = ctx.createRadialGradient(x, y, 20, x, y, 950); r.addColorStop(0, rgb(luz, luzA)); r.addColorStop(1, rgb(luz, 0));
  ctx.fillStyle = r; ctx.fillRect(0, 0, W, H);
  const v = ctx.createRadialGradient(W / 2, H * 0.45, H * 0.35, W / 2, H * 0.5, H * 0.8); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${vineta})`);
  ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
}
