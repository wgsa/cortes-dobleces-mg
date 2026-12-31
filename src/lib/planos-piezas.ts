/**
 * Planos en línea de las piezas de la galería (vista + sección, viewBox 800x600).
 * Las cotas con letra son medidas que define el cliente; solo la omega lleva
 * valores reales, porque están anotados en la pieza fotografiada.
 */
const P = (d: string, k = 'pl') => `<path class="${k}" d="${d}"/>`;
const T = (x: number, y: number, t: string, k = 'pt', extra = 'text-anchor="middle"') => `<text class="${k}" x="${x}" y="${y}" ${extra}>${t}</text>`;
const R = (x: number, y: number, w: number, h: number, k = 'pl') => P(`M${x} ${y}h${w}v${h}h${-w}Z`, k);
const C = (x: number, y: number, r: number) =>
  `<circle class="pl" cx="${x}" cy="${y}" r="${r}"/>` + P(`M${x - r - 8} ${y}h${2 * r + 16}M${x} ${y - r - 8}v${2 * r + 16}`, 'pe');
const eje = (d: string) => P(d, 'pe');
const doblez = (d: string) => P(d, 'pd');
const cotaH = (a: number, b: number, y: number, t: string, desde = y - 22) =>
  P(`M${a} ${desde}V${y + 6}M${b} ${desde}V${y + 6}M${a} ${y}H${b}M${a + 9} ${y - 4}L${a} ${y}L${a + 9} ${y + 4}M${b - 9} ${y - 4}L${b} ${y}L${b - 9} ${y + 4}`, 'pc') +
  T((a + b) / 2, y - 8, t);
const cotaV = (a: number, b: number, x: number, t: string, desde = x + 22) =>
  P(`M${desde} ${a}H${x - 6}M${desde} ${b}H${x - 6}M${x} ${a}V${b}M${x - 4} ${a + 9}L${x} ${a}L${x + 4} ${a + 9}M${x - 4} ${b - 9}L${x} ${b}L${x + 4} ${b - 9}`, 'pc') +
  `<text class="pt" text-anchor="middle" transform="translate(${x - 9} ${(a + b) / 2}) rotate(-90)">${t}</text>`;
const vista = (x: number, y: number, t: string) => T(x, y, t, 'pv');
const ovalo = (x: number, y: number, w: number, r: number) =>
  P(`M${x - w / 2 + r} ${y - r}H${x + w / 2 - r}A${r} ${r} 0 0 1 ${x + w / 2 - r} ${y + r}H${x - w / 2 + r}A${r} ${r} 0 0 1 ${x - w / 2 + r} ${y - r}Z`) + eje(`M${x - w / 2 - 8} ${y}h${w + 16}M${x} ${y - r - 8}v${2 * r + 16}`);

const dibujos = {
  omega: [
    vista(400, 70, 'SECCIÓN'),
    P('M212 130H264V192H536V130H588'),
    cotaH(264, 536, 240, '118 mm'),
    cotaV(130, 192, 180, '27 mm', 204),
    cotaV(130, 192, 640, '27 mm', 596),
    vista(400, 318, 'VISTA SUPERIOR'),
    R(150, 345, 500, 130),
    doblez('M150 363H650M150 378H650M150 442H650M150 457H650'),
    cotaH(150, 650, 520, 'L'),
  ],
  soporte: [
    vista(230, 90, 'FRENTE'),
    P('M70 392L92 414H368L390 392'),
    R(142, 190, 12, 224),
    R(306, 190, 12, 224),
    eje('M130 252H166M294 252H330'),
    cotaH(154, 306, 160, 'B', 184),
    cotaH(70, 390, 470, 'A', 424),
    vista(590, 90, 'PERFIL'),
    P('M470 414H710M490 414L540 282V232L566 190H614L640 232V282L690 414'),
    C(590, 252, 30),
    T(652, 228, 'Ø', 'pt', 'text-anchor="start"'),
    cotaV(190, 414, 446, 'H', 462),
    cotaH(470, 710, 470, 'C', 424),
  ],
  perfilInox: [
    vista(400, 62, 'VISTA SUPERIOR'),
    R(100, 92, 600, 150),
    doblez('M100 112H700M100 208H700M100 226H700'),
    ovalo(205, 160, 150, 32),
    ovalo(400, 160, 150, 32),
    ovalo(595, 160, 150, 32),
    cotaH(205, 400, 290, 'Paso', 200),
    cotaH(100, 700, 330, 'L', 252),
    vista(400, 392, 'SECCIÓN'),
    P('M300 420V500H480V442H516'),
    cotaH(300, 480, 548, 'A', 510),
    cotaV(420, 500, 262, 'H', 290),
  ],
  bandeja: [
    vista(400, 62, 'VISTA SUPERIOR'),
    R(120, 90, 560, 250),
    R(144, 114, 512, 202, 'pl'),
    P('M120 90L144 114M680 90L656 114M120 340L144 316M680 340L656 316'),
    ...[215, 338, 462, 585].map((x) => C(x, 262, 32)),
    T(632, 222, 'Ø', 'pt'),
    cotaH(120, 680, 388, 'L', 350),
    cotaV(90, 340, 78, 'A', 110),
    vista(400, 442, 'SECCIÓN'),
    P('M152 470H130V528H670V470H648'),
    cotaV(470, 528, 92, 'H', 122),
  ],
  defensa: [
    vista(400, 62, 'VISTA SUPERIOR'),
    P('M90 92L212 178H588L710 92'),
    P('M108 82L218 160H582L692 82', 'pc'),
    vista(400, 250, 'FRENTE'),
    R(90, 280, 620, 160),
    doblez('M212 280V440M588 280V440'),
    R(120, 340, 58, 46),
    R(622, 340, 58, 46),
    R(256, 318, 30, 28),
    R(514, 318, 30, 28),
    R(318, 346, 164, 30),
    ...[300, 500].flatMap((x) => [C(x, 300, 4), C(x, 420, 4)]),
    cotaH(212, 588, 488, 'B', 450),
    cotaH(90, 710, 530, 'A', 450),
    cotaV(280, 440, 54, 'H', 82),
  ],
  perfilPlegado: [
    vista(270, 70, 'SECCIÓN'),
    P('M120 130V430H420V270L360 220V146'),
    P('M136 130V414H404V277L344 228V146M120 130H136M344 146H360'),
    cotaH(120, 420, 486, 'A', 440),
    cotaV(130, 430, 78, 'H', 110),
    T(452, 244, 'Quiebre', 'pt', 'text-anchor="start"'),
    P('M446 240L392 244', 'pc'),
    vista(640, 300, 'LATERAL'),
    R(560, 330, 160, 100),
    doblez('M560 352H720M560 372H720'),
    cotaH(560, 720, 486, 'L', 440),
  ],
  ducto: [
    vista(290, 62, 'ALZADO'),
    P('M80 330H300M80 480H300M300 330Q330 326 330 290V130M300 480Q480 476 480 290V130'),
    P('M300 330V480M330 290H480M312 327L392 453M327 312L458 392', 'pd'),
    P('M80 318V492M68 318V492M80 318H68M80 492H68M318 130H492M318 118H492M318 118V130M492 118V130'),
    P('M190 318V492M198 318V492'),
    cotaH(80, 300, 540, 'L', 500),
    vista(640, 220, 'BOCA'),
    R(560, 260, 160, 160),
    R(582, 282, 116, 116),
    ...[571, 640, 709].flatMap((x) => [C(x, 271, 3), C(x, 409, 3)]),
    cotaH(582, 698, 470, 'A', 404),
    cotaV(282, 398, 536, 'A', 556),
  ],
  cono: [
    vista(230, 62, 'ALZADO'),
    P('M70 110H390M70 122H390M70 110V122M390 110V122M90 122V164L190 380V430M370 122V164L270 380V430M168 430H292M168 442H292M168 430V442M292 430V442'),
    doblez('M90 164H370M190 380H270'),
    eje('M230 90V462'),
    cotaH(190, 270, 500, 'Ø menor', 450),
    cotaV(110, 442, 42, 'H', 62),
    vista(600, 62, 'DESARROLLO'),
    P('M462 292A196 196 0 0 1 738 292L642 388A60 60 0 0 0 558 388Z'),
    eje('M600 200V440'),
    T(600, 190, 'Arco Ø mayor'),
    T(600, 412, 'Arco Ø menor'),
    T(716, 352, 'Costura', 'pt', 'text-anchor="start"'),
  ],
  tolvaAlmacenamiento: [
    vista(290, 48, 'ALZADO'),
    P('M250 70H330V92H250ZM250 92L170 130M330 92L410 130M160 130H420M170 130V360M410 130V360M160 360H420M170 360L262 480M410 360L318 480M256 480H324V494H256Z'),
    P('M164 206H416M164 283H416', 'pd'),
    P('M160 300V550M172 300V550M408 300V550M420 300V550M172 516H408'),
    P('M440 110V550M458 110V550' + Array.from({ length: 14 }, (_, i) => `M440 ${130 + i * 31}H458`).join(''), 'pc'),
    eje('M290 60V510'),
    cotaV(130, 360, 118, 'Cuerpo', 152),
    cotaV(360, 480, 118, 'Cono', 152),
    vista(640, 170, 'PLANTA'),
    C(640, 300, 100),
    C(640, 300, 30),
    cotaH(540, 740, 450, 'Ø', 310),
  ],
  techoSilo: [
    vista(230, 90, 'ALZADO'),
    P('M190 150L230 128L270 150ZM200 150V176H260V150M200 176L50 300M260 176L410 300M44 300H416V330H44Z'),
    P('M212 176L130 300M224 176L196 300M236 176L264 300M248 176L330 300'),
    cotaH(44, 416, 384, 'Ø silo', 340),
    vista(620, 90, 'PLANTA'),
    C(620, 250, 130),
    C(620, 250, 30),
    P(Array.from({ length: 16 }, (_, i) => {
      const a = (i * Math.PI) / 8 + Math.PI / 16;
      const p = (r: number) => `${(620 + r * Math.cos(a)).toFixed(1)} ${(250 + r * Math.sin(a)).toFixed(1)}`;
      return `M${p(30)}L${p(130)}`;
    }).join('')),
    vista(230, 450, 'GAJO'),
    P('M100 480L360 500V524L100 544Z'),
    doblez('M100 490L360 505M100 534L360 519'),
    T(620, 520, 'N gajos iguales'),
  ],
} satisfies Record<string, string[]>;

export type PlanoId = keyof typeof dibujos;
export const planoPieza = (id: PlanoId) => dibujos[id].join('');
