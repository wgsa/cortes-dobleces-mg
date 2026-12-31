import type { ImageMetadata } from 'astro';

import bajoPlano from '../assets/images/piezas/bajo-plano.jpg';
import bigotes from '../assets/images/piezas/bigotes.jpg';
import cajaDesague from '../assets/images/piezas/caja-desague.jpg';
import carrocerias from '../assets/images/piezas/carrocerias.jpg';
import cizalla from '../assets/images/piezas/cizalla.jpg';
import defensas from '../assets/images/piezas/defensas.jpg';
import ductos from '../assets/images/piezas/ductos.jpg';
import guardas from '../assets/images/piezas/guardas.jpg';
import pisos from '../assets/images/piezas/pisos.jpg';
import plegadora from '../assets/images/piezas/plegadora.jpg';
import techoSilo from '../assets/images/piezas/techo-silo.jpg';
import tolvaAlmacenamiento from '../assets/images/piezas/tolva-almacenamiento.jpg';
import tolvas from '../assets/images/piezas/tolvas.jpg';
import conos from '../assets/images/piezas/conos.jpg';
import soporteFoto from '../assets/images/trabajos/soporte-pintado.jpg';
import omegaFoto from '../assets/images/trabajos/omegas-galvanizadas.jpg';
import bandejaFoto from '../assets/images/trabajos/bandejas-inox.jpg';
import defensaFoto from '../assets/images/trabajos/defensas-lamina.jpg';
import perfilInoxFoto from '../assets/images/trabajos/perfiles-inox-ovalados.jpg';
import perfilPlegadoFoto from '../assets/images/trabajos/perfiles-plegados.jpg';
import piezasInoxFoto from '../assets/images/trabajos/piezas-inox-perforadas.jpg';
import procesoFoto from '../assets/images/trabajos/doblado-en-proceso.jpg';
import soporte3d from '../assets/images/piezas/soporte.jpg';
import omega3d from '../assets/images/piezas/omega.jpg';
import bandeja3d from '../assets/images/piezas/bandeja.jpg';
import defensa3d from '../assets/images/piezas/defensa-lamina.jpg';
import perfilInox3d from '../assets/images/piezas/perfil-inox.jpg';
import perfilPlegado3d from '../assets/images/piezas/perfil-plegado.jpg';
import tallerCizalla from '../assets/images/taller/taller-cizalla-adh.jpg';
import tallerGeneral from '../assets/images/taller/taller-general.jpg';
import tallerPlegadora from '../assets/images/taller/taller-plegadora-cnc.jpg';
import tallerPortada from '../assets/images/taller/taller-portada.jpg';

/**
 * Fuente única de imágenes del sitio.
 *
 * tipo 'render': imagen 3D propia; se muestra con la etiqueta "Imagen ilustrativa".
 * tipo 'foto':   fotografía real de un trabajo de MG; se muestra sin etiqueta.
 *
 * Para publicar una foto real: reemplaza el archivo en src/assets/images/piezas/,
 * cambia `tipo` a 'foto' y actualiza `alt`. Todo el sitio se actualiza solo.
 */
export interface Imagen {
  src: ImageMetadata;
  alt: string;
  tipo: 'render' | 'foto';
}

export const imagenes = {
  tallerPortada: {
    src: tallerPortada,
    alt: 'Plegadora CNC Monteguez en el taller de MG en Chimita, Girón',
    tipo: 'foto',
  },
  tallerPlegadora: {
    src: tallerPlegadora,
    alt: 'Plegadora CNC Monteguez del taller de MG, con pantalla de control y lámina lista para doblar',
    tipo: 'foto',
  },
  tallerCizalla: {
    src: tallerCizalla,
    alt: 'Cizalla ADH del taller de MG, con brazos de apoyo y panel de control',
    tipo: 'foto',
  },
  tallerGeneral: {
    src: tallerGeneral,
    alt: 'Vista general del taller de MG con la plegadora CNC y la cizalla',
    tipo: 'foto',
  },
  plegadora: {
    src: plegadora,
    alt: 'Lámina de acero inoxidable doblándose entre el punzón y la matriz en V de una plegadora',
    tipo: 'render',
  },
  cizalla: {
    src: cizalla,
    alt: 'Lámina apoyada en la mesa de una cizalla, bajo los pisadores y la cuchilla de corte',
    tipo: 'render',
  },
  defensas: {
    src: defensas,
    alt: 'Defensa frontal para camión en acero inoxidable pulido, con exploradoras, luces ámbar y espacio para la placa',
    tipo: 'render',
  },
  bigotes: {
    src: bigotes,
    alt: 'Lote de bigotes y esquineros metálicos doblados para carrocería',
    tipo: 'render',
  },
  pisos: {
    src: pisos,
    alt: 'Paneles de piso en lámina alfajor antideslizante con omegas de refuerzo para furgón',
    tipo: 'render',
  },
  carrocerias: {
    src: carrocerias,
    alt: 'Omegas, guardabarros, escuadra perforada y perfiles doblados para carrocería',
    tipo: 'render',
  },
  tolvas: {
    src: tolvas,
    alt: 'Tolva piramidal en acero inoxidable con refuerzos, brida de descarga y estructura de soporte',
    tipo: 'render',
  },
  tolvaAlmacenamiento: {
    src: tolvaAlmacenamiento,
    alt: 'Tolva cilíndrica de almacenamiento con fondo cónico, estructura de soporte y escalera',
    tipo: 'render',
  },
  techoSilo: {
    src: techoSilo,
    alt: 'Techo cónico de silo armado por gajos de lámina, con pestañas atornilladas y cumbrera',
    tipo: 'render',
  },
  cajaDesague: {
    src: cajaDesague,
    alt: 'Caja de desagüe en acero inoxidable empotrada en el piso, con rejilla y canastilla perforada',
    tipo: 'render',
  },
  ductos: {
    src: ductos,
    alt: 'Ducto cuadrado con codo de 90 grados, transición y tramo rectangular con bridas',
    tipo: 'render',
  },
  guardas: {
    src: guardas,
    alt: 'Guarda de seguridad en lámina perforada con marco y tapa plegada para transmisión de poleas',
    tipo: 'render',
  },
  bajoPlano: {
    src: bajoPlano,
    alt: 'Pieza doblada en acero inoxidable sobre su plano técnico, junto a un calibrador',
    tipo: 'render',
  },
  conos: {
    src: conos,
    alt: 'Cono con bridas, boca de descarga y cono excéntrico en lámina',
    tipo: 'render',
  },
  soporteFoto: {
    src: soporteFoto,
    alt: 'Soporte metálico amarillo fabricado por MG, con base plegada y dos orejas perforadas',
    tipo: 'foto',
  },
  omegaFoto: {
    src: omegaFoto,
    alt: 'Lote de omegas galvanizadas sobre la mesa del taller de MG',
    tipo: 'foto',
  },
  bandejaFoto: {
    src: bandejaFoto,
    alt: 'Dos bandejas en acero inoxidable con perforaciones circulares fabricadas por MG',
    tipo: 'foto',
  },
  defensaFoto: {
    src: defensaFoto,
    alt: 'Defensas en lámina con puntas plegadas, junto a perfiles galvanizados en el taller de MG',
    tipo: 'foto',
  },
  perfilInoxFoto: {
    src: perfilInoxFoto,
    alt: 'Tres perfiles en acero inoxidable con aberturas ovaladas fabricados por MG',
    tipo: 'foto',
  },
  perfilPlegadoFoto: {
    src: perfilPlegadoFoto,
    alt: 'Perfiles especiales en lámina gruesa vistos por el extremo, con quiebre de encaje',
    tipo: 'foto',
  },
  piezasInoxFoto: {
    src: piezasInoxFoto,
    alt: 'Lote de piezas en inoxidable brillante, dobladas y perforadas',
    tipo: 'foto',
  },
  procesoFoto: {
    src: procesoFoto,
    alt: 'Operario de MG doblando una lámina en la plegadora',
    tipo: 'foto',
  },
  soporte3d: {
    src: soporte3d,
    alt: 'Modelo 3D de soporte con base plegada y orejas perforadas',
    tipo: 'render',
  },
  omega3d: {
    src: omega3d,
    alt: 'Modelo 3D de perfiles omega galvanizados',
    tipo: 'render',
  },
  bandeja3d: {
    src: bandeja3d,
    alt: 'Modelo 3D de bandejas en inoxidable con perforaciones',
    tipo: 'render',
  },
  defensa3d: {
    src: defensa3d,
    alt: 'Modelo 3D de defensa en lámina con puntas plegadas y aberturas',
    tipo: 'render',
  },
  perfilInox3d: {
    src: perfilInox3d,
    alt: 'Modelo 3D de perfiles en inoxidable con aberturas ovaladas',
    tipo: 'render',
  },
  perfilPlegado3d: {
    src: perfilPlegado3d,
    alt: 'Modelo 3D de perfiles especiales plegados',
    tipo: 'render',
  },
} satisfies Record<string, Imagen>;

export type ImagenId = keyof typeof imagenes;

export interface Producto {
  titulo: string;
  resumen: string;
  href: string;
  imagen: ImagenId;
  linea: 'Carrocerías' | 'Agroindustria' | 'Industrial';
}

export const productos: Producto[] = [
  {
    titulo: 'Defensas metálicas',
    resumen: 'Frontales, traseras y laterales para vehículos de carga y furgones.',
    href: '/defensas-metalicas-carrocerias',
    imagen: 'defensas',
    linea: 'Carrocerías',
  },
  {
    titulo: 'Pisos para furgón',
    resumen: 'Lámina alfajor o lisa, con omegas y refuerzos para soportar carga.',
    href: '/pisos-metalicos-furgones',
    imagen: 'pisos',
    linea: 'Carrocerías',
  },
  {
    titulo: 'Bigotes y remates',
    resumen: 'Remates, esquineros y protectores de borde con la misma medida en todo el lote.',
    href: '/bigotes-carrocerias',
    imagen: 'bigotes',
    linea: 'Carrocerías',
  },
  {
    titulo: 'Componentes de carrocería',
    resumen: 'Omegas, perfiles, enchapes y guardabarros listos para montar.',
    href: '/componentes-carrocerias-metalicas-santander',
    imagen: 'carrocerias',
    linea: 'Carrocerías',
  },
  {
    titulo: 'Tolvas de proceso',
    resumen: 'Cónicas y piramidales para granos, dosificación y descarga de material.',
    href: '/fabricacion-tolvas-metalicas-santander',
    imagen: 'tolvas',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Tolvas de almacenamiento',
    resumen: 'Para granos, concentrado e insumos, con cono, estructura y descarga.',
    href: '/tolvas-almacenamiento-agroindustria',
    imagen: 'tolvaAlmacenamiento',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Techos para silo',
    resumen: 'Gajos con pestañas dobladas, anillo y cumbrera, para montaje o reposición.',
    href: '/techos-para-silos',
    imagen: 'techoSilo',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Cajas de desagüe',
    resumen: 'En inoxidable, con rejilla y canastilla, para plantas de sacrificio de pollo.',
    href: '/cajas-desague-acero-inoxidable',
    imagen: 'cajaDesague',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Ductos',
    resumen: 'Cuadrados y rectangulares, con codos, transiciones y bridas a medida.',
    href: '/ductos-metalicos-industriales',
    imagen: 'ductos',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Conos y transiciones',
    resumen: 'Para descarga de tolvas y silos, embudos y cambios de sección.',
    href: '/conos-transiciones-metalicas',
    imagen: 'conos',
    linea: 'Agroindustria',
  },
  {
    titulo: 'Perfiles y omegas',
    resumen: 'Omegas, canales en U, ángulos y secciones especiales hasta 3,2 m.',
    href: '/perfiles-omegas-metalicos',
    imagen: 'omegaFoto',
    linea: 'Industrial',
  },
  {
    titulo: 'Guardas de seguridad',
    resumen: 'Protección de bandas, motores y partes móviles de la maquinaria.',
    href: '/guardas-industriales-metalicas',
    imagen: 'guardas',
    linea: 'Industrial',
  },
  {
    titulo: 'Piezas bajo plano',
    resumen: 'Desde tu DXF, DWG, PDF o una muestra física, por unidad o por lote.',
    href: '/piezas-metalicas-bajo-plano',
    imagen: 'bajoPlano',
    linea: 'Industrial',
  },
];
