// Texte alternatif lisible pour une capture d'écran de galerie, déduit du nom de fichier.
const labels: Record<string, string> = {
  dashboard: 'le tableau de bord',
  crm: 'le module de gestion de la relation client (CRM)',
  facturation: 'le module de facturation',
  analytique: "le module d'analytique prédictive",
  stock: 'la gestion des stocks',
  'pineapple-fonctions': 'les fonctions de l\'application (élections, annonces, covoiturage, marché, messagerie, cours et annales)',
  'pineapple-covoiturage': 'le covoiturage étudiant pour partager la course et diviser le prix du taxi',
  'pineapple-fetes': 'spécial fêtes de décembre, rentrer en famille en partageant le taxi entre étudiants certifiés, 750 FCFA par personne',
  'pineapple-resultats': 'en attendant les résultats du semestre, les annonces de la promo arrivent dès leur publication',
  'pineapple-gemula': 'campagne Pineapple × Gemula avec Lydia Kwarissa, data analyst de l\'équipe Gemula'
};

export function galleryAlt(src: string, title: string, index: number): string {
  const name = src.split('/').pop()?.replace(/\.[a-z]+$/i, '').toLowerCase() ?? '';
  const label = labels[name];
  if (!label) return `Capture d'écran ${index + 1} de ${title}`;
  return name.startsWith('pineapple') ? `Visuel de présentation de ${title} : ${label}` : `Capture d'écran de ${title} : ${label}`;
}
