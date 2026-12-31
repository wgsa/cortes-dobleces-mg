import type { ImagenId } from './galeria';
import type { PlanoId } from '../lib/planos-piezas';

/** Recorrido de una pieza: plano, modelo 3D y, si existe, foto del trabajo terminado. */
export interface Pieza {
  titulo: string;
  texto: string;
  plano: PlanoId;
  /** Render que se ve antes de cargar el modelo */
  render: ImagenId;
  /** Archivo en public/modelos */
  modelo: string;
  foto?: ImagenId;
  /** Ruta de la ficha de producto donde se muestra */
  href: string;
}

export const piezas = {
  soporte: {
    titulo: 'Soporte con orejas perforadas',
    texto: 'Base plegada y dos orejas con agujero pasante, unidas y pintadas.',
    plano: 'soporte',
    render: 'soporte3d',
    modelo: 'soporte',
    foto: 'soporteFoto',
    href: '/piezas-metalicas-bajo-plano',
  },
  omega: {
    titulo: 'Omega galvanizada',
    texto: 'Cuatro dobleces repetidos en todo el largo, con la misma medida en cada pieza.',
    plano: 'omega',
    render: 'omega3d',
    modelo: 'omega',
    foto: 'omegaFoto',
    href: '/perfiles-omegas-metalicos',
  },
  bandeja: {
    titulo: 'Bandeja en inoxidable',
    texto: 'Bordes con retorno y perforaciones circulares para montaje.',
    plano: 'bandeja',
    render: 'bandeja3d',
    modelo: 'bandeja',
    foto: 'bandejaFoto',
    href: '/piezas-metalicas-bajo-plano',
  },
  defensa: {
    titulo: 'Defensa en lámina',
    texto: 'Frente plano, puntas plegadas y aberturas listas para luces y montaje.',
    plano: 'defensa',
    render: 'defensa3d',
    modelo: 'defensa',
    foto: 'defensaFoto',
    href: '/defensas-metalicas-carrocerias',
  },
  perfilInox: {
    titulo: 'Perfil en inoxidable con óvalos',
    texto: 'Aberturas ovaladas y pestañas de montaje en acabado brillante.',
    plano: 'perfilInox',
    render: 'perfilInox3d',
    modelo: 'perfil-inox',
    foto: 'perfilInoxFoto',
    href: '/componentes-carrocerias-metalicas-santander',
  },
  perfilPlegado: {
    titulo: 'Perfil especial plegado',
    texto: 'Sección en lámina gruesa con quiebre de encaje, según muestra o plano.',
    plano: 'perfilPlegado',
    render: 'perfilPlegado3d',
    modelo: 'perfil-plegado',
    foto: 'perfilPlegadoFoto',
    href: '/perfiles-omegas-metalicos',
  },
  ducto: {
    titulo: 'Ducto cuadrado con codo',
    texto: 'Tramo y codo de 90° con bridas atornilladas.',
    plano: 'ducto',
    render: 'ductos',
    modelo: 'ducto',
    href: '/ductos-metalicos-industriales',
  },
  cono: {
    titulo: 'Cono con bridas',
    texto: 'Se corta el desarrollo, se conforma y se cierra en una sola costura.',
    plano: 'cono',
    render: 'conos',
    modelo: 'cono',
    href: '/conos-transiciones-metalicas',
  },
  tolvaAlmacenamiento: {
    titulo: 'Tolva de almacenamiento',
    texto: 'Cuerpo por anillos, cono de descarga y estructura.',
    plano: 'tolvaAlmacenamiento',
    render: 'tolvaAlmacenamiento',
    modelo: 'tolva-almacenamiento',
    href: '/tolvas-almacenamiento-agroindustria',
  },
  techoSilo: {
    titulo: 'Techo de silo por gajos',
    texto: 'Gajos iguales con pestañas atornilladas, anillo y cumbrera.',
    plano: 'techoSilo',
    render: 'techoSilo',
    modelo: 'techo-silo',
    href: '/techos-para-silos',
  },
} satisfies Record<string, Pieza>;

export type PiezaId = keyof typeof piezas;
export const piezasDe = (href: string) => (Object.keys(piezas) as PiezaId[]).filter((id) => piezas[id].href === href);
/** Piezas con foto de un trabajo real, en el orden en que se muestran */
export const conFoto = (Object.keys(piezas) as PiezaId[]).filter((id) => 'foto' in piezas[id]);
