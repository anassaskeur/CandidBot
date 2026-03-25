🤖 AutoCandid - Le Bot de Recherche d'Alternance

En pleine recherche d'alternance en Cybersécurité, Data et IA, je me suis vite heurté à un problème que beaucoup d'étudiants connaissent : la perte de temps. Aller tous les matins sur 10 sites carrières différents, scroller, postuler un à un, et essayer de suivre l'avancement sur un tableau Excel qui finit par prendre la poussière... C'est long et épuisant.

Pour gagner du temps et optimiser mon organisation, j'ai décidé de coder mon propre bot : AutoCandid, un outil en Python qui automatise la veille et génère un tableau de bord web interactif.

✨ Fonctionnalités

Scraping multi-sources : Récupère automatiquement les annonces sur France Travail, Adzuna, Welcome to the Jungle, HelloWork et Remotive.

Filtres intelligents : Cible précisément les offres en Cybersécurité, Data et IA grâce à des recherches larges optimisées pour éviter les blocages (anti-bots).

Dashboard Interactif : Génère un tableau de bord local en HTML/CSS/JS permettant de trier les offres et de changer leur statut (À faire, Postulé, Entretien, Refusé, Favori).

Détection des nouveautés : Compare les nouvelles recherches avec l'historique (fichier JSON) pour n'afficher que les offres inédites.

🛠️ Technologies utilisées

Python : requests, selenium, json

Web : Génération dynamique de HTML, CSS (Grid/Variables), JavaScript Vanilla pour l'interactivité.

Automatisation : Configuration de navigateurs pour contourner les protections.

🚧 État du projet (V1)

C'est une première version, et c'est ce qui est formateur ! Le bot a encore ses limites : il se fait parfois bloquer par les systèmes anti-bots de certains sites ou peine un peu sur des paginations complexes. Je l'améliore jour après jour. À terme, je compte intégrer ce script dans un guide complet pour aider d'autres étudiants à gagner du temps dans leurs recherches.

🚀 Comment l'utiliser chez vous ?

1. Prérequis et Clés API

Pour que le script fonctionne, vous devez avoir Python installé sur votre machine. Vous devrez également générer vos propres clés d'API gratuites :

A. France Travail :

Créez un compte développeur sur francetravail.io.

Créez une application et ajoutez-y l'API "Offres d'emploi v2".

Récupérez vos identifiants et remplacez TON_CLIENT_ID_FRANCE_TRAVAIL_ICI et TON_CLIENT_SECRET_FRANCE_TRAVAIL_ICI dans le script.

B. Adzuna :

Créez un compte sur developer.adzuna.com.

Enregistrez une nouvelle application pour obtenir vos clés.

Remplacez TON_APP_ID_ADZUNA_ICI et TA_CLE_API_ADZUNA_ICI dans le script.

2. Installation des modules

Ouvrez votre Invite de commandes (CMD) ou votre Terminal, et installez les bibliothèques Python requises en tapant cette commande :

pip install requests selenium


3. Lancer le bot

Placez-vous dans le dossier où se trouve le script via votre terminal. Par exemple, si le dossier est sur votre bureau :

cd Bureau\Nom_De_Votre_Dossier


Puis lancez la commande suivante :

py autocandid_github.py


(⚠️ N'oubliez pas de fermer toutes vos fenêtres de navigateur avant de lancer le script, pour laisser le champ libre au robot).

4. Suivre ses candidatures

Une fois le script terminé, double-cliquez simplement sur le fichier mes_offres.html généré dans votre dossier pour ouvrir votre tableau de bord de suivi personnel ! 🎉
