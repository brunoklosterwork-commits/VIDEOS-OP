// noche.js — piezas comunes del estilo "noche en corte" (ver docs/estilo.md, receta del 07).
import { W, H, ease, easeOut, rebote, k, PAL } from './op.js';

export const rgb = (c, a = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
export const lerp = (a, b, u) => a + (b - a) * u;
export const mix = (a, b, u) => a.map((v, i) => lerp(v, b[i], u));
export function rnd(s) { const x = Math.sin(s * 91.7 + 13.1) * 43758.5453; return x - Math.floor(x); }
export const FRIO = [130, 175, 255], CALIDO = [255, 178, 100], ROJO = [255, 72, 98], CELESTE = [150, 192, 255];
export const PARED = [214, 206, 194], PARED2 = [200, 192, 180], CORTE = [245, 240, 232], ALU = [52, 56, 64];
export const MADERA = [150, 108, 74], MELA = [238, 234, 226], MELA_ROBLE = [196, 160, 118];

export function temaNoche() { PAL.tinta = '#ffffff'; PAL.halo = 'rgba(4,7,14,0.92)'; PAL.acento = CELESTE; }

// logo en blanco (regla: el logo va siempre en blanco o negro)
const logo = new Image(); logo.src = new URL('../marca/logo-op-nuevo.png', import.meta.url).href;
let logoB = null;
export const logoListo = logo.decode().then(() => {
  const c = document.createElement('canvas'); c.width = logo.width; c.height = logo.height; const g = c.getContext('2d');
  g.drawImage(logo, 0, 0); g.globalCompositeOperation = 'source-in'; g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); logoB = c;
});
export function firma(ctx, a = 0.85) { if (logoB) { ctx.save(); ctx.globalAlpha = a; ctx.drawImage(logoB, 220, 220, 640, 620, W - 150, 70, 90, 87); ctx.restore(); } }
export function logoGrande(ctx, x, y, w, a) { if (logoB && a > 0) { ctx.save(); ctx.globalAlpha = a; ctx.drawImage(logoB, 220, 220, 640, 620, x - w / 2, y, w, w * 620 / 640); ctx.restore(); } }

export function fondoNoche(ctx, arriba = '#0c1224', abajo = '#05070c') {
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, arriba); g.addColorStop(1, abajo);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// Cámara por keyframes: [t, escala, punto del mundo [x,y,z], pantalla [x,y], duración del movimiento]
export function camKF(KF, t) {
  let i = 0; while (i + 1 < KF.length && t >= KF[i + 1][0]) i++;
  const a = KF[i - 1] || KF[0], b = KF[i];
  const u = i === 0 ? 1 : ease(k(t, b[0], b[4]));
  const hold = Math.max(0, t - (b[0] + b[4]));
  const s = Math.exp(lerp(Math.log(a[1]), Math.log(b[1]), u)) * (1 + 0.012 * hold);
  const P = [0, 1, 2].map(j => lerp(a[2][j], b[2][j], u));
  const S = [lerp(a[3][0], b[3][0], u) + 6 * Math.sin(t * 0.4), lerp(a[3][1], b[3][1], u)];
  const C = Math.cos(Math.PI / 6);
  return { escala: s, ox: S[0] - (P[0] - P[1]) * C * s, oy: S[1] - ((P[0] + P[1]) * 0.5 - P[2]) * s };
}

export const luzOn = (t0, d = 0.25) => t => ease(k(t, t0, d)) * (t > t0 + 0.05 && t < t0 + 0.1 ? 0.5 : 1);

// Iluminación: mapa de luz a media resolución (multiply) + resplandor de las lámparas (screen).
// luces: [{p:[x,y,z], c:[r,g,b], r: radio en mundo, on: t => 0..1, glow?: color del halo}]
const LM = new OffscreenCanvas(W / 2, H / 2), lm = LM.getContext('2d');
export function iluminar(ctx, e, t, luces, amb = [50, 62, 104]) {
  lm.setTransform(1, 0, 0, 1, 0, 0); lm.globalCompositeOperation = 'source-over';
  lm.fillStyle = rgb(amb); lm.fillRect(0, 0, LM.width, LM.height);
  lm.setTransform(0.5, 0, 0, 0.5, 0, 0); lm.globalCompositeOperation = 'lighter';
  for (const L of luces) {
    const on = L.on(t); if (on <= 0) continue;
    const [x, y] = e.p(L.p[0], L.p[1], L.p[2] * 0.5), R = e.s * L.r, g = lm.createRadialGradient(x, y, 0, x, y, R);
    const f = on * (L.f ?? 1.15);
    g.addColorStop(0, rgb(L.c, Math.min(1, f))); g.addColorStop(0.5, rgb(L.c, Math.min(1, f * 0.45))); g.addColorStop(1, rgb(L.c, 0));
    lm.fillStyle = g; lm.fillRect(x - R, y - R, 2 * R, 2 * R);
  }
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalCompositeOperation = 'multiply';
  ctx.drawImage(LM, 0, 0, W, H); ctx.globalCompositeOperation = 'screen';
  for (const L of luces) {
    if (L.glow === false) continue;
    const on = L.on(t); if (on <= 0) continue;
    const [x, y] = e.p(...L.p), R = e.s * 1.3, g = ctx.createRadialGradient(x, y, 0, x, y, R), c = L.glow || CALIDO;
    g.addColorStop(0, rgb(c, 0.7 * on)); g.addColorStop(0.3, rgb(c, 0.18 * on)); g.addColorStop(1, rgb(c, 0));
    ctx.fillStyle = g; ctx.fillRect(x - R, y - R, 2 * R, 2 * R);
  }
  ctx.restore();
}

// líneas de aire (estilo B: blancas con resplandor azul, o del color que se pase)
export function lineasAire(ctx, e, curvas, t, a, color = FRIO, vel = 0.7) {
  if (a <= 0.02) return;
  ctx.save(); ctx.lineCap = 'round';
  curvas.forEach((fn, i) => {
    const pts = []; for (let q = 0; q <= 24; q++) pts.push(e.p(...fn(q / 24, t)));
    const fase = (t * vel + i * 0.27) % 1.4 - 0.2;
    const path = () => { ctx.beginPath(); pts.forEach(([x, y], q) => q ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); };
    let L = 0; for (let q = 1; q < pts.length; q++) L += Math.hypot(pts[q][0] - pts[q - 1][0], pts[q][1] - pts[q - 1][1]);
    ctx.setLineDash([L * 0.35, L * 2]); ctx.lineDashOffset = -L * fase; ctx.globalAlpha = a;
    ctx.filter = `blur(${e.s * 0.08}px)`; ctx.lineWidth = e.s * 0.12; ctx.strokeStyle = rgb(color, 0.5); path(); ctx.stroke();
    ctx.filter = 'none'; ctx.lineWidth = e.s * 0.035; ctx.strokeStyle = '#fff'; path(); ctx.stroke();
  });
  ctx.restore();
}

// píldora de dato (termómetro, etc.)
export function pildora(ctx, x, y, txt, color, p, { tam = 44, icono = null } = {}) {
  if (p <= 0) return;
  ctx.save(); ctx.globalAlpha = Math.min(1, p); ctx.font = `800 ${tam}px "DM Sans"`;
  const w = ctx.measureText(txt).width + (icono ? 90 : 56), h = tam * 1.6, yy = y + (1 - easeOut(p)) * 20;
  ctx.beginPath(); ctx.roundRect(x, yy - h / 2, w, h, h / 2); ctx.fillStyle = 'rgba(10,14,26,0.78)'; ctx.fill();
  ctx.strokeStyle = rgb(color, 0.9); ctx.lineWidth = 3; ctx.stroke();
  if (icono) icono(ctx, x + 40, yy);
  ctx.fillStyle = rgb(color); ctx.textBaseline = 'middle'; ctx.fillText(txt, x + (icono ? 66 : 28), yy + 2);
  ctx.restore();
}
export function termometro(ctx, x, y, color) {
  ctx.save(); ctx.strokeStyle = rgb(color); ctx.fillStyle = rgb(color); ctx.lineWidth = 4;
  ctx.beginPath(); ctx.roundRect(x - 6, y - 24, 12, 32, 6); ctx.stroke(); ctx.beginPath(); ctx.arc(x, y + 12, 10, 0, 7); ctx.fill();
  ctx.fillRect(x - 2, y - 10, 4, 20); ctx.restore();
}

// rótulo con línea técnica fina
export function nota(ctx, ax, ay, bx, by, txt, sub, color, p, der = true) {
  if (p <= 0) return;
  ctx.save(); ctx.globalAlpha = Math.min(1, p * 1.5);
  const cx = lerp(ax, bx, p), cy = lerp(ay, by, p);
  ctx.strokeStyle = rgb(color); ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(ax, ay, 8, 0, 7); ctx.stroke();
  ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(cx, cy); ctx.stroke();
  if (p >= 1) {
    const d = der ? 1 : -1; ctx.beginPath(); ctx.moveTo(bx, by); ctx.lineTo(bx + 40 * d, by); ctx.stroke();
    ctx.textAlign = der ? 'left' : 'right'; ctx.fillStyle = rgb(color); ctx.font = '800 46px "DM Sans"'; ctx.fillText(txt, bx + 54 * d, by + 15);
    if (sub) { ctx.font = '500 32px "DM Sans"'; ctx.fillStyle = 'rgba(255,255,255,0.75)'; ctx.fillText(sub, bx + 54 * d, by + 56); }
  }
  ctx.restore();
}

// rótulo de esquema 2D (título + subtítulo)
export function rotulo(ctx, x, y, txt, sub, col, p, al = 'left', tam = 48) {
  if (p <= 0) return; ctx.save(); ctx.globalAlpha = p; ctx.textAlign = al; ctx.fillStyle = rgb(col); ctx.font = `800 ${tam}px "DM Sans"`;
  ctx.fillText(txt, x, y + (1 - p) * 20); if (sub) { ctx.font = `500 ${Math.round(tam * 0.7)}px "DM Sans"`; ctx.fillStyle = 'rgba(255,255,255,0.78)'; ctx.fillText(sub, x, y + tam * 0.95 + (1 - p) * 20); }
  ctx.restore();
}

export function destello(ctx, t, cortes) {
  for (const c of cortes) { const d = k(t, c, 0.18); if (d > 0 && d < 1) { ctx.fillStyle = `rgba(255,255,255,${0.25 * (1 - d)})`; ctx.fillRect(0, 0, W, H); } }
}

// cierre: guardar + me gusta + logo
export function cierre(ctx, t, t0) {
  const a = ease(k(t, t0, 0.5));
  ctx.save(); ctx.fillStyle = `rgba(4,7,14,${0.7 * a})`; ctx.fillRect(0, 0, W, H); ctx.restore();
  const p1 = rebote(k(t, t0 + 0.2, 0.6)), f1 = ease(k(t, t0 + 0.8, 0.35));
  const p2 = rebote(k(t, t0 + 1.2, 0.6)), f2 = ease(k(t, t0 + 1.6, 0.35));
  ctx.save(); ctx.lineJoin = 'round'; ctx.lineWidth = 10;
  if (p1 > 0) {
    ctx.save(); ctx.translate(390, 760); ctx.scale(p1, p1);
    ctx.beginPath(); ctx.moveTo(-60, -85); ctx.lineTo(60, -85); ctx.lineTo(60, 90); ctx.lineTo(0, 45); ctx.lineTo(-60, 90); ctx.closePath();
    ctx.fillStyle = `rgba(255,255,255,${f1})`; ctx.fill(); ctx.strokeStyle = '#fff'; ctx.stroke(); ctx.restore();
  }
  if (p2 > 0) {
    ctx.save(); ctx.translate(690, 770); ctx.scale(p2 * 1.6, p2 * 1.6);
    ctx.beginPath(); ctx.moveTo(0, 50); ctx.bezierCurveTo(-90, -10, -60, -90, 0, -40); ctx.bezierCurveTo(60, -90, 90, -10, 0, 50); ctx.closePath();
    ctx.fillStyle = rgb(ROJO, f2); ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = f2 > 0.5 ? rgb(ROJO) : '#fff'; ctx.stroke(); ctx.restore();
  }
  ctx.restore();
  logoGrande(ctx, 540, 970 + (1 - easeOut(k(t, t0 + 1.8, 0.5))) * 20, 190, easeOut(k(t, t0 + 1.8, 0.5)));
}

// gota con brillo (2D)
export function gota2D(ctx, x, y, r, a = 1, tinte = [170, 200, 245]) {
  const gr = ctx.createRadialGradient(x - r * 0.3, y - r * 0.35, r * 0.1, x, y, r);
  gr.addColorStop(0, `rgba(255,255,255,${0.95 * a})`); gr.addColorStop(0.35, rgb(tinte, 0.55 * a)); gr.addColorStop(1, rgb([60, 90, 150], 0.5 * a));
  ctx.fillStyle = gr; ctx.beginPath(); ctx.ellipse(x, y, r * 0.85, r, 0, 0, 7); ctx.fill();
}
