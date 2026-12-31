import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const productsCollection = defineCollection({
  loader: glob({ base: './src/content/products', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    h1: z.string(),
    category: z.enum(['Carrocerías', 'Agroindustria', 'Industrial']),
    keywords: z.array(z.string()),
    seoSlug: z.string(),
  }),
});

export const collections = {
  products: productsCollection,
};
