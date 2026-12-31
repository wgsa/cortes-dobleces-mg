# Imágenes del sitio

## Qué hay publicado

Las imágenes de piezas y procesos son renders 3D propios. No provienen de clientes ni de
competidores y se muestran con la etiqueta "Imagen ilustrativa". El escenario se puede
regenerar con Blender:

```bash
blender -b -P scripts/render_piezas.py -- tolvas salida.png 1600 1200 96
```

Las fotos de `src/assets/images/taller/` son reales (taller MG, octubre de 2026), recortadas y
con ajuste de luz y color. Se muestran sin etiqueta.

Las de `src/assets/images/trabajos/` también son reales (trabajos de MG, diciembre de 2026).

## Galería plano, modelo 3D y producto final

Cada pieza se define en `src/data/piezas.ts` y se muestra con `GaleriaPieza.astro`:

- **Plano:** dibujo SVG en `src/lib/planos-piezas.ts`.
- **Modelo 3D:** archivo `.glb` en `public/modelos/`, exportado con el mismo script:
  `blender -b -P scripts/render_piezas.py -- cono public/modelos/cono.glb 1 1 1`
- **Producto final:** campo `foto`. Faltan ductos, conos, tolva de almacenamiento y techo de
  silo: al agregar su foto aparece solo el tercer paso.

## Cómo reemplazar un render por una foto real

1. Guarda la foto (horizontal, mínimo 1600 px de ancho) en `src/assets/images/piezas/`
   con el mismo nombre, por ejemplo `defensas.jpg`.
2. En `src/data/galeria.ts`, cambia `tipo: 'render'` por `tipo: 'foto'` y ajusta `alt`.
3. Ejecuta `pnpm build`. La foto cambia en todas las páginas y la etiqueta desaparece.

## Fotos por tomar en el taller

| Archivo | Toma |
|---|---|
| `plegadora.jpg` | Lámina a medio doblar, vista en diagonal desde el frente. Es la imagen de portada |
| `cizalla.jpg` | Lámina en la mesa, con pisadores y cuchilla visibles |
| `defensas.jpg` | Defensa terminada, completa y sobre piso limpio |
| `bigotes.jpg` | Lote apilado, para mostrar que todas las piezas son iguales |
| `pisos.jpg` | Lámina alfajor con luz lateral, para que se note el relieve |
| `carrocerias.jpg` | Omegas, guardabarros y perfiles agrupados |
| `tolvas.jpg` | Tolva completa, con una persona o herramienta como escala |
| `tolva-almacenamiento.jpg` | Tolva instalada, de cuerpo entero |
| `techo-silo.jpg` | Gajos en taller o techo armado |
| `caja-desague.jpg` | Caja con rejilla y canastilla, antes de instalar |
| `ductos.jpg` | Ducto cuadrado con codo o transición, mostrando la unión |
| `conos.jpg` | Cono terminado, de cuerpo entero |
| `guardas.jpg` | Guarda instalada en la máquina |
| `bajo-plano.jpg` | Pieza terminada sobre su plano (sin datos del cliente visibles) |

Usa luz natural o de portón abierto, limpia el lente, fotografía en horizontal y despeja
el fondo. Pide permiso a cualquier persona reconocible.

## Fotos de clientes: candidatas que requieren autorización

Que MG haya fabricado componentes no le da derechos sobre las fotos del cliente. Antes de
publicar una, pide autorización escrita y confirma qué parte fabricó MG.

| Cliente | Fuente revisada | Material útil |
|---|---|---|
| Furgoriente | furgoriente.com, instagram.com/furgoriente | Furgón de carga seca; interior de furgón frigorífico con piso y zócalos |
| Innovameq | innovameq.com/proyectos.html | Fotos de taller: portafiltros, separadores de vahos, evaporadores en inoxidable |
| Adipack | adipack.com.co | Envasadora aséptica y esterilizador UHT (son banners con texto: pedir originales) |
| Enthos | enthos.co | Solo render de planta y proceso; no muestra piezas metálicas |
| Lujos La Carolina | instagram.com/lujoslacarolina | Defensas en inoxidable para Kenworth, Kodiak y NPR (miniaturas y videos con texto: pedir originales) |

No se encontró sitio oficial con material utilizable de Traitanques,
Agremat, Agremax, Anditrailers, American Trailers ni Frenosander. Pide las fotos directamente.

Mensaje sugerido:

> Hola, somos Cortes y Dobleces MG. Estamos actualizando nuestra página web y nos gustaría
> mostrar trabajos en los que participamos con ustedes. ¿Nos autorizan a publicar en
> cortesydoblecesmg.com fotos de [producto], mencionando a [empresa] como cliente? Si tienen
> las fotos originales, nos ayudaría mucho recibirlas por este medio.

## Ficha de Google

En la vista pública sin sesión no aparecieron fotos del taller ni de piezas terminadas, solo
un video de la calle. Conviene subir allí las mismas fotos de la tabla anterior.
