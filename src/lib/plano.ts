import { cotas, desarrollo, proyectar, type Cara, type Pieza } from './pliegue';

export const VISTA = { ancho: 760, alto: 600, cx: 400, cy: 262 };

export const svgCaras = (caras: Cara[]) =>
  caras
    .map((c) => `<polygon points="${c.puntos}" fill="${c.color}" stroke="${c.hueco ? 'none' : c.color}" stroke-width="0.6"/>`)
    .join('');

export const svgPieza = (p: Pieza, grados: number[], camara: number) =>
  svgCaras(proyectar(p, grados.map((g) => (g * Math.PI) / 180), camara, VISTA.cx, VISTA.cy));

/** Plano de desarrollo: contorno, perforaciones, líneas de doblez y cotas */
export function svgPlano(p: Pieza) {
  const c = cotas(p);
  const medio = (c.inicio + c.fin) / 2;
  const { cx, cy } = VISTA;
  const L = p.largo / 2;
  const [x1, x2, y1, y2] = [cx - L, cx + L, cy + c.inicio - medio, cy + c.fin - medio];
  const Y = (v: number) => cy + v - medio;
  const ancho = Math.round(desarrollo(p));
  const linea = (a: number, b: number, d: number, e: number, k: string) => `<path class="${k}" d="M${a} ${b}L${d} ${e}"/>`;
  return [
    `<path class="traza contorno" d="M${x1} ${y1}H${x2}V${y2}H${x1}Z"/>`,
    ...p.huecos.map((h) => {
      const [hx, hy] = [cx + h.x, Y(c.tramos[h.tramo])];
      return `<path class="traza hueco" d="M${hx + h.r} ${hy}a${h.r} ${h.r} 0 1 1 ${-2 * h.r} 0a${h.r} ${h.r} 0 1 1 ${2 * h.r} 0"/><path class="cota-linea eje" d="M${hx - h.r - 6} ${hy}H${hx + h.r + 6}M${hx} ${hy - h.r - 6}V${hy + h.r + 6}"/>`;
    }),
    ...c.dobleces.map(
      (d, i) =>
        `<path class="doblez" data-x="${x1}" data-largo="${p.largo}" d="M${x1} ${Y(d)}H${x2}"/><text class="cota" x="${x2 + 10}" y="${Y(d) + 7}">D${p.orden.indexOf(i) + 1}</text>`,
    ),
    // Cota horizontal
    linea(x1, y2 + 10, x1, y2 + 44, 'cota-linea'),
    linea(x2, y2 + 10, x2, y2 + 44, 'cota-linea'),
    `<path class="cota-linea" d="M${x1} ${y2 + 34}H${x2}M${x1 + 10} ${y2 + 29}L${x1} ${y2 + 34}L${x1 + 10} ${y2 + 39}M${x2 - 10} ${y2 + 29}L${x2} ${y2 + 34}L${x2 - 10} ${y2 + 39}"/>`,
    `<text class="cota" text-anchor="middle" x="${cx}" y="${y2 + 62}">${p.largo} mm</text>`,
    // Cota vertical
    linea(x1 - 10, y1, x1 - 44, y1, 'cota-linea'),
    linea(x1 - 10, y2, x1 - 44, y2, 'cota-linea'),
    `<path class="cota-linea" d="M${x1 - 34} ${y1}V${y2}M${x1 - 39} ${y1 + 10}L${x1 - 34} ${y1}L${x1 - 29} ${y1 + 10}M${x1 - 39} ${y2 - 10}L${x1 - 34} ${y2}L${x1 - 29} ${y2 - 10}"/>`,
    `<text class="cota" text-anchor="middle" transform="translate(${x1 - 48} ${cy}) rotate(-90)">Desarrollo ${ancho} mm</text>`,
  ].join('');
}
