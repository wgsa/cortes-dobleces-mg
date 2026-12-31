/**
 * Geometría de lámina plegada para la animación "del plano a la pieza".
 * Medidas en mm. La longitud desarrollada se conserva en cada doblez.
 * Se usa en el servidor (imagen inicial) y en el navegador (animación).
 */
export interface Pieza {
  id: string;
  nombre: string;
  uso: string;
  /** Largo de la pieza */
  largo: number;
  /** Tramos rectos entre dobleces, en orden */
  tramos: number[];
  /** Sentido de cada doblez: 1 sube, -1 baja (visto desde la base hacia afuera) */
  sentidos: number[];
  /** Tramo que queda apoyado; los demás se pliegan respecto a él */
  base: number;
  /** Orden en que se hacen los dobleces (índices) */
  orden: number[];
  /** Perforaciones: tramo, posición a lo largo, radio */
  huecos: { tramo: number; x: number; r: number }[];
}

export const RADIO = 9;
export const ESPESOR = 5;
const LARGO_DOBLEZ = (RADIO * Math.PI) / 2;
const PASOS = 6;

export const piezas: Pieza[] = [
  {
    id: 'omega',
    nombre: 'Omega',
    uso: 'Refuerzo para pisos y carrocerías',
    largo: 520,
    tramos: [48, 72, 110, 72, 48],
    sentidos: [1, -1, -1, 1],
    base: 2,
    orden: [0, 3, 1, 2],
    huecos: [0, 4].flatMap((tramo) => [-190, 0, 190].map((x) => ({ tramo, x, r: 9 }))),
  },
  {
    id: 'canal',
    nombre: 'Canal con pestañas',
    uso: 'Defensas, soportes y bastidores',
    largo: 520,
    tramos: [34, 84, 130, 84, 34],
    sentidos: [1, 1, 1, 1],
    base: 2,
    orden: [0, 3, 1, 2],
    huecos: [-170, 0, 170].map((x) => ({ tramo: 2, x, r: 20 })),
  },
  {
    id: 'remate',
    nombre: 'Remate en Z',
    uso: 'Bigotes y remates de carrocería',
    largo: 520,
    tramos: [40, 120, 100, 80, 30],
    sentidos: [1, 1, -1, -1],
    base: 2,
    orden: [0, 3, 1, 2],
    huecos: [-180, -60, 60, 180].map((x) => ({ tramo: 1, x, r: 8 })),
  },
];

export const desarrollo = (p: Pieza) =>
  p.tramos.reduce((a, b) => a + b, 0) + p.sentidos.length * LARGO_DOBLEZ;

/** Posición en el plano (y) del centro de cada tramo y de cada línea de doblez */
export function cotas(p: Pieza) {
  const tramos: number[] = [];
  const dobleces: number[] = [];
  let y = 0;
  p.tramos.forEach((t, i) => {
    tramos.push(y + t / 2);
    y += t;
    if (i < p.sentidos.length) {
      dobleces.push(y + LARGO_DOBLEZ / 2);
      y += LARGO_DOBLEZ;
    }
  });
  const centro = tramos[p.base];
  return {
    tramos: tramos.map((v) => v - centro),
    dobleces: dobleces.map((v) => v - centro),
    inicio: -centro,
    fin: y - centro,
  };
}

interface Punto { y: number; z: number; a: number; tramo: number }

/** Sección transversal: recorre la fibra neutra desde la base hacia los dos lados */
function seccion(p: Pieza, angulos: number[]): Punto[] {
  const lado = (dir: 1 | -1): Punto[] => {
    let y = (dir * p.tramos[p.base]) / 2;
    let z = 0;
    let a = 0;
    const pts: Punto[] = [{ y, z, a: 0, tramo: p.base }];
    for (let i = p.base; dir > 0 ? i < p.sentidos.length : i > 0; i += dir) {
      const d = dir > 0 ? i : i - 1;
      const giro = p.sentidos[d] * angulos[d];
      for (let k = 0; k < PASOS; k++) {
        const medio = a + giro / PASOS / 2;
        y += (dir * Math.cos(medio) * LARGO_DOBLEZ) / PASOS;
        z += (Math.sin(medio) * LARGO_DOBLEZ) / PASOS;
        a += giro / PASOS;
        pts.push({ y, z, a: dir * a, tramo: -1 });
      }
      const t = p.tramos[i + dir];
      y += dir * Math.cos(a) * t;
      z += Math.sin(a) * t;
      pts.push({ y, z, a: dir * a, tramo: i + dir });
    }
    return pts;
  };
  return [...lado(-1).reverse(), ...lado(1)];
}

export interface Cara { puntos: string; color: string; hueco?: boolean }

const mezcla = (t: number) => {
  const a = [38, 58, 77];
  const b = [232, 240, 246];
  const k = Math.max(0, Math.min(1, t));
  return `rgb(${a.map((v, i) => Math.round(v + (b[i] - v) * k)).join(' ')})`;
};

/**
 * Proyecta la pieza. camara 0 = vista de plano (desde arriba), 1 = vista 3D.
 * angulos en radianes, uno por doblez.
 */
export function proyectar(p: Pieza, angulos: number[], camara: number, cx: number, cy: number, escala = 1): Cara[] {
  const giro = -0.62 * camara;
  const inclina = 0.98 * camara;
  const [cg, sg, ci, si] = [Math.cos(giro), Math.sin(giro), Math.cos(inclina), Math.sin(inclina)];
  const s = seccion(p, angulos);
  const ys = s.map((q) => q.y);
  const zs = s.map((q) => q.z);
  const oy = ((Math.min(...ys) + Math.max(...ys)) / 2) * camara;
  const oz = ((Math.min(...zs) + Math.max(...zs)) / 2) * camara;
  // En vista de plano la pieza se centra igual que las cotas
  const c = cotas(p);
  const py = ((c.inicio + c.fin) / 2) * (1 - camara);

  const ver = (x: number, y: number, z: number): [number, number, number] => {
    const Y = y - oy - py;
    const Z = z - oz;
    const x1 = x * cg - Y * sg;
    const y1 = x * sg + Y * cg;
    return [cx + x1 * escala, cy + (y1 * ci - Z * si) * escala, y1 * si + Z * ci];
  };
  const luz = (ny: number, nz: number, nx = 0) => {
    const x1 = nx * cg - ny * sg;
    const y1 = nx * sg + ny * cg;
    const v = [x1, y1 * ci - nz * si, y1 * si + nz * ci];
    // luz desde arriba a la izquierda, hacia el observador
    return { frente: v[2], tono: 0.12 + 0.78 * Math.max(0, v[0] * -0.42 + v[1] * -0.5 + v[2] * 0.76) };
  };
  const txt = (pts: number[][]) => pts.map((q) => `${q[0].toFixed(1)},${q[1].toFixed(1)}`).join(' ');

  const L = p.largo / 2;
  const e = ESPESOR / 2;
  const caras: { prof: number; cara: Cara }[] = [];
  const borde = s.map((q) => ({
    sup: [q.y - Math.sin(q.a) * e, q.z + Math.cos(q.a) * e],
    inf: [q.y + Math.sin(q.a) * e, q.z - Math.cos(q.a) * e],
  }));

  for (let i = 0; i < s.length - 1; i++) {
    for (const lado of ['sup', 'inf'] as const) {
      const [a, b] = [borde[i][lado], borde[i + 1][lado]];
      const signo = lado === 'sup' ? 1 : -1;
      const largo = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
      const { frente, tono } = luz((-(b[1] - a[1]) / largo) * signo, ((b[0] - a[0]) / largo) * signo);
      if (frente <= 0.001) continue;
      const q = [ver(-L, a[0], a[1]), ver(L, a[0], a[1]), ver(L, b[0], b[1]), ver(-L, b[0], b[1])];
      const prof = q.reduce((t, v) => t + v[2], 0) / 4;
      caras.push({ prof, cara: { puntos: txt(q), color: mezcla(tono) } });

      // Perforaciones del tramo recto
      const recto = s[i].tramo >= 0 && s[i + 1].tramo >= 0 ? p.base : Math.max(s[i].tramo, s[i + 1].tramo);
      const esRecto = largo > (LARGO_DOBLEZ / PASOS) * 1.6;
      if (!esRecto) continue;
      for (const h of p.huecos.filter((k) => k.tramo === recto)) {
        const [mx, mz] = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
        const [ty, tz] = [(b[0] - a[0]) / largo, (b[1] - a[1]) / largo];
        const aro = Array.from({ length: 24 }, (_, k) => {
          const w = (k / 24) * Math.PI * 2;
          return ver(h.x + Math.cos(w) * h.r, mx + Math.sin(w) * h.r * ty, mz + Math.sin(w) * h.r * tz);
        });
        caras.push({ prof: prof + 0.01, cara: { puntos: txt(aro), color: '#0a1b2a', hueco: true } });
      }
    }
  }

  // Cantos: los dos extremos y los dos bordes largos
  for (const lado of [-1, 1]) {
    const { frente, tono } = luz(0, 0, lado);
    if (frente > 0.001) {
      for (let i = 0; i < s.length - 1; i++) {
        const q = [borde[i].sup, borde[i + 1].sup, borde[i + 1].inf, borde[i].inf].map((b) => ver(lado * L, b[0], b[1]));
        caras.push({ prof: q.reduce((t, v) => t + v[2], 0) / 4 + 0.02, cara: { puntos: txt(q), color: mezcla(tono + 0.35) } });
      }
    }
  }
  for (const i of [0, s.length - 1]) {
    const q = [borde[i].sup, borde[i].inf];
    const signo = i ? 1 : -1;
    const { frente, tono } = luz(Math.cos(s[i].a) * signo, Math.sin(s[i].a) * signo);
    if (frente > 0.001) {
      const v = [ver(-L, q[0][0], q[0][1]), ver(L, q[0][0], q[0][1]), ver(L, q[1][0], q[1][1]), ver(-L, q[1][0], q[1][1])];
      caras.push({ prof: v.reduce((t, w) => t + w[2], 0) / 4 + 0.03, cara: { puntos: txt(v), color: mezcla(tono + 0.25) } });
    }
  }
  return caras.sort((a, b) => a.prof - b.prof).map((c2) => c2.cara);
}
