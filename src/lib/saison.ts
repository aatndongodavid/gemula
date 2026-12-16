// Période des fêtes (src/data/site.json, clé « noel »).
import site from '@data/site.json';

const debut = new Date(`${site.noel.debut}T00:00:00+01:00`);
const fin = new Date(`${site.noel.fin}T23:59:59+01:00`);

export const finNoel = fin.toISOString();

export function enSaisonNoel(now = new Date()): boolean {
  return now >= debut && now <= fin;
}
