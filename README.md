#  AutoCandid - Le Bot de Recherche d'Alternance

La recherche d'alternance est un processus long et répétitif. Pour gagner du temps et optimiser mon organisation, j'ai développé **AutoCandid**, un outil en Python qui automatise la veille et le suivi des candidatures.

##  Fonctionnalités
- **Scraping multi-sources :** Récupère automatiquement les annonces sur France Travail, Adzuna, Welcome to the Jungle, HelloWork et Remotive.
- **Filtres intelligents :** Cible précisément les offres en Cybersécurité, Data et IA grâce à des recherches larges optimisées pour éviter les blocages (anti-bots).
- **Dashboard Interactif :** Génère un tableau de bord local en HTML/CSS/JS permettant de trier les offres et de changer leur statut (`À faire`, `Postulé`, `Entretien`, `Refusé`, `Favori`).
- **Détection des nouveautés :** Compare les nouvelles recherches avec l'historique (fichier JSON) pour n'afficher que les offres inédites.

## Technologies utilisées
- **Python :** `requests`, `selenium`, `json`
- **Web :** Génération dynamique de HTML, CSS (Grid/Variables), JavaScript Vanilla pour l'interactivité.
- **Automatisation :** Configuration de navigateurs indétectables pour contourner les protections Cloudflare.
