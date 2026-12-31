[← Lidlomix Pro](../README.md)　|　[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · **Français** · [Italiano](it.md) · [Español](es.md)

# Comment fonctionne Lidlomix Pro

**Monsieur Cuisine Connect · état au 31 décembre 2026**

Lidlomix Pro est une application Android indépendante destinée à certains appareils Connect. Cette page présente le comportement observable de l’application et les essais réalisés par son auteur. Le code source reste privé. Les exemples décrivent une version de test et ne constituent pas une spécification d’API publique.

## Composants et responsabilités

| Composant | Rôle | Point à vérifier séparément |
| --- | --- | --- |
| Écran d’accueil du Connect | Permet de choisir entre l’application Monsieur Cuisine d’origine et Pro. | L’affichage du menu confirme le chargement de l’interface. La réception des mesures demande une vérification distincte. |
| Lidlomix Pro | L’application, écrite en Rust, interroge une base SQLite locale pour afficher les résultats utiles à chaque écran. Le moteur de recettes suit les étapes. | Le catalogue installé fonctionne hors ligne. Le téléchargement des mises à jour nécessite une connexion internet. |
| Téléphone Android | Lit et vérifie la recette au format JSON, puis la transmet au Connect associé via le réseau Wi-Fi local. | Le téléchargement de l’application et l’association utilisent deux codes QR distincts. La recette arrive sous forme de brouillon. |
| Module Connect | Relie Pro au matériel et fournit notamment le poids, la température et l’état du couvercle. | Pour comparer deux essais, relever le modèle et les versions de l’application d’origine (MC), de Pro et du module. |
| Installateur USB et diagnostic | L’installateur Windows vérifie la compatibilité et installe le paquet. Le diagnostic recueille aussi les résultats des tentatives infructueuses. | Une fois les fichiers écrits, il reste à vérifier le fonctionnement après redémarrage. |

[Architecture de l’application](https://headlost.github.io/blog-lidlomix-pro/fr/technika.html) · [Catalogue et importation](https://headlost.github.io/blog-lidlomix-pro/fr/poczatki.html) · [Historique des versions](https://headlost.github.io/blog-lidlomix-pro/fr/aktualizacje.html)

**Versions.** Pro et l’installateur USB partagent le même numéro de version. Le module Connect, l’application mobile et les bases de recettes ont chacun leur propre numéro. Une mise à jour de Pro depuis le robot laisse le module Connect inchangé.

## De la recette à l’exécution

1. **Préparation.** Si vous utilisez ChatGPT, vous transmettez la photo ou le texte à ce service. Vérifiez les quantités et enregistrez la recette au format JSON. Vous pouvez consulter le catalogue installé sans ChatGPT.
2. **Transfert.** Le téléphone associé envoie la recette au Connect. Vous pouvez la relire dans les brouillons du robot. La réception du fichier ne lance aucun programme.
3. **Exécution.** Une consigne attend une confirmation. La pesée distingue le poids cible de la mesure instantanée. Une étape programmée possède ses propres réglages de durée, de température, de vitesse et de sens de rotation.

### Exemple de transition entre deux états

Le **poids cible est de 500 g**. Après tarage, la balance simulée affiche 0 g, puis 500 g une fois la charge ajoutée. Cinq secondes plus tard, la pesée reste en attente. Une pause suivie d’une reprise conserve la mesure. La confirmation fait passer au programme suivant, qui attend un appui sur la touche de démarrage. La vitesse simulée du moteur est toujours nulle.

## Vérification locale

**31 décembre 2026 · Pro 0.33.3 · Windows.** Les 31 tests du moteur de recettes et les cinq tests sélectionnés dans l’application ont réussi. Voici quelques exemples. L’émetteur et le récepteur tournaient sur le même ordinateur. Aucun téléphone ni robot physique n’a participé à cette série.

| Cas | Résultat observé |
| --- | --- |
| Coller un bloc JSON valide, puis deux blocs à la fois | L’application a accepté la recette unique et refusé la saisie ambiguë. |
| Omettre un réglage obligatoire du programme | Le moteur a rejeté l’étape incomplète. |
| Envoyer deux fois la même recette | Un seul brouillon est resté dans la liste. Une fois ce brouillon retiré, l’application a de nouveau accepté la recette. |
| Essayer une association invalide, puis associer correctement les appareils et transférer la recette | Le premier essai a échoué. Le second a produit un brouillon avec la photo, les ingrédients et les étapes. |
| Confirmer deux fois la même consigne | La première confirmation a fait passer de l’étape 1 à l’étape 2. La seconde a laissé la recette à l’étape 2. |
| Appuyer sur Stop à la fin d’un programme | Après 30 secondes supplémentaires sur l’horloge simulée, le programme suivant n’avait pas démarré. |

## Observations sur les appareils

- **[B2 et C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/fr/lidlomix-pro-0-24-0.html).** Sur le B2, Pro a reçu les données du contrôleur. Lors d’un premier essai sur le C3, le compte à rebours avançait alors que la lame restait immobile. Lors d’un essai ultérieur, la personne devant le robot a confirmé cinq secondes de mélange suivies de l’arrêt du moteur.
- **[Interrogation de la balance du C3](https://headlost.github.io/blog-lidlomix-pro/fr/lidlomix-pro-0-24-0.html).** Nous avons mesuré 60 intervalles entre les demandes de poids avant la modification et 60 après. La moyenne est passée de 641 à 120 ms. Plusieurs demandes peuvent renvoyer la même valeur. Ces chiffres ne permettent de déduire ni la précision de la balance ni la latence du capteur.
- **[USB et Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/fr/#instalacja).** Les résultats sur appareil pour cette combinaison restent à confirmer. Les observations antérieures portent sur les exemplaires B2 et C3 testés. Le paquet Connect ne prend pas en charge le Smart.

## Partager une observation

Sur le [forum](https://headlost.github.io/blog-lidlomix-pro/fr/spolecznosc.html), indiquez le modèle, les versions de MC, Pro et Connect, l’action, le résultat attendu et le résultat obtenu. Distinguez l’affichage du comportement observé sur le robot. Omettez les numéros de série, les données de compte, les noms de réseaux et les codes QR. Envoyez les rapports via l’outil de diagnostic de l’espace testeurs. Évitez de les publier dans les tickets publics de GitHub.
