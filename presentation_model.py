# Presentation content model. Edit this data to change the deck.

PRESENTATION_MODEL = {
 'title': 'Comprendre le développement informatique',
 'subtitle': 'Formation Product Owner — 3 heures',
 'date': '10/12/2026',
 'diagram_prompt_defaults': {
     'audience': 'Product Owners francophones travaillant sur des logiciels de gestion de laboratoires médicaux.',
     'rendering_instructions': """\
Crée un schéma pédagogique vectoriel éditable en français.
Style plat cohérent avec le deck : fond clair, bleu marine et bleu, accents sobres, bon contraste.
Préserve le sens et les libellés fournis sans les traduire ni les reformuler. Choisis librement la composition et le placement; évite les coordonnées fixes.
Retourne un SVG autonome en viewBox 0 0 640 420, avec des éléments enfants directs <rect>, <circle>, <line> et <text> (<title>/<desc> facultatifs).
Pas d’image raster, de groupe, de chemin, de filtre, de dégradé ni de ressource externe.
""",
 },
 'slides': [{
             'title': 'Comprendre le développement informatique',
             'speaker_notes': """\
Cette formation ne vise pas l'apprentissage du code. Elle vise le vocabulaire, les notions de base, la compréhension de l'architecture et le dialogue avec les équipes.
""",
             'minutes': 8,
             'type': 'cover'},
            {
             'title': 'Pourquoi cette formation ?',
             'points': ['comprendre les concepts techniques',
                        'avoir des bases de programation',
                        'être capable de dialoguer avec les développeurs',
                        'être capable de requeter basiquemetn une base de données'],
             'speaker_notes': """\
L'objectif est de rendre les échanges quotidiens plus précis.
Exemple : 'Ajouter Priorité clinique à la demande' peut être décrit comme une demande simple, mais elle peut toucher l'écran, l'API, la base de données, les trames HL7/ASTM, les tests et les migrations.
À la fin, les Product Owners pourront poser les bonnes questions : quelle couche est concernée ? quelles données sont modifiées ? quelle intégration est impactée ? quelle validation est nécessaire ?
""",
             'minutes': 2,
             },
            {'type': 'section_divider', 'title': 'Comment fonctionne un ordinateur ?'},
            {
             'title': "Une histoire simplifiée de l'informatique",
             'points': ['1936 :Machine de Turing',
                        '1940-50 :Premiers ordinateurs',
                        '1969 : Internet',
                        '1990+ : Applications Web'],
             'speaker_notes': """\
Turing propose un modèle théorique : une machine peut suivre des instructions sur des symboles.
Les premiers ordinateurs rendent possible l'exécution mécanique de ces instructions.
Internet permet aux machines de communiquer.
voici les ordres de grandeur: 1936 (bombe britaique) : 100-300 rotation/s, eniac (5000 addition/s, 200 octet); ibm system/360 1946 (1-3 Millions Istruction per second, 1Mo ram, ~20Mo); pc moderne (>100 milliard d'op/s, 256 Go ram, 3To)
Les applications web rendent ces capacités utilisables depuis un navigateur ou une interface utilisateur.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/history-timeline.svg',
                         'alt': 'Repères chronologiques de la machine théorique aux applications '
                                'web',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'Une histoire simplifiée de l'informatique'.
Intention : Repères chronologiques de la machine théorique aux applications web.
Contexte : 1936 : Machine de Turing; 1940-50 : Premiers ordinateurs; 1969 : Internet; 1990+ : Applications Web.
Libellés du schéma : 'QUATRE REPÈRES DE L'HISTOIRE INFORMATIQUE' ; '1936' ; 'Machine' ; 'de Turing' ; '1940–50' ; 'Premiers' ; 'ordinateurs' ; '1969' ; 'Internet' ; '1990+' ; 'Applications' ; 'Web' ; 'Du calcul théorique aux services accessibles par navigateur.'.
""",
                         },
             'pictures' : ['resources/Alan_Turing.jpg','resources/turing_Bombe.jpg','resources/eniac.jpg',]
             },
            {
             'title': 'Le modèle simplifié : une Machine de Turing',
             'message': "Un ordinateur exécute une séquence d'instructions",
             'points': ['ENTRÉES : données connues',
                        'MACHINE : Lire • Décider • Calculer • Écrire',
                        "SORTIE : nouvelles données"],
             'speaker_notes': """\
Le schéma simplifie volontairement. Une machine de Turing sait lire une instruction, agir selon son état, écrire ou modifier une donnée, puis passer à l'instruction suivante.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/turing-machine.svg',
                         'alt': 'Entrées, machine exécutant le programme et sortie confirmée',
                         'state': 'reviewed',
                         'prompt': """\
Intention : Entrées, machine exécutant le programme en boucle et sortie.
Contexte : ENTRÉES; MACHINE : boucle sur Lire • Décider • Calculer • Écrire; SORTIES.
Libellés du schéma : 'UNE MACHINE LIT, AGIT ET PRODUIT' ; 'ENTRÉE' ; 'PROGRAMME' ; 'Lire' ; 'Décider · Écrire' ; 'instruction suivante' ; 'SORTIE' ; 'Le résultat dépend des instructions exécutées.'.
""",
                         }},
            {
             'title': 'Les quatre composants essentiels',
             'message': 'CPU, RAM, disque et réseau ont des rôles complémentaires',
             'points': ['CPU : Exécute les instructions',
                        'RAM : Mémoire temporaire rapide',
                        'DISQUE : Données persistantes',
                        'RÉSEAU : Échange entre machines'],
             'speaker_notes': """\
CPU : unité de calcul. RAM : espace de travail rapide mais temporaire. Disque : stockage durable. Réseau : liaison avec les autres machines ou systèmes.
Analogie : une paillasse de laboratoire. Le CPU traite, la RAM contient les éléments immédiatement utiles, le disque est l'archivage, le réseau correspond aux tubes ou systèmes qui transportent les demandes.
Pour Lab Composer installé en interne : l'application peut s'exécuter sur des serveurs de l'établissement, avec accès réseau aux instruments, IFT ou HL7.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/computer.svg',
                         'alt': 'Rôles du processeur, de la mémoire, du disque et du réseau',
                         'state': 'reviewed',
                         'prompt': """\
Contexte : CPU : Exécute les instructions; RAM : Mémoire temporaire rapide; DISQUE : Données persistantes; RÉSEAU : Échange entre machines.
le CPU est central accède aux autre composant, le réseaux permettant de communiquer avec d'autre ordinateur
""",
                         }},
            {'type': 'section_divider', 'title': "Qu'est-ce qu'un programme ?"},
            {
             'title': "Qu'est-ce qu'un programme ?",
             'message': "Une suite d'instructions lisible par une machine",
             'points': ["Un programme est une suite d'instructions ordonnée.",
                        "Lire une donnée",
                        "Modifier une données",
                        "Enregistrer une donnée",
                        "Afficher une donnée",
                        "etc..."],
             'speaker_notes': """\
Un programme est une suite d'instructions ordonnée.
Le langage humain et le code sont différents : le code décrit précisément les actions que l'application doit réaliser.
""",
             'minutes': 4,
             },
            {
             'title': 'Les variables : des données nommées',
             'message': "Une variable nomme une zone mémoire et conserve une valeur pendant l'exécution",
             'points': ['Id =P-10452',
                        'Nom = "Dupont"',
                        'Priorité = "Urgente"'],
             'speaker_notes': """\
Une variable est une zone où le programme conserve une donnée. Elle possède un nom lisible et une valeur.
PatientId contient l'identifiant du patient. Nom contient le nom. Priorité contient 'urgente' ou une autre valeur métier.
Les règles peuvent utiliser ces variables : si la priorité est urgente, appliquer la validation appropriée.
Dans le modèle de données, ces valeurs peuvent ensuite être enregistrées dans MariaDB.
""",
             'minutes': 4,
             },
            {
             'title': 'Les conditions : suivre une règle',
             'points': ["Une condition permet d'appliquer une règle et de conditionner une action en fonction du résutalt.",
                        'SI : patient existe',
                        'ALORS : Passer la priorité en "Urgent"',
                        "SINON : Afficher l'erreur"],
             'speaker_notes': """\
Une condition permet d'appliquer une règle et de conditionner une action en focntion du résutalt.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/condition.svg',
                         'alt': 'Branche SI, ALORS et SINON selon la présence du patient',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'Les conditions : suivre une règle'.
Intention : Branche SI, ALORS et SINON selon la présence du patient.
Contexte : SI : patient existe; ALORS : Passer la priorité en "Urgent"; SINON : Afficher l'erreur.
Libellés du schéma : 'UNE CONDITION CHOISIT UNE VOIE' ; 'SI' : 'patient existe ?' ; 'ALORS' : 'Passer la priorité en "Urgent"' ; 'SINON' : 'Afficher l'erreur'.
""",
                         }},
            {
             'title': 'Les boucles : répéter les instructions',
             'message': 'Une boucle traite chaque élément de la liste',
             'points': ['Pour chaque analyse : NA, TP, Rh',
                        'résultat : Valider le résulat'],
             'speaker_notes': """\
Une boucle répète une action pour chaque élément d'une liste.
Plus la liste contient d'éléments, plus le traitement demande du temps. Le coût peut aussi augmenter si chaque analyse déclenche une validation externe ou un appel réseau.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/loop.svg',
                         'alt': 'Traitement répété de chaque analyse',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'Les boucles : répéter les instructions'.
Intention : Traitement répété de chaque analyse.
Contexte : Pour chaque analyse : NA, TP, Rh; résultat : Valider le résulat.
Libellés du schéma : 'RÉPÉTER LE TRAITEMENT POUR CHAQUE Analyse' ; 'Liste' ; 'd'analyse' -> 'POUR CHAQUE' ('Vérifier' ; 'valider') ['Répéter jusqu'a la dernière analyse'].
""",
                         }},
            {
             'title': 'Les fonctions : donner un nom à une action',
             'message': 'Une fonction rassemble des instructions réutilisables',
             'points': ['VerifierPatient() : Identité + dossier',
                        'CalculerAge() : Date de naissance',
                        'CreerAnalyse() : Patient + analyses'],
             'speaker_notes': """\
Une fonction est un bloc d'instructions nommé.
Elle rend le code plus lisible et évite de répéter les mêmes actions.
VerifierPatient() peut vérifier plusieurs informations ; CalculerAge() peut prendre une date de naissance et produire un âge ; CreerAnalyse() peut centraliser les validations.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/functions.svg',
                         'alt': 'Entrées transmises à une fonction et résultat produit',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'Les fonctions : donner un nom à une action'.
Intention : Entrées transmises à une fonction et résultat produit.
Contexte : VerifierPatient() : Identité + dossier; CalculerAge() : Date de naissance; CreerOrdre() : Patient + examens.
Libellés du schéma : 'UNE FONCTION NOMMÉE RÉUTILISE UNE ACTION' ; 'Entrées' ; 'patient + analyses' ; 'FONCTION' ; 'CreerDamnde()' ; 'vérifier · enregistrer' ; 'Résultat' ; 'demande confirmé' ; 'Un nom masque les étapes et facilite leur réutilisation.'.
""",
                         }},
            {
             'title': "L'abstraction : utiliser sans connaître l'intérieur",
             'message': 'interface simple, intérieur complexe',
             'points': ['Appel simple : ValiderPatient()',
                        'Boîte noire : Règles internes',
                        'Résultat : Patient validé'],
             'speaker_notes': """\
L'abstraction cache les détails complexes derrière une interface simple.
L'utilisateur utilise le produit sans connaître les requêtes SQL, les appels API ou les validations.
Une équipe peut aussi utiliser une fonction sans connaître toutes ses instructions.
Cependant, l'abstraction ne supprime pas les contraintes : disponibilité, performance, erreurs et données restent nécessaires.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/abstraction.svg',
                         'alt': 'Interface simple autour d’un mécanisme logiciel complexe',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'L'abstraction : utiliser sans connaître l'intérieur'.
Intention : Interface simple autour d’un mécanisme logiciel complexe.
Contexte : Appel simple : ValiderPatient(); Boîte noire : REX-droits-traçabilté-etc...; Résultat : Patient validé.
Libellés du schéma : 'INTERFACE SIMPLE, MÉCANISME COMPLEXE' ; 'Appel simple' ; 'ValiderPatient()' ; 'BOÎTE NOIRE' ; 'REX-droits-traçabilté-etc...' ; 'Résultat' ; 'patient validé' ; 'L'abstraction cache les détails, pas les contraintes.'.
""",
                         }},
            {
             'title': 'Synthèse : quatre briques du programme',
             'message': 'Variables, conditions, boucles et fonctions',
             'points': ['VARIABLE : Conserve les données',
                        'CONDITION : Décide',
                        'BOUCLE : Répète',
                        'FONCTION : Organise'],
             'speaker_notes': """\
Reprendre les quatre concepts avec un exemple de demande.
Variables : PatientId, Nom, Priorité.
Conditions : le patient existe-t-il ?
Boucles : traiter chaque analyse.
Fonctions : VérifierPatient(), CalculerAge(), CréerDemande().
Ce vocabulaire permet déjà de comprendre une User Story comme une description des données, décisions, répétitions et actions attendues.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/concepts.svg',
                         'alt': 'Variables, conditions, boucles et fonctions',
                         'state': 'reviewed',
                         'prompt': """\
Diapositive : 'Synthèse : quatre briques du programme'.
Intention : Variables, conditions, boucles et fonctions.
Contexte : VARIABLE : Conserve les données; CONDITION : Décide; BOUCLE : Répète; FONCTION : Organise.
Libellés du schéma : 'QUATRE BRIQUES POUR DÉCRIRE UN PROGRAMME' ; 'VARIABLE' ; 'conserve une donnée' ; 'CONDITION' ; 'décide selon la règle' ; 'BOUCLE' ; 'répète pour une liste' ; 'FONCTION' ; 'organise les actions'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Les langages de programmation'},
            {
             'title': "Qu'est ce qu'un langage de programmation?",
             'content': "Un langage de programmation est une abstraction qui permet à un humain de décrire un traitement complexe à partir d'un nombre limité de concepts (variables, conditions, boucles, fonctions), sans avoir à manipuler directement les instructions élémentaires de la machine.",
             'speaker_notes': """\
""",
             'minutes': 2,
             },
            {
             'title': "Le langage de la machine",
             'content': """\
Un ordinateur ne comprend que deux états :
- 0 (OFF)
- 1 (ON)
Toute l'information est donc représentée en binaire (base 2):
- 11001010
- 1*128 1*64 0*32 0*16 1*8 0*4 1*2 0*1
- 128 + 64 + 8 +2 = 202
""",
             'speaker_notes': """\
""",
             'minutes': 2,
             },
{
             'title': "Les unités en binaire",
             'content': """\
- 1 bit = 0 ou 1
- 8 bits = 1 octet (byte)

Unités principales :
- 1 Ko = 1 024 octets
- 1 Mo = 1 024 Ko
- 1 Go = 1 024 Mo
- 1 To = 1 024 Go
""",
             'speaker_notes': """\
Lettre : ~1 octet
Document : quelques Ko
Image : quelques Mo
Base de données : plusieurs Go
""",
             'minutes': 2,
             },
{
             'title': "Pourquoi l'hexadécimal?",
             'content': """\
Le binaire devient vite difficile à lire :
- 1100101010111110

Les informaticiens utilisent alors l'hexadécimal (base 16):
- 0123456789ABCDEF

Exemple :
- 0b11001010
- 0xCA = 12*16+10
- 202
""",
             'speaker_notes': """\
""",
             'minutes': 2,
             },            {
             'title': 'Pourquoi existe-t-il plusieurs langages ?',
             'points': ['C# : Logique serveur',
                        'TypeScript : Interface Angular',
                        'SQL : Données',
                        'PowerShell : Automatisation'],
             'speaker_notes': """\
Les langages ne sont pas concurrents sur un même écran : ils interviennent à des endroits différents.
C# sert principalement au back-end ASP.NET Core.
TypeScript développe l'interface Angular.
SQL interroge ou modifie MariaDB.
PowerShell automatise des tâches d'exploitation.
Un langage est donc un outil, choisi selon les contraintes du composant.
""",
             'minutes': 2,
             },
{
 'title': "Pourquoi existe-t-il plusieurs types de langages ?",
 'content': """\
Un langage de programmation permet de décrire des traitements exécutés par une machine.

Le processeur ne comprend que le langage machine.

Les programmes doivent donc être traduits avant exécution.

Deux grandes approches :
- Langages compilés
- Langages interprétés
""",
 'speaker_notes': """\
Cette slide introduit le problème fondamental. Les développeurs écrivent du code dans un langage compréhensible par les humains, mais le processeur ne comprend que des instructions machine. Il faut donc une étape de traduction. Historiquement deux approches sont apparues : la compilation et l'interprétation. L'objectif de cette partie est de comprendre ces concepts sans entrer dans les détails techniques.
""",
 'minutes': 2.0,
},
{
 'title': "Les langages compilés",
 'content': """\
Principe :
Code source → Compilation → Exécutable → Exécution

Exemples :
- C
- C++

Avantages :
- Très rapide
- Pas d'interpréteur nécessaire pendant l'exécution
Inconvénient :
- Nécessite une phase de compilation
""",
 'speaker_notes': """\
Comparer la compilation à la traduction complète d'un livre avant sa publication. Une fois le travail effectué, le résultat peut être lu directement. Le programme compilé est déjà traduit pour la machine. C'est souvent l'approche privilégiée pour les applications nécessitant les meilleures performances.
""",
 'minutes': 3.0,
},
{
 'title': "Les langages interprétés",
 'content': """\
Principe :
Code source → Interpréteur → Exécution

Exemples :
- Python
- PowerShell

Avantages :
- Développement rapide
- Pas de compilation préalable
Inconvénient :
- Exécution généralement plus lente
- Dépendance à l'interpréteur
""",
 'speaker_notes': """\
Comparer cette approche à un interprète humain qui traduit une conversation en temps réel. Chaque instruction est lue puis exécutée au fur et à mesure. Cette approche facilite le développement et l'administration système. PowerShell est un bon exemple connu dans les environnements Windows.
""",
 'minutes': 3.0,
},
{
 'title': "Le modèle moderne : le bytecode",
 'content': """\
Approche hybride :

Code source
→ Compilation
→ Bytecode
→ Runtime
→ Machine

Exemples :
- Java → JVM
- C# → .NET Runtime

Avantages :
- Portable
- Bon compromis entre performance et flexibilité
""",
 'speaker_notes': """\
Expliquer que beaucoup de technologies modernes utilisent une solution intermédiaire. Le code n'est pas traduit directement en langage machine mais dans un langage intermédiaire appelé bytecode. Celui-ci est ensuite exécuté par un runtime. C'est le modèle utilisé par Java et .NET, deux technologies très répandues en entreprise.
""",
 'minutes': 4.0,
},
            {
             'title': "Les langages utilisés dans l'entreprise",
             'message': 'Du navigateur au serveur, puis au système sur place',
             'points': ['Navigateur : TypeScript + Angular',
                        'Serveur : C# + ASP.NET Core',
                        'BDD : SQL + MariaDB',
                        'Installation : PowerShell'],
             'speaker_notes': """\
Présenter le trajet d'une donnée pour introduire les technologies.
Angular affiche les écrans. C# implémente les règles serveur. SQL échange avec MariaDB. PowerShell facilite l'installation, les sauvegardes ou les opérations.
Pour le PO, l'enjeu n'est pas d'écrire ces langages, mais de comprendre qu'une évolution peut traverser plusieurs langages.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/language-stack.svg',
                         'alt': 'Langages employés dans le navigateur, le serveur, la base et '
                                'l’installation',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les langages utilisés dans l'entreprise'.
Intention : Langages employés dans le navigateur, le serveur, la base et l’installation.
Contexte : Navigateur : TypeScript + Angular; Serveur : C# + ASP.NET Core; BDD : SQL + MariaDB; Installation : PowerShell.
Libellés du schéma : 'UN LANGAGE PAR ZONE DU PRODUIT' ; 'NAVIGATEUR' ; 'TypeScript · Angular' ; 'SERVEUR' ; 'C# · ASP.NET Core' ; 'BASE DE DONNÉES' ; 'SQL · MariaDB' ; ''.
""",
                         }},
            {
             'title': 'PowerShell : préparer les analyses d’une demande',
             'message': 'Un script enchaîne les contrôles et les tâches répétables',
             'code': {
                 'language': 'powershell',
                 'content': """\
                 $patientId = "P-1042"
                 $analyses = @("NFS", "CRP")

                 function Afficher-Analyse {
                     param([string]$Nom, [string]$PatientId)
                     Write-Output "Préparer $Nom pour $PatientId"
                 }

                 if ($patientId) {
                     foreach ($analyse in $analyses) {
                         Afficher-Analyse -Nom $analyse -PatientId $patientId
                     }
                 }
                 """,
             },
             'speaker_notes': """\
Ce script reprend les quatre concepts :
- Variables : $patientId et $analyses conservent les valeurs à traiter.
- Condition : if ($patientId) n'exécute la suite que si l'identifiant est renseigné.
- Boucle : foreach répète l'action pour chaque analyse.
- Fonction : Afficher-Analyse regroupe une action réutilisable.
PowerShell est souvent utilisé pour automatiser l'installation, la configuration ou le diagnostic d'un environnement. Cet exemple illustre la syntaxe, pas une règle métier ni une décision médicale.
""",
             'minutes': 2,
             },
            {
             'title': 'C# : appliquer la même logique côté serveur',
             'message': 'Les mêmes briques s’écrivent avec des types et une méthode',
             'code': {
                 'language': 'csharp',
                 'content': """\
                 string patientId = "P-1042";
                 string[] analyses = { "NFS", "CRP" };

                 void AfficherAnalyse(string nom, string idPatient)
                 {
                     Console.WriteLine($"Préparer {nom} pour {idPatient}");
                 }

                 if (!string.IsNullOrWhiteSpace(patientId))
                 {
                     foreach (var analyse in analyses)
                     {
                         AfficherAnalyse(analyse, patientId);
                     }
                 }
                 """,
             },
             'speaker_notes': """\
Le même besoin est décrit en C# :
- Variables : patientId est une chaîne et analyses est un tableau de chaînes.
- Condition : if vérifie que l'identifiant n'est ni vide ni composé d'espaces.
- Boucle : foreach parcourt les analyses disponibles.
- Fonction : AfficherAnalyse rassemble l'affichage dans une méthode réutilisable.
Dans l'application, une règle métier côté serveur doit être contrôlée par le Back-End, même si l'interface effectue aussi une validation. Cet exemple illustre la syntaxe, pas une règle métier ni une décision médicale.
""",
             'minutes': 2,
             },
            {
             'title': 'Code → compilation → application',
             'message': 'Le code est transformé avant exécution',
             'points': ['CODE C# : Instructions source',
                        'COMPILATION : Vérifie et produit',
                        'APPLICATION : Exécutable déployé'],
             'speaker_notes': """\
La compilation transforme le code source en une forme compréhensible par l'exécution.
Elle peut détecter certaines erreurs avant la mise en production.
L'application compilée est ensuite déployée sur le serveur du laboratoire.
Dans un environnement on premise, une nouvelle compilation correspond généralement à une nouvelle version installée sur le réseau interne.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/compilation.svg',
                         'alt': 'Transformation du code source en application déployée',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Code → compilation → application'.
Intention : Transformation du code source en application déployée.
Contexte : CODE C# : Instructions source; COMPILATION : Vérifie et produit; APPLICATION : Exécutable déployé.
Libellés du schéma : 'DU CODE SOURCE À L'APPLICATION' ; 'CODE C#' ; 'instructions' ; 'source' ; 'COMPILATION' ; 'vérifie et' ; 'transforme' ; 'APPLICATION' ; 'exécutable' ; 'déployé' ; 'Une étape de validation avant l'installation en laboratoire.'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Développement collaboratif'},
            {
             'title': 'Pourquoi Git existe ?',
             'message': "Garder l'historique et travailler à plusieurs",
             'points': ['AVANT : Fichiers écrasés',
                        'MAINTENANT : Historique partagé',
                        'RÉSOLUTION : Convergence contrôlée'],
             'speaker_notes': """\
Avant Git, partager un fichier pouvait écraser le travail d'un autre développeur.
Git conserve les modifications sous forme d'historique. Il permet de savoir qui a changé quoi, de revenir à une version et de fusionner les contributions.
Pour Lab Composer, plusieurs équipes peuvent travailler sur l'écran, l'API, les protocoles ou l'installation sans perdre les changements validés.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/git-history.svg',
                         'alt': 'Comparaison entre les fichiers écrasés et l’historique Git '
                                'partagé',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Pourquoi Git existe ?'.
Intention : Comparaison entre les fichiers écrasés et l’historique Git partagé.
Contexte : AVANT : Fichiers écrasés; MAINTENANT : Historique partagé; RÉSOLUTION : Convergence contrôlée.
Libellés du schéma : 'DE FICHIERS ÉCRASÉS À L'HISTORIQUE PARTAGÉ' ; 'SANS HISTORIQUE' ; 'v1' ; 'v2?' ; 'AVEC GIT' ; 'commit' ; 'revue' ; 'fusion' ; 'Comparer, revenir en arrière et réunir les contributions.'.
""",
                         }},
            {
             'title': 'Repository et commits',
             'message': 'Le repository contient le projet ; le commit garde une modification',
             'points': ['Repository : Projet complet',
                        "Commit 1 : Ajouter l'écran",
                        "Commit 2 : Ajouter l'API",
                        'Commit 3 : Enregistrer priorité'],
             'speaker_notes': """\
Un repository est un espace de stockage du code.
Un commit est une photographie validée d'un ensemble de modifications, accompagnée d'un message.
Exemple : commit sur l'écran pour Priorité clinique, puis commit sur l'API, puis commit sur MariaDB.
L'historique permet aux développeurs de comprendre la progression et aux équipes de revenir à une version connue.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/commits.svg',
                         'alt': 'Repository et progression du changement à travers trois commits',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Repository et commits'.
Intention : Repository et progression du changement à travers trois commits.
Contexte : Repository : Projet complet; Commit 1 : Ajouter l'écran; Commit 2 : Ajouter l'API; Commit 3 : Enregistrer priorité.
Libellés du schéma : 'UN REPOSITORY CONTIENT UN HISTORIQUE DE COMMITS' ; 'REPOSITORY' ; 'projet complet' ; 'COMMIT 1' ; 'écran' ; 'de demande' ; 'COMMIT 2' ; 'API' ; 'métier' ; '3' ; 'BDD' ; 'Chaque commit décrit une étape vérifiable du changement.'.
""",
                         }},
            {
             'title': 'Les branches : isoler une évolution',
             'message': 'main reste stable pendant la création de la fonctionnalité',
             'points': ['main : Produit stable',
                        'feature/order : Priorité clinique',
                        'merge : Après revue'],
             'speaker_notes': """\
Une branche crée une ligne de travail indépendante.
La branche main représente généralement le produit stable.
La branche feature/order contient les changements pour une évolution sans perturber directement la version principale.
Après revue et tests, les modifications peuvent être fusionnées.
Pour un PO : une branche n'est pas une livraison et une fonctionnalité peut être développée sans être encore mise en production.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/branches.svg',
                         'alt': 'Branche de fonctionnalité fusionnée dans main après revue',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les branches : isoler une évolution'.
Intention : Branche de fonctionnalité fusionnée dans main après revue.
Contexte : main : Produit stable; feature/order : Priorité clinique; merge : Après revue.
Libellés du schéma : 'UNE BRANCHE ISOLE LE TRAVAIL AVANT FUSION' ; 'main' ; 'feature/order · priorité clinique' ; 'merge après revue' ; 'La branche principale reste stable pendant le développement.'.
""",
                         }},
            {
             'title': 'Pull Request et revue',
             'message': 'Une Pull Request demande une validation avant fusion',
             'points': ['MODIFICATIONS : Code proposé',
                        'REVUE : Design + règles',
                        'TESTS : Qualité',
                        'FUSION : Code intégré'],
             'speaker_notes': """\
Une Pull Request propose les changements et déclenche une revue.
Les développeurs vérifient la lisibilité, les effets secondaires, les erreurs et les tests.
D'autres rôles peuvent être associés : architecte, expert HL7, responsable qualité ou testeur.
Une revue n'augmente pas seulement la qualité ; elle peut révéler une complexité non prévue dans l'estimation.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/pull-request.svg',
                         'alt': 'Étapes de revue, tests et fusion d’une Pull Request',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Pull Request et revue'.
Intention : Étapes de revue, tests et fusion d’une Pull Request.
Contexte : MODIFICATIONS : Code proposé; REVUE : Design + règles; TESTS : Qualité; FUSION : Code intégré.
Libellés du schéma : 'PROPOSER · RELIRE · TESTER · FUSIONNER' ; 'CHANGEMENTS' ; 'code proposé' ; 'REVUE' ; 'règles · design' ; 'TESTS' ; 'qualité' ; 'FUSION' ; 'les retours entraînent des corrections'.
""",
                         }},
            {
             'title': 'Release et versioning',
             'message': 'Une version produit assemble plusieurs évolutions',
             'points': ['25.04 : Release avril',
                        '25.06 : Release juin',
                        '26.02 : Release février'],
             'speaker_notes': """\
Une release regroupe plusieurs changements dans une version livrable.
Chez un éditeur, les numéros peuvent représenter une année et un mois.
Exemples : 25.04, 25.06, 26.02.
Une US peut être développée sur une branche puis intégrée à une release selon les tests, validations, migrations et fenêtres de déploiement.
Le PO doit distinguer 'développé' de 'livré'.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/releases.svg',
                         'alt': 'Chronologie de versions et distinction entre développement et '
                                'livraison',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Release et versioning'.
Intention : Chronologie de versions et distinction entre développement et livraison.
Contexte : 25.04 : Release avril; 25.06 : Release juin; 26.02 : Release février.
Libellés du schéma : 'UNE RELEASE REGROUPE DES ÉVOLUTIONS LIVRABLES' ; '25.04' ; '25.06' ; '26.02' ; 'avril · version' ; 'juin · version' ; 'février · version' ; 'Développé ne signifie pas encore livré.'.
""",
                         }},
            {'type': 'section_divider', 'title': "Les types d'applications"},
            {
             'title': "Vue globale : trois types d'applications",
             'message': 'Scripts, services et applications web répondent à des besoins différents',
             'points': ['SCRIPT : Automatiser une tâche',
                        'SERVICE : Fonctionner en continu',
                        'WEB : Interface utilisateur'],
             'speaker_notes': """\
Les logiciels ne se présentent pas tous sous la forme d'une application visible.
Un script exécute une séquence limitée.
Un service tourne en permanence et écoute ou traite.
Une application web présente une interface et dialogue avec des services.
Dans Lab Composer : un script peut installer, un service peut recevoir HL7, une application web permet au biologiste de créer la demande.
""",
             'minutes': 3,
             'diagram': {'asset': 'resources/diagrams/app-types.svg',
                         'alt': 'Comparaison des scripts, services en continu et applications '
                                'web',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Vue globale : trois types d'applications'.
Intention : Comparaison des scripts, services en continu et applications web.
Contexte : SCRIPT : Automatiser une tâche; SERVICE : Fonctionner en continu; WEB : Interface utilisateur.
Libellés du schéma : 'TROIS FORMES, TROIS USAGES' ; '01' ; 'SCRIPT' ; 'tâche ponctuelle' ; 'installation' ; '02' ; 'SERVICE' ; 'continu, sans écran' ; 'connecteur HL7' ; '03' ; 'WEB' ; 'interface métier' ; 'Lab Composer'.
""",
                         }},
            {
             'title': 'Les scripts : automatiser une tâche précise',
             'message': 'PowerShell peut préparer une installation ou un diagnostic',
             'points': ['ÉTAPE 1 : Sauvegarde',
                        'ÉTAPE 2 : Configuration',
                        'ÉTAPE 3 : Contrôle',
                        'RÉSULTAT : Tâche répétable'],
             'speaker_notes': """\
Un script est utile pour une tâche automatique et limitée.
PowerShell peut vérifier une installation, sauvegarder une configuration ou préparer un déploiement on premise.
L'avantage est la répétition fiable.
La limite est qu'un script ne constitue pas toujours une interface métier continue et peut nécessiter une maintenance.
""",
             'minutes': 3,
             'diagram': {'asset': 'resources/diagrams/script-steps.svg',
                         'alt': 'Étapes de sauvegarde, configuration et contrôle d’un script',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les scripts : automatiser une tâche précise'.
Intention : Étapes de sauvegarde, configuration et contrôle d’un script.
Contexte : ÉTAPE 1 : Sauvegarde; ÉTAPE 2 : Configuration; ÉTAPE 3 : Contrôle; RÉSULTAT : Tâche répétable.
Libellés du schéma : 'UN SCRIPT REND UNE TÂCHE RÉPÉTABLE' ; '1 · SAUVEGARDE' ; 'copie des fichiers' ; '2 · CONFIGURATION' ; 'paramètres système' ; '3 · CONTRÔLE' ; 'résultat vérifié' ; 'DÉPLOIEMENT RÉPÉTABLE'.
""",
                         }},
            {
             'title': 'Les services : travailler en arrière-plan',
             'message': 'Les connexions et protocoles tournent sans écran',
             'points': ['INSTRUMENT : ASTM',
                        'CONNECTEUR : Service middleware',
                        'LAB COMPOSER : Réception / commandes'],
             'speaker_notes': """\
Un service fonctionne en continu.
Un driver HL7 ou un connecteur ASTM peut recevoir des messages, valider leur structure, traduire les données et les transmettre.
Ces composants peuvent fonctionner même si aucun utilisateur n'a ouvert Lab Composer.
Une évolution peut donc concerner un producteur, un service intermédiaire et plusieurs destinataires.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/middleware.svg',
                         'alt': 'Service middleware reliant un instrument ASTM à Lab Composer',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les services : travailler en arrière-plan'.
Intention : Service middleware reliant un instrument ASTM à Lab Composer.
Contexte : INSTRUMENT : ASTM; CONNECTEUR : Service middleware; LAB COMPOSER : Réception / commandes.
Libellés du schéma : 'UN SERVICE RELIE DES SYSTÈMES EN CONTINU' ; 'INSTRUMENT' ; 'ASTM' ; 'SERVICE' ; 'reçoit' ; 'valide · traduit' ; 'transmet' ; 'DESTINATION' ; 'Lab Composer' ; 'Le flux continue même sans utilisateur connecté.'.
""",
                         }},
            {
             'title': "Les applications Web : l'expérience utilisateur",
             'message': "Lab Composer et l'IFT ont des rôles complémentaires",
             'points': ["LAB COMPOSER : Saisie de la demande",
                        'IFT : Consultation / suivi',
                        'ANGULAR : Interface web',
                        'API : Échanges métier'],
             'speaker_notes': """\
Lab Composer permet au biologiste de créer la demande.
L'IFT peut en afficher les données ou suivre le flux.
Dans une architecture web moderne, Angular affiche l'écran et appelle des API.
Les interfaces peuvent être différentes tout en partageant la même logique serveur et les mêmes données.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/web-roles.svg',
                         'alt': 'Lab Composer et IFT utilisent des services métier partagés',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les applications Web : l'expérience utilisateur'.
Intention : Lab Composer et IFT utilisent des services métier partagés.
Contexte : LAB COMPOSER : Saisie de la demande; IFT : Consultation / suivi; ANGULAR : Interface web; API : Échanges métier.
Libellés du schéma : 'PLUSIEURS INTERFACES, DES SERVICES PARTAGÉS' ; 'LAB COMPOSER' ; 'créer une demande' ; 'IFT' ; 'suivre le flux' ; 'API MÉTIER' ; 'échanges partagés' ; 'DONNÉES + RÈGLES'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Architecture Web moderne'},
            {
             'title': 'Principe client / serveur',
             'message': 'Le client demande ; le serveur prépare et sécurise',
             'points': ['CLIENT : Navigateur Angular',
                        "REQUÊTE : Créer la demande",
                        'SERVEUR : API ASP.NET Core',
                        'RÉPONSE : Résultat'],
             'speaker_notes': """\
Le client est l'application utilisée par l'utilisateur. Le serveur reçoit une demande, applique les règles, accède aux données et renvoie une réponse.
Le navigateur ne doit pas être considéré comme la seule source de vérité : une règle sensible doit être vérifiée côté serveur.
Exemple : empêcher la création d'une demande incomplète ou non autorisée.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/client-server.svg',
                         'alt': 'Requête du client et réponse du serveur applicatif',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Principe client / serveur'.
Intention : Requête du client et réponse du serveur applicatif.
Contexte : CLIENT : Navigateur Angular; REQUÊTE : Créer la demande; SERVEUR : API ASP.NET Core; RÉPONSE : Résultat.
Libellés du schéma : 'LE CLIENT DEMANDE, LE SERVEUR DÉCIDE' ; 'CLIENT' ; 'Navigateur' ; 'saisie + affichage' ; 'SERVEUR' ; 'API métier' ; 'règles + données' ; 'REQUÊTE' ; 'RÉPONSE' ; 'Les règles sensibles sont vérifiées côté serveur.'.
""",
                         }},
            {
             'title': 'Architecture globale cible',
             'message': 'Trois couches principales et des intégrations métier',
             'points': ['ANGULAR : Front-End',
                        'ASP.NET CORE : Back-End / API',
                        'MARIADB : Base de données',
                        'HL7 / ASTM / REST : Protocoles'],
             'speaker_notes': """\
Architecture cible : Angular pour l'interface, ASP.NET Core pour les API et les règles, MariaDB pour les données.
HL7 et ASTM permettent les échanges avec les systèmes et équipements. REST permet des intégrations API.
Le produit est généralement déployé on premise : les composants sont installés dans l'environnement du laboratoire.
Cette vue doit devenir un réflexe lors de l'analyse d'une User Story.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/architecture.svg',
                         'alt': 'Couches Angular, ASP.NET Core et MariaDB, avec intégrations '
                                'métier',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Architecture globale cible'.
Intention : Couches Angular, ASP.NET Core et MariaDB, avec intégrations métier.
Contexte : ANGULAR : Front-End; ASP.NET CORE : Back-End / API; MARIADB : Base de données; HL7 / ASTM / REST : Protocoles.
Libellés du schéma : 'ARCHITECTURE CIBLE DE LAB COMPOSER' ; 'Angular · Front-End' ; 'ASP.NET Core · API' ; 'MariaDB · Données' ; 'Intégrations : HL7 · ASTM · REST'.
""",
                         }},
            {
             'title': 'Responsabilités du Front-End',
             'message': "Angular rend l'action compréhensible et guide l'utilisateur",
             'points': ['AFFICHER : Écrans et données',
                        'SAISIR : Patient + analyses',
                        'VALIDER : Champs obligatoires',
                        'APPELER : API REST'],
             'speaker_notes': """\
Le Front-End Angular affiche les écrans, organise la saisie et fournit les retours immédiats.
Il vérifie par exemple qu'un champ est rempli avant l'envoi.
Il traduit les réponses de l'API en messages compréhensibles.
Certaines validations sont répétées côté serveur pour éviter qu'une demande directe ne contourne l'interface.
""",
             'minutes': 4,
             },
            {
             'title': 'Responsabilités du Back-End',
             'message': 'ASP.NET Core applique les règles et protège les données',
             'points': ['RECEVOIR : Requête HTTP',
                        'VALIDER : Règles métier',
                        'ORCHESTRER : Services',
                        'PERSISTER : Base de données'],
             'speaker_notes': """\
Le Back-End reçoit les demandes via des API.
Il vérifie les règles métier : patient valide, analyses compatibles, priorité autorisée.
Il appelle les composants nécessaires puis accède à MariaDB.
Il renvoie une réponse structurée : succès ou erreur, avec les informations utiles à l'interface.
""",
             'minutes': 5,
             },
            {
             'title': 'Responsabilités de la base de données',
             'message': 'MariaDB conserve les données de façon organisée et durable',
             'points': ['TABLES : Patient • Demande • Analyse',
                        'LIENS : Relations',
                        'CONTRAINTES : Doublons • intégrité',
                        'TRANSACTIONS : Tout ou rien'],
             'speaker_notes': """\
MariaDB stocke les données structurées et garantit des relations cohérentes.
Un patient peut être lié à plusieurs demandes ; une demande peut contenir plusieurs analyses.
Les contraintes empêchent certaines erreurs : identifiant absent, relation invalide, doublon.
Les transactions permettent de valider ensemble plusieurs écritures liées.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/relational-db.svg',
                         'alt': 'Tables reliées et transactions garantissant les données',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Responsabilités de la base de données'.
Intention : Tables reliées et transactions garantissant les données.
Contexte : TABLES : Patient • Demande • Analyse; LIENS : Relations; CONTRAINTES : Doublons • intégrité; TRANSACTIONS : Tout ou rien.
Libellés du schéma : 'UNE BASE STRUCTURE, RELIE ET PROTÈGE' ; 'TABLES' ; 'Patient · Demande · Analyse' ; 'relations entre données' ; 'contraintes d'intégrité' ; 'TRANSACTIONS' ; 'modifications cohérentes' ; 'plusieurs utilisateurs' ; 'stockage durable' ; 'Les règles empêchent une donnée invalide ou incomplète.'.
""",
                         }},
            {
             'title': "Cycle complet d'une requête",
             'message': "Chaque couche transforme ou sécurise l'information",
             'points': ['Utilisateur : Clique',
                        'Angular : Prépare',
                        'API : Valide',
                        'BDD : Enregistre',
                        'API : Répond',
                        'Angular : Confirme'],
             'speaker_notes': """\
Décrire une lecture progressive :
1. L'utilisateur clique sur 'enregistrer'.
2. Angular prépare une requête.
3. ASP.NET Core valide les règles.
4. MariaDB enregistre les données.
5. L'API renvoie le résultat.
6. Angular affiche la confirmation.
Chaque flèche peut échouer. Il faut donc prévoir les cas techniques et métier.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/request-cycle.svg',
                         'alt': 'Cycle entre utilisateur, Angular, API et base de données',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Cycle complet d'une requête'.
Intention : Cycle entre utilisateur, Angular, API et base de données.
Contexte : Utilisateur : Clique; Angular : Prépare; API : Valide; BDD : Enregistre; API : Répond; Angular : Confirme.
Libellés du schéma : 'CYCLE D'UNE REQUÊTE WEB' ; 'ANGULAR' ; 'prépare / confirme' ; 'API' ; 'valide / répond' ; 'BASE' ; 'enregistre' ; 'UTILISATEUR' ; 'clique / voit' ; 'REQUÊTE' ; 'RÉPONSE'.
""",
                         }},
            {
             'title': "Exemple réel : création d'une demande",
             'message': "Du clic utilisateur jusqu'à l'enregistrement durable",
             'points': ['1 : Saisie',
                        '2 : POST /orders',
                        '3 : Vérification',
                        '4 : INSERT',
                        '5 : 202 + ID',
                        '6 : Confirmation'],
             'speaker_notes': """\
Le biologiste saisit un patient et les analyses.
Angular envoie une requête API pour créer la demande.
ASP.NET Core vérifie les données et les règles métier.
MariaDB enregistre la demande et ses analyses.
La réponse contient l'identifiant ou les informations nécessaires.
Angular affiche enfin que la demande est enregistrée.
Si une étape échoue, l'utilisateur doit recevoir un message utile sans demande partiellement créée.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/order-creation.svg',
                         'alt': 'Étapes de création d’une demande entre saisie et confirmation',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Exemple réel : création d'une demande'.
Intention : Étapes de création d’une demande entre saisie et confirmation.
Contexte : 1 : Saisie; 2 : POST /orders; 3 : Vérification; 4 : INSERT; 5 : 202 + ID; 6 : Confirmation.
Libellés du schéma : 'CRÉER UNE DEMANDE : DU CLIC À LA CONFIRMATION' ; '1 · SAISIE' ; 'analyses' ; '2 · POST /orders' ; 'requête API' ; '3–4 · VALIDER' ; 'puis INSERT' ; '5–6 · RÉPONSE' ; '202 + ID · écran' ; 'Chaque étape peut échouer et doit être testée.'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Les bases de données'},
            {
             'title': 'Pourquoi une base de données ?',
             'message': 'Une donnée durable doit survivre aux usages et aux redémarrages',
             'points': ['Mémoire : Temporaire',
                        'Disque : Persistant',
                        'Base : Structuré + consultable',
                        'Sauvegarde : Récupération'],
             'speaker_notes': """\
Une variable disparaît quand le programme s'arrête. MariaDB conserve les demandes, patients et analyses sur disque.
La base permet aussi de rechercher, relier et contrôler les données.
Une sauvegarde ajoute une stratégie de récupération.
Pour un laboratoire, cela permet de retrouver les demandes après redémarrage du serveur ou incident.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/storage.svg',
                         'alt': 'Mémoire temporaire, disque, base structurée et sauvegarde',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Pourquoi une base de données ?'.
Intention : Mémoire temporaire, disque, base structurée et sauvegarde.
Contexte : Mémoire : Temporaire; Disque : Persistant; Base : Structuré + consultable; Sauvegarde : Récupération.
Libellés du schéma : 'DE LA MÉMOIRE VOLATILE AUX DONNÉES RESTAURABLES' ; 'RAM' ; 'temporaire' ; 'arrêt = perte' ; 'DISQUE' ; 'persistant' ; 'stockage durable' ; 'BASE' ; 'structurée' ; 'requêtable' ; 'COPIE' ; 'restauration' ; 'La sauvegarde protège contre la perte du support.'.
""",
                         }},
            {
             'title': 'Modèle relationnel : Patient → Demande → Analyse',
             'message': 'Les données sont reliées par des identifiants',
             'points': ['PATIENT : PatientId',
                        'DEMANDE : PatientId + OrderId',
                        'ANALYSE : OrderId + ExamCode'],
             'speaker_notes': """\
Le modèle relationnel organise les données en tables reliées.
Un patient possède plusieurs demandes.
Une demande contient plusieurs analyses.
Des identifiants permettent de retrouver les relations sans dupliquer toutes les informations.
Cette structure facilite les recherches : toutes les analyses d'une demande ou toutes les demandes d'un patient.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/data-model.svg',
                         'alt': 'Relations Patient, Demande et Analyse par leurs identifiants',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Modèle relationnel : Patient → Demande → Analyse'.
Intention : Relations Patient, Demande et Analyse par leurs identifiants.
Contexte : PATIENT : PatientId; DEMANDE : PatientId + OrderId; ANALYSE : OrderId + ExamCode.
Libellés du schéma : 'LES IDENTIFIANTS RELIENT LES TABLES' ; 'PATIENT' ; 'PatientId · Nom' ; 'clé primaire' ; 'DEMANDE' ; 'PatientId' ; 'OrderId' ; 'ANALYSE' ; 'OrderId · Code' ; 'clé étrangère' ; 'Patient 1 → plusieurs demandes → plusieurs analyses.'.
""",
                         }},
            {
             'title': 'CRUD : les quatre opérations sur les données',
             'message': 'Toute fonctionnalité manipule des données',
             'points': ['CREATE : Créer',
                        'READ : Lire',
                        'UPDATE : Modifier',
                        'DELETE : Supprimer'],
             'speaker_notes': """\
CRUD décrit les quatre opérations principales.
Créer une demande, lire une demande, modifier sa priorité, supprimer ou annuler selon les règles.
Dans un produit middleware, 'supprimer' est souvent remplacé par une annulation ou un état, pour conserver la traçabilité.
Une User Story peut être simple à l'écran mais modifier plusieurs opérations CRUD.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/crud.svg',
                         'alt': 'Opérations Create, Read, Update et Delete sur une donnée',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'CRUD : les quatre opérations sur les données'.
Intention : Opérations Create, Read, Update et Delete sur une donnée.
Contexte : CREATE : Créer; READ : Lire; UPDATE : Modifier; DELETE : Supprimer.
Libellés du schéma : 'QUATRE OPÉRATIONS SUR UNE DONNÉE' ; 'DONNÉE' ; 'Patient · Demande' ; 'CREATE · Créer' ; 'READ · Lire' ; 'UPDATE · Modifier' ; 'DELETE · Supprimer'.
""",
                         }},
            {
             'title': "ACID : fiabilité d'une transaction",
             'message': 'Atomicité, cohérence, isolation et durabilité',
             'points': ['ATOMICITÉ : Tout ou rien',
                        'COHÉRENCE : Règles respectées',
                        'ISOLATION : Usages séparés',
                        'DURABILITÉ : Donnée conservée'],
             'speaker_notes': """\
Version vulgarisée :
Atomicité : l'opération complète réussit ou rien n'est enregistré.
Cohérence : les règles sont respectées.
Isolation : deux utilisateurs ne perturbent pas mutuellement la même donnée.
Durabilité : une donnée validée reste conservée.
Exemple : une demande et ses analyses sont enregistrées ensemble.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/acid.svg',
                         'alt': 'Quatre propriétés ACID d’une transaction fiable',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'ACID : fiabilité d'une transaction'.
Intention : Quatre propriétés ACID d’une transaction fiable.
Contexte : ATOMICITÉ : Tout ou rien; COHÉRENCE : Règles respectées; ISOLATION : Usages séparés; DURABILITÉ : Donnée conservée.
Libellés du schéma : 'UNE TRANSACTION FIABLE : ACID' ; 'ATOMICITÉ' ; 'tout ou rien' ; 'COHÉRENCE' ; 'règles respectées' ; 'ISOLATION' ; 'usages séparés' ; 'DURABILITÉ' ; 'donnée conservée'.
""",
                         }},
            {
             'title': 'SQL simple : lire les données utiles',
             'message': 'SELECT, WHERE et une jointure maximum',
             'points': ['SELECT : Champs affichés',
                        'FROM : Tables',
                        'WHERE : Filtre',
                        'JOIN : Relier deux tables'],
             'speaker_notes': """\
Une requête SQL recherche des données.
SELECT indique les colonnes. FROM indique la table principale. WHERE filtre les lignes. JOIN relie une autre table.
Exemple métier : afficher les analyses d'une demande. Une jointure entre la demande et ses analyses suffit.
Pour un PO, il n'est pas nécessaire d'écrire SQL. Il faut comprendre qu'une recherche peut être rapide ou coûteuse selon les données et les filtres.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/sql-query.svg',
                         'alt': 'Étapes SELECT, FROM, WHERE et JOIN pour lire les données',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'SQL simple : lire les données utiles'.
Intention : Étapes SELECT, FROM, WHERE et JOIN pour lire les données.
Contexte : SELECT : Champs affichés; FROM : Tables; WHERE : Filtre; JOIN : Relier deux tables.
Libellés du schéma : 'UNE REQUÊTE SQL DÉCRIT LES DONNÉES À LIRE' ; 'SELECT' ; 'champs affichés' ; 'FROM' ; 'tables consultées' ; 'WHERE' ; 'lignes filtrées' ; 'JOIN' ; 'données reliées'.
""",
                         }},
            {'type': 'section_divider',
             'title': 'Pourquoi certaines User Stories coûtent cher ?'},
            {
             'title': 'Changement simple : modifier un texte',
             'message': "Peu d'impacts techniques, faible risque",
             'points': ['ÉCRAN : Libellé changé',
                        'API : Inchangée',
                        'BDD : Inchangée',
                        'TEST : Visuel'],
             'speaker_notes': """\
Exemple : remplacer 'Créer' par 'Enregistrer la demande'.
Une modification de libellé peut être limitée au Front-End.
Il faut tout de même vérifier la localisation, les tests d'écran et le contexte d'accessibilité.
Cet exemple aide à distinguer une modification visible peu risquée d'une évolution métier.
""",
             'minutes': 3,
             },
            {
             'title': "Ajout d'un champ : un impact en chaîne",
             'message': 'Le nouveau champ traverse plusieurs couches',
             'points': ['ANGULAR : Champ Priorité',
                        'API : Validation',
                        'MARIADB : Nouvelle colonne',
                        'TESTS : Affichage + erreur'],
             'speaker_notes': """\
Ajouter le champ 'Priorité clinique' n'est pas uniquement dessiner une liste.
Angular doit afficher la valeur.
L'API doit recevoir, valider et transmettre la donnée.
MariaDB doit stocker la colonne ou la relation.
Les scénarios incluent obligatoire/optionnel, valeurs autorisées, historique et API existantes.
Le coût augmente avec la complexité des données.
""",
             'minutes': 4,
             'diagram': {'asset': 'resources/diagrams/field-impact.svg',
                         'alt': 'Propagation d’un nouveau champ à travers interface, API et base',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Ajout d'un champ : un impact en chaîne'.
Intention : Propagation d’un nouveau champ à travers interface, API et base.
Contexte : ANGULAR : Champ Priorité; API : Validation; MARIADB : Nouvelle colonne; TESTS : Affichage + erreur.
Libellés du schéma : 'UN CHAMP TRAVERSE PLUSIEURS COUCHES' ; 'ANGULAR' ; 'champ UI' ; 'API' ; 'valide la valeur' ; 'MARIADB' ; 'colonne' ; 'TESTS · données · erreurs · affichage'.
""",
                         }},
            {
             'title': 'Modification de workflow : impacts transverses',
             'message': 'Front, back, base, tests, documentation et migration',
             'points': ['FRONT : Nouvel écran',
                        'BACK : Règles',
                        'BDD : Modèle',
                        'TEST : Scénarios',
                        'DOC : Manuel',
                        'MIGRATION : Données'],
             'speaker_notes': """\
Modifier un workflow peut changer l'ordre des étapes, les validations ou les décisions.
Chaque couche peut être concernée.
Il faut mettre à jour les tests, la documentation et une migration si des données existantes doivent être adaptées.
Exemple : rendre la priorité obligatoire pour certains types de demandes.
Le nombre de cas doit être estimé avec l'équipe.
""",
             'minutes': 5,
             'diagram': {'asset': 'resources/diagrams/workflow-impact.svg',
                         'alt': 'Impacts d’un workflow sur le front, back, base, tests et '
                                'documentation',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Modification de workflow : impacts transverses'.
Intention : Impacts d’un workflow sur le front, back, base, tests et documentation.
Contexte : FRONT : Nouvel écran; BACK : Règles; BDD : Modèle; TEST : Scénarios; DOC : Manuel; MIGRATION : Données.
Libellés du schéma : 'UN WORKFLOW IMPACTE TOUT LE SYSTÈME' ; 'FRONT' ; 'BACK' ; 'BDD' ; 'NOUVEAU' ; 'workflow métier' ; 'TESTS' ; 'DOC · MIGRATION'.
""",
                         }},
            {
             'title': 'Cas réel middleware : ajouter « Priorité clinique »',
             'message': 'Une donnée métier peut impacter tout le système',
             'points': ['ÉCRAN : Liste de priorités',
                        'API : Contrôle des valeurs',
                        'BDD : Stockage + historique',
                        'HL7 : Mapping du champ',
                        'ASTM : Compatibilité',
                        'IFT : Affichage'],
             'speaker_notes': """\
Cas réaliste : ajouter 'Priorité clinique' à Lab Composer.
Front-End : saisie, affichage et traduction.
API : validation des valeurs autorisées.
BDD : stockage, migration et historique.
HL7 : mapping vers un segment ou champ compatible.
ASTM : prise en charge selon les équipements.
IFT : affichage dans les interfaces.
Tests : erreurs, priorités multiples, anciennes demandes et intégrations.
La complexité vient des contrats entre les systèmes.
""",
             'minutes': 6,
             'diagram': {'asset': 'resources/diagrams/middleware-integration.svg',
                         'alt': 'Échanges du middleware avec Lab Composer, IFT et instruments',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Cas réel middleware : ajouter 'Priorité clinique''.
Intention : Échanges du middleware avec Lab Composer, IFT et instruments.
Contexte : ÉCRAN : Liste de priorités; API : Contrôle des valeurs; BDD : Stockage + historique; HL7 : Mapping du champ; ASTM : Compatibilité; IFT : Affichage.
Libellés du schéma : 'UNE ÉVOLUTION PEUT TRAVERSER LES INTERFACES' ; 'LAB COMPOSER' ; 'IFT' ; 'INSTRUMENT ASTM' ; 'HL7 · API REST' ; 'MIDDLEWARE' ; 'mapping · contrôle' ; 'Contrats, formats et compatibilité comptent aussi.'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Conclusion'},
            {
             'title': 'Synthèse visuelle',
             'message': 'Ordinateur → Programme → Architecture → Produit',
             'points': ['ORDINATEUR : CPU • RAM • DISQUE',
                        'PROGRAMME : Données • règles',
                        'LANGAGES : C# • TS • SQL',
                        'GIT : Collaboration',
                        'WEB : Angular • API • BDD',
                        'PRODUIT : Lab Composer'],
             'speaker_notes': """\
Synthétiser le parcours complet.
Une demande est portée par des données stockées dans une mémoire persistante.
Des programmes exécutent les règles.
Plusieurs langages interviennent.
Git permet de construire et revoir les changements.
L'architecture web relie l'interface, le serveur et la base.
Le produit délivre la fonctionnalité au biologiste.
""",
             'minutes': 3,
             'diagram': {'asset': 'resources/diagrams/synthesis.svg',
                         'alt': 'Synthèse allant des composants machine au produit Lab Composer',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Synthèse visuelle'.
Intention : Synthèse allant des composants machine au produit Lab Composer.
Contexte : ORDINATEUR : CPU • RAM • DISQUE; PROGRAMME : Données • règles; LANGAGES : C# • TS • SQL; GIT : Collaboration; WEB : Angular • API • BDD; PRODUIT : Lab Composer.
Libellés du schéma : 'DE LA MACHINE AU PRODUIT' ; 'ORDINATEUR · CPU / RAM' ; 'PROGRAMME · règles' ; 'C# · TypeScript · SQL' ; 'ARCHITECTURE · API / BDD' ; 'PRODUIT · Lab Composer'.
""",
                         }},
            {
             'title': '6 messages clés à retenir',
             'message': 'Les évolutions visibles peuvent cacher une grande complexité',
             'points': ["1 : Un logiciel est une suite d'instructions",
                        '2 : Les données sont centrales',
                        '3 : Une application moderne a plusieurs couches',
                        '4 : Git permet le travail collaboratif',
                        '5 : Une US peut toucher plusieurs couches',
                        "6 : La complexité n'est pas visible"],
             'speaker_notes': """\
Conclusion :
1. Un logiciel exécute des instructions.
2. Les données sont centrales dans le middleware.
3. Angular, ASP.NET Core et MariaDB ont des rôles distincts.
4. Git organise le travail collaboratif.
5. Une évolution fonctionnelle peut traverser plusieurs couches et protocoles.
6. La complexité visible à l'écran est seulement une petite partie du système.
Question finale : pour votre prochaine User Story Priorité clinique, quelles couches devriez-vous identifier dès le raffinement ?
""",
             'minutes': 4,
}]}
