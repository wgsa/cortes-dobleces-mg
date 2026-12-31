import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import react from '@astrojs/react';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://cortesydoblecesmg.com',
  vite: {
    // Se cargan bajo demanda: prepararlas al arrancar evita el error 504 en desarrollo.
    optimizeDeps: { include: ['@google/model-viewer', 'animejs'] },
    plugins: [tailwindcss()]
  },

  integrations: [
    react(),
    sitemap({
      // Rutas antiguas que solo redirigen: no deben indexarse
      filter: (page) =>
        !/\/(corte-cnc-lamina|doblado-cnc-lamina|automotor-y-carrocerias|mapa-del-sitio)\/?$/.test(page),
    }),
  ]
});