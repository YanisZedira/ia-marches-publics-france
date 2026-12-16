# L'IA dans les marchés publics en France (2023-2026)

Jeu de données et script de l'étude **[« L'IA dans les marchés publics en 2026 »](https://yz-automation.fr/etude-ia-marches-publics-2026)**, publiée le 16 décembre 2026 par [YZ Automation](https://yz-automation.fr), agence d'automatisation IA à Paris.

## Résultats principaux

| Année (1er janvier au 15 décembre) | Consultations sur l'IA | Pour 10 000 avis de marché |
|---|---|---|
| 2023 | 23 | 2,5 |
| 2024 | 31 | 3,4 |
| 2025 | 52 | 5,7 |
| 2026 | 59 | 7,5 |

- La part de l'IA dans la commande publique a triplé en trois ans.
- En 2026, 53 % des consultations sur l'IA achètent de la formation ou du conseil, pas un outil.
- Les chatbots et l'IA générative passent de 4 à 9 consultations entre 2025 et 2026.
- Les collectivités deviennent le premier acheteur public d'IA (18 consultations en 2026 contre 9 en 2023).
- 49 % des consultations de 2026 viennent d'Île-de-France.

Analyse complète, graphiques et commentaires : https://yz-automation.fr/etude-ia-marches-publics-2026

## Contenu

- `data/ia-marches-publics-2023-2026.csv` : 165 consultations (séparateur `;`, UTF-8) : date de parution, acheteur, type d'acheteur, objet, catégorie, département, procédure, montant estimé HT quand il est publié.
- `scripts/extraire.py` : reproduit l'extraction depuis l'API open data du BOAMP (Python 3, sans dépendance).

## Méthode

- Source : [BOAMP, données ouvertes de la DILA](https://boamp-datadila.opendatasoft.com/explore/dataset/boamp/), avis de marché (`nature = APPEL_OFFRE`).
- Période : du 1er janvier au 15 décembre de chaque année, pour comparer des périodes identiques.
- Détection : objet contenant « intelligence artificielle », « IA », « IA générative », « chatbot », « agent conversationnel » ou « machine learning ».
- Doublons : une consultation republiée (même acheteur, même objet) n'est comptée qu'une fois.
- Limites : seul l'objet est lu ; les marchés publiés uniquement sur les plateformes des acheteurs ne figurent pas au BOAMP ; les montants sont des estimations des acheteurs, souvent des maximums d'accords-cadres.

## Licence et citation

Données dérivées du BOAMP, sous [Licence Ouverte 2.0 (Etalab)](https://www.etalab.gouv.fr/licence-ouverte-open-licence/). Reprise libre avec la mention :

> YZ Automation, « L'IA dans les marchés publics en 2026 », étude sur les données ouvertes du BOAMP, 16 décembre 2026, https://yz-automation.fr/etude-ia-marches-publics-2026

Contact presse : contact@yz-automation.fr
