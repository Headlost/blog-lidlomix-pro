[Polski](pl.md) · [English](en.md) · [Deutsch](de.md) · **Français** · [Italiano](it.md) · [Español](es.md)

# Comment fonctionne Lidlomix Pro

**[Site de Lidlomix Pro](https://lidlomixpro.zakai.eu/fr/)** · [Les débuts du projet](https://headlost.github.io/blog-lidlomix-pro/fr/poczatki.html) · [Archives des versions](https://headlost.github.io/blog-lidlomix-pro/fr/aktualizacje.html)

Lidlomix Pro est une application indépendante pour certains modèles du robot de cuisine Monsieur Cuisine Connect. Je voulais suivre une recette du carnet familial aussi facilement qu’une recette intégrée au robot. Il fallait donc afficher à chaque étape la consigne et les réglages du programme.

## Au démarrage du Connect

Le Connect fonctionne sous Android. Un écran d’accueil permet de choisir entre l’application d’origine de Monsieur Cuisine et Pro. Les deux sont installées sur le même appareil. J’ai écrit en **Rust** l’interface de Pro et le moteur qui suit la progression de la recette. Ce moteur mémorise l’étape en cours et détermine ce qui doit s’afficher ensuite, par exemple une consigne, la balance ou un programme.

La mémoire vive des anciens modèles Connect est limitée. Le catalogue est donc stocké dans une base de données **SQLite** locale. Si vous cherchez un gâteau, l’application charge uniquement les résultats utiles à l’affichage. Les recettes enregistrées restent accessibles hors ligne.

[Les débuts sur le Connect B2](https://headlost.github.io/blog-lidlomix-pro/fr/technika.html)

## Du carnet au catalogue

Vous pouvez demander à ChatGPT de lire une photo de la page. La photo est alors envoyée à ce service. Vérifiez les ingrédients et les quantités, puis enregistrez la recette dans un fichier **JSON**. Chaque étape peut préciser la durée, la température, la vitesse et le sens de rotation. Pro affiche ainsi les réglages correspondants à l’ouverture du programme.

L’application du téléphone Android vérifie le fichier et l’envoie au robot associé via le réseau Wi-Fi local. Le premier code QR du Connect sert à télécharger l’application, le second à associer les appareils. La recette arrive sous forme de brouillon à vérifier et à enregistrer. La réception du fichier ne lance aucun programme.

## Comment Pro utilise la balance

La deuxième étape de la recette des petits carrés de l’Avent prévoit **200 g d’amandes**. Cette quantité figure dans la recette et s’affiche immédiatement. Le module Connect lit le poids mesuré par la balance. Après la tare, celle-ci indique 0 g et la quantité demandée reste à 200 g.

[![Premier essai sur le Connect, interface en polonais. La balance indique 0 g et la recette prévoit 200 g d’amandes.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/fr/waga-i-przepisy.html#wazenie)

Une fois le poids confirmé, le moteur passe à l’étape suivante. Au moment de mélanger, Pro affiche les réglages et attend que vous lanciez le programme. Le module Connect fournit également la température et l’état du couvercle. Je vérifie sur le robot comment il réagit à la commande.

## Installation et mises à jour

Le programme d’installation USB pour Windows vérifie la compatibilité et installe le paquet. Il porte le même numéro de version que Pro. Le module Connect, l’application mobile et les bases de recettes ont chacun leur propre version. Une mise à jour de Pro par Wi-Fi laisse le module Connect inchangé.

[Vérifier la compatibilité](https://lidlomixpro.zakai.eu/fr/#instalacja) · [Guide USB](https://headlost.github.io/blog-lidlomix-pro/fr/instalacja.html) · [Espace testeurs](https://lidlomixpro.zakai.eu/fr/#alfa)

## Comment je vérifie le fonctionnement

Sur ordinateur, je peux vérifier si un double appui fait sauter une étape. Sur le Connect, je compare aussi l’affichage aux mesures de la balance et au mouvement du moteur. Les comptes rendus ci-dessous distinguent ces essais. Consultez la page du projet pour la compatibilité actuelle de votre modèle.

**Monsieur Cuisine Connect · état au 31 décembre 2026**

<details>
<summary>Essais sur ordinateur et exemples</summary>

**31 décembre 2026 · Pro 0.33.3 · Windows.** Les 31 tests du moteur de recettes et les cinq tests sélectionnés dans l’application ont réussi. Voici quelques exemples. L’émetteur et le récepteur tournaient sur le même ordinateur. Aucun téléphone ni robot physique n’a participé à cette série.

| Cas | Résultat observé |
| --- | --- |
| Coller un bloc JSON valide, puis deux blocs à la fois | L’application a accepté la recette unique et refusé la saisie ambiguë. |
| Omettre un réglage obligatoire du programme | Le moteur a rejeté l’étape incomplète. |
| Envoyer deux fois la même recette | Un seul brouillon est resté dans la liste. Une fois ce brouillon retiré, l’application a de nouveau accepté la recette. |
| Essayer une association invalide, puis associer correctement les appareils et transférer la recette | Le premier essai a échoué. Le second a produit un brouillon avec la photo, les ingrédients et les étapes. |
| Confirmer deux fois la même consigne | La première confirmation a fait passer de l’étape 1 à l’étape 2. La seconde a laissé la recette à l’étape 2. |
| Appuyer sur Stop à la fin d’un programme | Après 30 secondes supplémentaires sur l’horloge simulée, le programme suivant n’avait pas démarré. |

Le **poids cible est de 500 g**. Après tarage, la balance simulée affiche 0 g, puis 500 g une fois la charge ajoutée. Cinq secondes plus tard, la pesée reste en attente. Une pause suivie d’une reprise conserve la mesure. La confirmation fait passer au programme suivant, qui attend un appui sur la touche de démarrage. La vitesse simulée du moteur est toujours nulle.

</details>

<details>
<summary>Observations sur les robots et état des essais</summary>

- **[B2 et C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/fr/lidlomix-pro-0-24-0.html).** Sur le B2, Pro a reçu les données du contrôleur. Lors d’un premier essai sur le C3, le compte à rebours avançait alors que la lame restait immobile. Lors d’un essai ultérieur, la personne devant le robot a confirmé cinq secondes de mélange suivies de l’arrêt du moteur.
- **[Interrogation de la balance du C3](https://headlost.github.io/blog-lidlomix-pro/fr/lidlomix-pro-0-24-0.html).** Nous avons mesuré 60 intervalles entre les demandes de poids avant la modification et 60 après. La moyenne est passée de 641 à 120 ms. Plusieurs demandes peuvent renvoyer la même valeur. Ces chiffres ne permettent de déduire ni la précision de la balance ni la latence du capteur.
- **[USB et Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/fr/#instalacja).** Les résultats sur appareil pour cette combinaison restent à confirmer. Les observations antérieures portent sur les exemplaires B2 et C3 testés. Le paquet Connect ne prend pas en charge le Smart.

</details>

## Partager une observation

Sur le [forum](https://headlost.github.io/blog-lidlomix-pro/fr/spolecznosc.html), indiquez le modèle, les versions de MC, Pro et Connect, l’action, le résultat attendu et le résultat obtenu. Distinguez l’affichage du comportement observé sur le robot. Omettez les numéros de série, les données de compte, les noms de réseaux et les codes QR. Envoyez les rapports via l’outil de diagnostic de l’espace testeurs. Évitez de les publier dans les tickets publics de GitHub.

---

Le code source de l’application et du programme d’installation reste privé. Ce document ne définit pas d’API publique.

[← Lidlomix Pro](../README.md) · [Site de Lidlomix Pro](https://lidlomixpro.zakai.eu/fr/)
