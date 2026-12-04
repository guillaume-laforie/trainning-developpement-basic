# Presentation content model. Edit this data to change the deck.

PRESENTATION_MODEL = {'title': 'Comprendre le développement informatique',
 'subtitle': 'Formation Product Owner — 3 heures',
 'date': 'Décembre 2026',
 'cover_lines': ['Product Owners', 'Éditeur de middleware', 'Laboratoires de biologie médicale'],
 'toc_speaker_notes': 'Présenter le parcours : comprendre la machine, les programmes, la '
                      'collaboration, l’architecture et les impacts des évolutions.',
 'slides': [{'number': 1,
             'title': 'Comprendre le développement informatique',
             'message': 'Formation Product Owner — 3 heures',
             'points': [{'label': '[LAB COMPOSER]', 'detail': "Ordre d'analyse"},
                        {'label': '[Biologiste]', 'detail': '[Équipe Produit]'}],
             'speaker_notes': "Fil conducteur : un biologiste crée un ordre d'analyse dans Lab "
                              'Composer.\n'
                              '\n'
                              'Objectif : comprendre ce qui se passe entre un clic utilisateur et '
                              "l'enregistrement fiable de l'ordre.\n"
                              "Cette formation ne vise pas l'apprentissage du code. Elle vise le "
                              'vocabulaire, les impacts techniques et le dialogue avec les '
                              'équipes.',
             'minutes': 8,
             'type': 'cover'},
            {'number': 2,
             'title': 'Pourquoi cette formation ?',
             'message': 'Pour mieux décider, estimer et prioriser',
             'points': [{'label': 'VOCABULAIRE', 'detail': 'Identifier les concepts techniques'},
                        {'label': 'CONTRAINTES', 'detail': 'Voir les dépendances cachées'},
                        {'label': 'ESTIMATIONS',
                         'detail': 'Comprendre pourquoi une évolution coûte'}],
             'speaker_notes': "L'objectif est de rendre les échanges quotidiens plus précis.\n"
                              "Exemple : « Ajouter Priorité clinique à l'ordre » peut être décrit "
                              "comme une demande simple, mais elle peut toucher l'écran, l'API, la "
                              'base de données, HL7, les tests et les migrations.\n'
                              'À la fin, les Product Owners pourront poser les bonnes questions : '
                              'quelle couche est concernée ? quelles données sont modifiées ? '
                              'quelle intégration est impactée ? quelle validation est nécessaire '
                              '?',
             'minutes': 2,
             'type': 'content'},
            {'number': 3,
             'title': 'Fil conducteur : que se passe-t-il réellement ?',
             'message': "Biologiste → Création d'un ordre → Ordre enregistré",
             'points': [{'label': 'BIOLOGISTE', 'detail': "Crée l'ordre"},
                        {'label': 'LAB COMPOSER', 'detail': 'Interface utilisateur'},
                        {'label': 'ORDRE ENREGISTRÉ', 'detail': 'Donnée durable'}],
             'speaker_notes': 'Présenter une première vue globale, sans entrer dans les détails.\n'
                              "Le biologiste saisit les examens dans Lab Composer. Entre l'action "
                              '« enregistrer » et la confirmation, plusieurs logiciels échangent '
                              'des informations.\n'
                              'Question à poser : que se passe-t-il entre ces deux moments ?\n'
                              'La réponse sera construite progressivement : ordinateur, programme, '
                              'langage, Git, architecture web, base de données et intégrations.',
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-03-order-flow.svg',
                         'alt': 'Flux du biologiste à la création et à l’enregistrement d’un '
                                'ordre'}},
            {'type': 'section_divider', 'title': 'Comment fonctionne un ordinateur ?'},
            {'number': 4,
             'title': "Une histoire simplifiée de l'informatique",
             'message': 'Des machines pour calculer aux applications métier connectées',
             'points': [{'label': '1936', 'detail': 'Machine de Turing'},
                        {'label': '1940-50', 'detail': 'Premiers ordinateurs'},
                        {'label': '1969', 'detail': 'Internet'},
                        {'label': '1990+', 'detail': 'Applications Web'}],
             'speaker_notes': 'Turing propose un modèle théorique : une machine peut suivre des '
                              'instructions sur des symboles.\n'
                              "Les premiers ordinateurs rendent possible l'exécution mécanique de "
                              'ces instructions.\n'
                              'Internet permet aux machines de communiquer.\n'
                              'Les applications web rendent ces capacités utilisables depuis un '
                              'navigateur ou une interface utilisateur.\n'
                              "Faire le lien avec Lab Composer : l'application ne remplace pas le "
                              'laboratoire ; elle automatise les calculs, validations, échanges et '
                              'enregistrements.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-04-history-timeline.svg',
                         'alt': 'Repères chronologiques de la machine théorique aux applications '
                                'web'}},
            {'number': 5,
             'title': 'Le modèle simplifié : une Machine de Turing',
             'message': "Un ordinateur exécute une séquence d'instructions",
             'points': [{'label': 'ENTRÉES', 'detail': 'Ordre + examens'},
                        {'label': 'MACHINE', 'detail': 'Lire • Décider • Calculer • Écrire'},
                        {'label': 'SORTIE', 'detail': 'Ordre confirmé'}],
             'speaker_notes': 'Le schéma simplifie volontairement. Une machine de Turing sait lire '
                              'une instruction, agir selon son état, écrire ou modifier une '
                              "donnée, puis passer à l'instruction suivante.\n"
                              'Dans Lab Composer, les « instructions » permettent de lire les '
                              'informations saisies, vérifier le patient, ajouter les examens, '
                              "enregistrer l'ordre et afficher la confirmation.\n"
                              'Le concept important pour un PO : aucune interface ne produit seule '
                              'le résultat ; elle déclenche des instructions exécutées par des '
                              'composants logiciels.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-05-turing-machine.svg',
                         'alt': 'Entrées, machine exécutant le programme et sortie confirmée'}},
            {'number': 6,
             'title': 'Les quatre composants essentiels',
             'message': 'CPU, RAM, disque et réseau ont des rôles complémentaires',
             'points': [{'label': 'CPU', 'detail': 'Exécute les instructions'},
                        {'label': 'RAM', 'detail': 'Mémoire temporaire rapide'},
                        {'label': 'DISQUE', 'detail': 'Données persistantes'},
                        {'label': 'RÉSEAU', 'detail': 'Échange entre machines'}],
             'speaker_notes': 'CPU : unité de calcul. RAM : espace de travail rapide mais '
                              'temporaire. Disque : stockage durable. Réseau : liaison avec les '
                              'autres machines ou systèmes.\n'
                              'Analogie : une paillasse de laboratoire. Le CPU traite, la RAM '
                              'contient les éléments immédiatement utiles, le disque est '
                              "l'archivage, le réseau correspond aux tubes ou systèmes qui "
                              'transportent les demandes.\n'
                              "Pour Lab Composer installé en interne : l'application peut "
                              "s'exécuter sur des serveurs de l'établissement, avec accès réseau "
                              'aux instruments, IFT ou HL7.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-06-computer.svg',
                         'alt': 'Rôles du processeur, de la mémoire, du disque et du réseau'}},
            {'number': 7,
             'title': 'Créer un ordre dans Lab Composer',
             'message': 'Les données passent par plusieurs composants',
             'points': [{'label': 'Utilisateur', 'detail': 'Saisie'},
                        {'label': 'RAM', 'detail': 'Valeurs en mémoire'},
                        {'label': 'CPU', 'detail': 'Vérifications'},
                        {'label': 'DISQUE', 'detail': 'Ordre enregistré'},
                        {'label': 'RÉSEAU', 'detail': "Réponse à l'interface"}],
             'speaker_notes': "Dans une architecture locale, l'écran collecte les données. Elles "
                              'sont envoyées au serveur, chargées en mémoire pour être vérifiées, '
                              'puis traitées par le programme.\n'
                              "Si toutes les règles sont satisfaites, l'ordre est écrit sur le "
                              'disque dans MariaDB.\n'
                              'Le résultat revient au navigateur via le réseau pour afficher « '
                              'ordre enregistré ».\n'
                              "La création d'ordre peut durer quelques centaines de millisecondes "
                              'ou plusieurs secondes selon les validations, les intégrations et la '
                              'charge.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-07-order-processing.svg',
                         'alt': 'Parcours d’une saisie web par le serveur et le stockage'}},
            {'type': 'section_divider', 'title': "Qu'est-ce qu'un programme ?"},
            {'number': 8,
             'title': "Qu'est-ce qu'un programme ?",
             'message': "Une suite d'instructions lisible par une machine",
             'points': [{'label': '1', 'detail': "Lire l'identifiant patient"},
                        {'label': '2', 'detail': "Vérifier l'existence"},
                        {'label': '3', 'detail': 'Ajouter les examens'},
                        {'label': '4', 'detail': "Enregistrer l'ordre"},
                        {'label': '5', 'detail': 'Afficher la confirmation'}],
             'speaker_notes': "Un programme est une suite d'instructions ordonnée.\n"
                              'Le langage humain et le code sont différents : le code décrit '
                              "précisément les actions que l'application doit réaliser.\n"
                              "Exemple métier : pour l'ordre, l'application lit l'identifiant "
                              'patient, vérifie son existence, ajoute les examens demandés, '
                              "enregistre l'ordre puis confirme au biologiste.\n"
                              'Chaque étape peut échouer : patient inconnu, examen incompatible, '
                              'base indisponible. Ces cas sont donc eux-mêmes prévus par les '
                              'instructions.',
             'minutes': 4,
             'type': 'content'},
            {'number': 9,
             'title': 'Les variables : des données nommées',
             'message': "Une variable conserve une valeur pendant l'exécution",
             'points': [{'label': 'PatientId', 'detail': 'P-10452'},
                        {'label': 'Nom', 'detail': 'Dupont'},
                        {'label': 'Priorité', 'detail': 'Urgente'}],
             'speaker_notes': 'Une variable est une zone où le programme conserve une donnée. Elle '
                              'possède un nom lisible et une valeur.\n'
                              "PatientId contient l'identifiant du patient. Nom contient le nom. "
                              'Priorité contient « urgente » ou une autre valeur métier.\n'
                              'Les règles peuvent utiliser ces variables : si la priorité est '
                              'urgente, appliquer la validation appropriée.\n'
                              'Dans le modèle de données, ces valeurs peuvent ensuite être '
                              'enregistrées dans MariaDB.',
             'minutes': 4,
             'type': 'content'},
            {'number': 10,
             'title': 'Les conditions : suivre une règle',
             'message': 'Le programme choisit une voie selon le contexte',
             'points': [{'label': 'SI', 'detail': 'patient existe'},
                        {'label': 'ALORS', 'detail': "Créer l'ordre"},
                        {'label': 'SINON', 'detail': "Afficher l'erreur"}],
             'speaker_notes': "Une condition permet d'appliquer une règle.\n"
                              "Si le patient existe, l'application peut poursuivre ; sinon elle "
                              "affiche une erreur et ne crée pas d'ordre.\n"
                              'Autres exemples : laboratoire absent, examen interdit pour le '
                              'patient, priorité obligatoire. Les conditions sont des règles '
                              'explicites.\n'
                              'Une User Story peut donc cacher plusieurs variantes : scénario '
                              'nominal, erreur métier, données manquantes, timeout ou doublon.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-10-condition.svg',
                         'alt': 'Branche SI, ALORS et SINON selon la présence du patient'}},
            {'number': 11,
             'title': 'Les boucles : répéter pour plusieurs examens',
             'message': 'Une boucle traite chaque élément de la liste',
             'points': [{'label': 'Pour chaque examen', 'detail': 'Exam. 1'},
                        {'label': 'Exam. 2', 'detail': 'Exam. 3'},
                        {'label': 'résultat', 'detail': 'Résultats validés'}],
             'speaker_notes': "Une boucle répète une action pour chaque élément d'une liste.\n"
                              "Dans Lab Composer, pour chaque examen demandé, l'application peut "
                              "vérifier le code, vérifier la compatibilité, ajouter l'examen à "
                              "l'ordre et déclencher les règles associées.\n"
                              "Plus la liste contient d'éléments, plus le traitement demande du "
                              'temps. Le coût peut aussi augmenter si chaque examen déclenche une '
                              'validation externe ou un appel réseau.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-11-loop.svg',
                         'alt': 'Traitement répété de chaque examen avant de compléter l’ordre'}},
            {'number': 12,
             'title': 'Les fonctions : donner un nom à une action',
             'message': 'Une fonction rassemble des instructions réutilisables',
             'points': [{'label': 'VerifierPatient()', 'detail': 'Identité + dossier'},
                        {'label': 'CalculerAge()', 'detail': 'Date de naissance'},
                        {'label': 'CreerOrdre()', 'detail': 'Patient + examens'}],
             'speaker_notes': "Une fonction est un bloc d'instructions nommé.\n"
                              'Elle rend le code plus lisible et évite de répéter les mêmes '
                              'actions.\n'
                              'VerifierPatient() peut vérifier plusieurs informations ; '
                              'CalculerAge() peut prendre une date de naissance et produire un âge '
                              '; CreerOrdre() peut centraliser les validations.\n'
                              'Pour un PO, une fonction correspond à une compétence métier '
                              'identifiée. Elle peut toutefois cacher plusieurs systèmes ou '
                              'beaucoup de règles.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-12-functions.svg',
                         'alt': 'Entrées transmises à une fonction et résultat produit'}},
            {'number': 13,
             'title': "L'abstraction : utiliser sans connaître l'intérieur",
             'message': 'Comme un analyseur : interface simple, mécanisme complexe',
             'points': [{'label': 'Appel simple', 'detail': 'VerifierPatient()'},
                        {'label': 'Boîte noire', 'detail': 'Règles internes'},
                        {'label': 'Résultat', 'detail': 'Patient valide'}],
             'speaker_notes': "L'abstraction cache les détails complexes derrière une interface "
                              'simple.\n'
                              "L'utilisateur utilise Lab Composer sans connaître les requêtes SQL, "
                              'les appels API ou les validations.\n'
                              'Une équipe peut aussi utiliser une fonction sans connaître toutes '
                              'ses instructions.\n'
                              "Cependant, l'abstraction ne supprime pas les contraintes : "
                              'disponibilité, performance, erreurs et données restent nécessaires.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-13-abstraction.svg',
                         'alt': 'Interface simple autour d’un mécanisme logiciel complexe'}},
            {'number': 14,
             'title': 'Synthèse : quatre briques du programme',
             'message': 'Variables, conditions, boucles et fonctions',
             'points': [{'label': 'VARIABLE', 'detail': 'Conserve les données'},
                        {'label': 'CONDITION', 'detail': 'Décide'},
                        {'label': 'BOUCLE', 'detail': 'Répète'},
                        {'label': 'FONCTION', 'detail': 'Organise'}],
             'speaker_notes': "Reprendre les quatre concepts avec un exemple d'ordre.\n"
                              'Variables : PatientId, Nom, Priorité.\n'
                              'Conditions : le patient existe-t-il ?\n'
                              'Boucles : traiter chaque examen.\n'
                              'Fonctions : VérifierPatient(), CalculerAge(), CréerOrdre().\n'
                              'Ce vocabulaire permet déjà de comprendre une User Story comme une '
                              'description des données, décisions, répétitions et actions '
                              'attendues.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-14-concepts.svg',
                         'alt': 'Variables, conditions, boucles et fonctions'}},
            {'type': 'section_divider', 'title': 'Les langages de programmation'},
            {'number': 15,
             'title': 'Pourquoi existe-t-il plusieurs langages ?',
             'message': 'Chaque langage est adapté à une technologie ou un usage',
             'points': [{'label': 'C#', 'detail': 'Logique serveur'},
                        {'label': 'TypeScript', 'detail': 'Interface Angular'},
                        {'label': 'SQL', 'detail': 'Données'},
                        {'label': 'PowerShell', 'detail': 'Automatisation'}],
             'speaker_notes': 'Les langages ne sont pas concurrents sur un même écran : ils '
                              'interviennent à des endroits différents.\n'
                              'C# sert principalement au back-end ASP.NET Core.\n'
                              "TypeScript développe l'interface Angular.\n"
                              'SQL interroge ou modifie MariaDB.\n'
                              "PowerShell automatise des tâches d'exploitation.\n"
                              'Un langage est donc un outil, choisi selon les contraintes du '
                              'composant.',
             'minutes': 3,
             'type': 'content'},
            {'number': 16,
             'title': "Les langages utilisés dans l'entreprise",
             'message': 'Du navigateur au serveur, puis au système sur place',
             'points': [{'label': 'Navigateur', 'detail': 'TypeScript + Angular'},
                        {'label': 'Serveur', 'detail': 'C# + ASP.NET Core'},
                        {'label': 'BDD', 'detail': 'SQL + MariaDB'},
                        {'label': 'Installation', 'detail': 'PowerShell'}],
             'speaker_notes': "Présenter le trajet d'une donnée pour introduire les technologies.\n"
                              'Angular affiche les écrans. C# implémente les règles serveur. SQL '
                              "échange avec MariaDB. PowerShell facilite l'installation, les "
                              'sauvegardes ou les opérations.\n'
                              "Pour le PO, l'enjeu n'est pas d'écrire ces langages, mais de "
                              "comprendre qu'une évolution peut traverser plusieurs langages.",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-16-language-stack.svg',
                         'alt': 'Langages employés dans le navigateur, le serveur, la base et '
                                'l’installation'}},
            {'number': 17,
             'title': 'Code → compilation → application',
             'message': 'Le code est transformé avant exécution',
             'points': [{'label': 'CODE C#', 'detail': 'Instructions source'},
                        {'label': 'COMPILATION', 'detail': 'Vérifie et produit'},
                        {'label': 'APPLICATION', 'detail': 'Exécutable déployé'}],
             'speaker_notes': 'La compilation transforme le code source en une forme '
                              "compréhensible par l'exécution.\n"
                              'Elle peut détecter certaines erreurs avant la mise en production.\n'
                              "L'application compilée est ensuite déployée sur le serveur du "
                              'laboratoire.\n'
                              'Dans un environnement on premise, une nouvelle compilation '
                              'correspond généralement à une nouvelle version installée sur le '
                              'réseau interne.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-17-compilation.svg',
                         'alt': 'Transformation du code source en application déployée'}},
            {'type': 'section_divider', 'title': 'Développement collaboratif'},
            {'number': 18,
             'title': 'Pourquoi Git existe ?',
             'message': "Garder l'historique et travailler à plusieurs",
             'points': [{'label': 'AVANT', 'detail': 'Fichiers écrasés'},
                        {'label': 'MAINTENANT', 'detail': 'Historique partagé'},
                        {'label': 'RÉSOLUTION', 'detail': 'Convergence contrôlée'}],
             'speaker_notes': "Avant Git, partager un fichier pouvait écraser le travail d'un "
                              'autre développeur.\n'
                              "Git conserve les modifications sous forme d'historique. Il permet "
                              'de savoir qui a changé quoi, de revenir à une version et de '
                              'fusionner les contributions.\n'
                              'Pour Lab Composer, plusieurs équipes peuvent travailler sur '
                              "l'écran, l'API, les protocoles ou l'installation sans perdre les "
                              'changements validés.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-18-git-history.svg',
                         'alt': 'Comparaison entre les fichiers écrasés et l’historique Git '
                                'partagé'}},
            {'number': 19,
             'title': 'Repository et commits',
             'message': 'Le repository contient le projet ; le commit garde une modification',
             'points': [{'label': 'Repository', 'detail': 'Projet complet'},
                        {'label': 'Commit 1', 'detail': "Ajouter l'écran"},
                        {'label': 'Commit 2', 'detail': "Ajouter l'API"},
                        {'label': 'Commit 3', 'detail': 'Enregistrer priorité'}],
             'speaker_notes': 'Un repository est un espace de stockage du code.\n'
                              "Un commit est une photographie validée d'un ensemble de "
                              "modifications, accompagnée d'un message.\n"
                              "Exemple : commit sur l'écran pour Priorité clinique, puis commit "
                              "sur l'API, puis commit sur MariaDB.\n"
                              "L'historique permet aux développeurs de comprendre la progression "
                              'et aux équipes de revenir à une version connue.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-19-commits.svg',
                         'alt': 'Repository et progression du changement à travers trois commits'}},
            {'number': 20,
             'title': 'Les branches : isoler une évolution',
             'message': 'main reste stable pendant la création de la fonctionnalité',
             'points': [{'label': 'main', 'detail': 'Produit stable'},
                        {'label': 'feature/order', 'detail': 'Priorité clinique'},
                        {'label': 'merge', 'detail': 'Après revue'}],
             'speaker_notes': 'Une branche crée une ligne de travail indépendante.\n'
                              'La branche main représente généralement le produit stable.\n'
                              'La branche feature/order contient les changements pour une '
                              'évolution sans perturber directement la version principale.\n'
                              'Après revue et tests, les modifications peuvent être fusionnées.\n'
                              "Pour un PO : une branche n'est pas une livraison et une "
                              'fonctionnalité peut être développée sans être encore mise en '
                              'production.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-20-branches.svg',
                         'alt': 'Branche de fonctionnalité fusionnée dans main après revue'}},
            {'number': 21,
             'title': 'Pull Request et revue',
             'message': 'Une Pull Request demande une validation avant fusion',
             'points': [{'label': 'MODIFICATIONS', 'detail': 'Code proposé'},
                        {'label': 'REVUE', 'detail': 'Design + règles'},
                        {'label': 'TESTS', 'detail': 'Qualité'},
                        {'label': 'FUSION', 'detail': 'Code intégré'}],
             'speaker_notes': 'Une Pull Request propose les changements et déclenche une revue.\n'
                              'Les développeurs vérifient la lisibilité, les effets secondaires, '
                              'les erreurs et les tests.\n'
                              "D'autres rôles peuvent être associés : architecte, expert HL7, "
                              'responsable qualité ou testeur.\n'
                              "Une revue n'augmente pas seulement la qualité ; elle peut révéler "
                              "une complexité non prévue dans l'estimation.",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-21-pull-request.svg',
                         'alt': 'Étapes de revue, tests et fusion d’une Pull Request'}},
            {'number': 22,
             'title': 'Release et versioning',
             'message': 'Une version produit assemble plusieurs évolutions',
             'points': [{'label': '25.04', 'detail': 'Release avril'},
                        {'label': '25.06', 'detail': 'Release juin'},
                        {'label': '26.02', 'detail': 'Release février'}],
             'speaker_notes': 'Une release regroupe plusieurs changements dans une version '
                              'livrable.\n'
                              'Chez un éditeur, les numéros peuvent représenter une année et un '
                              'mois.\n'
                              'Exemples : 25.04, 25.06, 26.02.\n'
                              'Une US peut être développée sur une branche puis intégrée à une '
                              'release selon les tests, validations, migrations et fenêtres de '
                              'déploiement.\n'
                              'Le PO doit distinguer « développé » de « livré ».',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-22-releases.svg',
                         'alt': 'Chronologie de versions et distinction entre développement et '
                                'livraison'}},
            {'type': 'section_divider', 'title': "Les types d'applications"},
            {'number': 23,
             'title': "Vue globale : trois types d'applications",
             'message': 'Scripts, services et applications web répondent à des besoins différents',
             'points': [{'label': 'SCRIPT', 'detail': 'Automatiser une tâche'},
                        {'label': 'SERVICE', 'detail': 'Fonctionner en continu'},
                        {'label': 'WEB', 'detail': 'Interface utilisateur'}],
             'speaker_notes': "Les logiciels ne se présentent pas tous sous la forme d'une "
                              'application visible.\n'
                              'Un script exécute une séquence limitée.\n'
                              'Un service tourne en permanence et écoute ou traite.\n'
                              'Une application web présente une interface et dialogue avec des '
                              'services.\n'
                              'Dans Lab Composer : un script peut installer, un service peut '
                              'recevoir HL7, une application web permet au biologiste de créer '
                              "l'ordre.",
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-23-app-types.svg',
                         'alt': 'Comparaison des scripts, services en continu et applications '
                                'web'}},
            {'number': 24,
             'title': 'Les scripts : automatiser une tâche précise',
             'message': 'PowerShell peut préparer une installation ou un diagnostic',
             'points': [{'label': 'ÉTAPE 1', 'detail': 'Sauvegarde'},
                        {'label': 'ÉTAPE 2', 'detail': 'Configuration'},
                        {'label': 'ÉTAPE 3', 'detail': 'Contrôle'},
                        {'label': 'RÉSULTAT', 'detail': 'Tâche répétable'}],
             'speaker_notes': 'Un script est utile pour une tâche automatique et limitée.\n'
                              'PowerShell peut vérifier une installation, sauvegarder une '
                              'configuration ou préparer un déploiement on premise.\n'
                              "L'avantage est la répétition fiable.\n"
                              "La limite est qu'un script ne constitue pas toujours une interface "
                              'métier continue et peut nécessiter une maintenance.',
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-24-script-steps.svg',
                         'alt': 'Étapes de sauvegarde, configuration et contrôle d’un script'}},
            {'number': 25,
             'title': 'Les services : travailler en arrière-plan',
             'message': 'Les connexions et protocoles tournent sans écran',
             'points': [{'label': 'INSTRUMENT', 'detail': 'ASTM'},
                        {'label': 'CONNECTEUR', 'detail': 'Service middleware'},
                        {'label': 'LAB COMPOSER', 'detail': 'Réception / commandes'}],
             'speaker_notes': 'Un service fonctionne en continu.\n'
                              'Un driver HL7 ou un connecteur ASTM peut recevoir des messages, '
                              'valider leur structure, traduire les données et les transmettre.\n'
                              "Ces composants peuvent fonctionner même si aucun utilisateur n'a "
                              'ouvert Lab Composer.\n'
                              'Une évolution peut donc concerner un producteur, un service '
                              'intermédiaire et plusieurs destinataires.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-25-middleware.svg',
                         'alt': 'Service middleware reliant un instrument ASTM à Lab Composer'}},
            {'number': 26,
             'title': "Les applications Web : l'expérience utilisateur",
             'message': "Lab Composer et l'IFT ont des rôles complémentaires",
             'points': [{'label': 'LAB COMPOSER', 'detail': "Saisie de l'ordre"},
                        {'label': 'IFT', 'detail': 'Consultation / suivi'},
                        {'label': 'ANGULAR', 'detail': 'Interface web'},
                        {'label': 'API', 'detail': 'Échanges métier'}],
             'speaker_notes': "Lab Composer permet au biologiste de créer l'ordre.\n"
                              "L'IFT peut en afficher les données ou suivre le flux.\n"
                              "Dans une architecture web moderne, Angular affiche l'écran et "
                              'appelle des API.\n'
                              'Les interfaces peuvent être différentes tout en partageant la même '
                              'logique serveur et les mêmes données.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-26-web-roles.svg',
                         'alt': 'Lab Composer et IFT utilisent des services métier partagés'}},
            {'type': 'section_divider', 'title': 'Architecture Web moderne'},
            {'number': 27,
             'title': 'Principe client / serveur',
             'message': 'Le client demande ; le serveur prépare et sécurise',
             'points': [{'label': 'CLIENT', 'detail': 'Navigateur Angular'},
                        {'label': 'REQUÊTE', 'detail': "Créer l'ordre"},
                        {'label': 'SERVEUR', 'detail': 'API ASP.NET Core'},
                        {'label': 'RÉPONSE', 'detail': 'Résultat'}],
             'speaker_notes': "Le client est l'application utilisée par l'utilisateur. Le serveur "
                              'reçoit une demande, applique les règles, accède aux données et '
                              'renvoie une réponse.\n'
                              'Le navigateur ne doit pas être considéré comme la seule source de '
                              'vérité : une règle sensible doit être vérifiée côté serveur.\n'
                              "Exemple : empêcher la création d'un ordre incomplet ou non "
                              'autorisé.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-27-client-server.svg',
                         'alt': 'Requête du client et réponse du serveur applicatif'}},
            {'number': 28,
             'title': 'Architecture globale cible',
             'message': 'Trois couches principales et des intégrations métier',
             'points': [{'label': 'ANGULAR', 'detail': 'Front-End'},
                        {'label': 'ASP.NET CORE', 'detail': 'Back-End / API'},
                        {'label': 'MARIADB', 'detail': 'Base de données'},
                        {'label': 'HL7 / ASTM / REST', 'detail': 'Protocoles'}],
             'speaker_notes': "Architecture cible : Angular pour l'interface, ASP.NET Core pour "
                              'les API et les règles, MariaDB pour les données.\n'
                              'HL7 et ASTM permettent les échanges avec les systèmes et '
                              'équipements. REST permet des intégrations API.\n'
                              'Le produit est généralement déployé on premise : les composants '
                              "sont installés dans l'environnement du laboratoire.\n"
                              "Cette vue doit devenir un réflexe lors de l'analyse d'une User "
                              'Story.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-28-architecture.svg',
                         'alt': 'Couches Angular, ASP.NET Core et MariaDB, avec intégrations '
                                'métier'}},
            {'number': 29,
             'title': 'Responsabilités du Front-End',
             'message': "Angular rend l'action compréhensible et guide l'utilisateur",
             'points': [{'label': 'AFFICHER', 'detail': 'Écrans et données'},
                        {'label': 'SAISIR', 'detail': 'Patient + examens'},
                        {'label': 'VALIDER', 'detail': 'Champs obligatoires'},
                        {'label': 'APPELER', 'detail': 'API REST'}],
             'speaker_notes': 'Le Front-End Angular affiche les écrans, organise la saisie et '
                              'fournit les retours immédiats.\n'
                              "Il vérifie par exemple qu'un champ est rempli avant l'envoi.\n"
                              "Il traduit les réponses de l'API en messages compréhensibles.\n"
                              "Certaines validations sont répétées côté serveur pour éviter qu'une "
                              "demande directe ne contourne l'interface.",
             'minutes': 4,
             'type': 'content'},
            {'number': 30,
             'title': 'Responsabilités du Back-End',
             'message': 'ASP.NET Core applique les règles et protège les données',
             'points': [{'label': 'RECEVOIR', 'detail': 'Requête HTTP'},
                        {'label': 'VALIDER', 'detail': 'Règles métier'},
                        {'label': 'ORCHESTRER', 'detail': 'Services'},
                        {'label': 'PERSISTER', 'detail': 'Base de données'}],
             'speaker_notes': 'Le Back-End reçoit les demandes via des API.\n'
                              'Il vérifie les règles métier : patient valide, examens compatibles, '
                              'priorité autorisée.\n'
                              'Il appelle les composants nécessaires puis accède à MariaDB.\n'
                              'Il renvoie une réponse structurée : succès ou erreur, avec les '
                              "informations utiles à l'interface.",
             'minutes': 5,
             'type': 'content'},
            {'number': 31,
             'title': 'Responsabilités de la base de données',
             'message': 'MariaDB conserve les données de façon organisée et durable',
             'points': [{'label': 'TABLES', 'detail': 'Patient • Ordre • Examen'},
                        {'label': 'LIENS', 'detail': 'Relations'},
                        {'label': 'CONTRAINTES', 'detail': 'Doublons • intégrité'},
                        {'label': 'TRANSACTIONS', 'detail': 'Tout ou rien'}],
             'speaker_notes': 'MariaDB stocke les données structurées et garantit des relations '
                              'cohérentes.\n'
                              'Une Patient peut être liée à plusieurs Ordres ; un Ordre peut '
                              'contenir plusieurs Examens.\n'
                              'Les contraintes empêchent certaines erreurs : identifiant absent, '
                              'relation invalide, doublon.\n'
                              'Les transactions permettent de valider ensemble plusieurs écritures '
                              'liées.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-31-relational-db.svg',
                         'alt': 'Tables reliées et transactions garantissant les données'}},
            {'number': 32,
             'title': "Cycle complet d'une requête",
             'message': "Chaque couche transforme ou sécurise l'information",
             'points': [{'label': 'Utilisateur', 'detail': 'Clique'},
                        {'label': 'Angular', 'detail': 'Prépare'},
                        {'label': 'API', 'detail': 'Valide'},
                        {'label': 'BDD', 'detail': 'Enregistre'},
                        {'label': 'API', 'detail': 'Répond'},
                        {'label': 'Angular', 'detail': 'Confirme'}],
             'speaker_notes': 'Décrire une lecture progressive :\n'
                              "1. L'utilisateur clique sur « enregistrer ».\n"
                              '2. Angular prépare une requête.\n'
                              '3. ASP.NET Core valide les règles.\n'
                              '4. MariaDB enregistre les données.\n'
                              "5. L'API renvoie le résultat.\n"
                              '6. Angular affiche la confirmation.\n'
                              'Chaque flèche peut échouer. Il faut donc prévoir les cas techniques '
                              'et métier.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-32-request-cycle.svg',
                         'alt': 'Cycle entre utilisateur, Angular, API et base de données'}},
            {'number': 33,
             'title': "Exemple réel : création d'un ordre",
             'message': "Du clic utilisateur jusqu'à l'enregistrement durable",
             'points': [{'label': '1', 'detail': 'Saisie'},
                        {'label': '2', 'detail': 'POST /orders'},
                        {'label': '3', 'detail': 'Vérification'},
                        {'label': '4', 'detail': 'INSERT'},
                        {'label': '5', 'detail': '202 + ID'},
                        {'label': '6', 'detail': 'Confirmation'}],
             'speaker_notes': 'Le biologiste saisit un patient et les examens.\n'
                              "Angular envoie une requête API pour créer l'ordre.\n"
                              'ASP.NET Core vérifie les données et les règles métier.\n'
                              "MariaDB enregistre l'ordre et ses examens.\n"
                              "La réponse contient l'identifiant ou les informations nécessaires.\n"
                              "Angular affiche enfin que l'ordre est enregistré.\n"
                              "Si une étape échoue, l'utilisateur doit recevoir un message utile "
                              'sans ordre partiellement créé.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-33-order-creation.svg',
                         'alt': 'Étapes de création d’un ordre entre saisie et confirmation'}},
            {'type': 'section_divider', 'title': 'Les bases de données'},
            {'number': 34,
             'title': 'Pourquoi une base de données ?',
             'message': 'Une donnée durable doit survivre aux usages et aux redémarrages',
             'points': [{'label': 'Mémoire', 'detail': 'Temporaire'},
                        {'label': 'Disque', 'detail': 'Persistant'},
                        {'label': 'Base', 'detail': 'Structuré + consultable'},
                        {'label': 'Sauvegarde', 'detail': 'Récupération'}],
             'speaker_notes': "Une variable disparaît quand le programme s'arrête. MariaDB "
                              'conserve les ordres, patients et examens sur disque.\n'
                              'La base permet aussi de rechercher, relier et contrôler les '
                              'données.\n'
                              'Une sauvegarde ajoute une stratégie de récupération.\n'
                              'Pour un laboratoire, cela permet de retrouver les ordres après '
                              'redémarrage du serveur ou incident.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-34-storage.svg',
                         'alt': 'Mémoire temporaire, disque, base structurée et sauvegarde'}},
            {'number': 35,
             'title': 'Modèle relationnel : Patient → Ordre → Examen',
             'message': 'Les données sont reliées par des identifiants',
             'points': [{'label': 'PATIENT', 'detail': 'PatientId'},
                        {'label': 'ORDRE', 'detail': 'PatientId + OrderId'},
                        {'label': 'EXAMEN', 'detail': 'OrderId + ExamCode'}],
             'speaker_notes': 'Le modèle relationnel organise les données en tables reliées.\n'
                              'Un patient possède plusieurs ordres.\n'
                              'Un ordre contient plusieurs examens.\n'
                              'Des identifiants permettent de retrouver les relations sans '
                              'dupliquer toutes les informations.\n'
                              "Cette structure facilite les recherches : tous les examens d'un "
                              "ordre ou tous les ordres d'un patient.",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-35-data-model.svg',
                         'alt': 'Relations Patient, Ordre et Examen par leurs identifiants'}},
            {'number': 36,
             'title': 'CRUD : les quatre opérations sur les données',
             'message': 'Toute fonctionnalité manipule des données',
             'points': [{'label': 'CREATE', 'detail': 'Créer'},
                        {'label': 'READ', 'detail': 'Lire'},
                        {'label': 'UPDATE', 'detail': 'Modifier'},
                        {'label': 'DELETE', 'detail': 'Supprimer'}],
             'speaker_notes': 'CRUD décrit les quatre opérations principales.\n'
                              'Créer un ordre, lire un ordre, modifier sa priorité, supprimer ou '
                              'annuler selon les règles.\n'
                              'Dans un produit middleware, « supprimer » est souvent remplacé par '
                              'une annulation ou un état, pour conserver la traçabilité.\n'
                              "Une User Story peut être simple à l'écran mais modifier plusieurs "
                              'opérations CRUD.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-36-crud.svg',
                         'alt': 'Opérations Create, Read, Update et Delete sur une donnée'}},
            {'number': 37,
             'title': "ACID : fiabilité d'une transaction",
             'message': 'Atomicité, cohérence, isolation et durabilité',
             'points': [{'label': 'ATOMICITÉ', 'detail': 'Tout ou rien'},
                        {'label': 'COHÉRENCE', 'detail': 'Règles respectées'},
                        {'label': 'ISOLATION', 'detail': 'Usages séparés'},
                        {'label': 'DURABILITÉ', 'detail': 'Donnée conservée'}],
             'speaker_notes': 'Version vulgarisée :\n'
                              "Atomicité : l'opération complète réussit ou rien n'est enregistré.\n"
                              'Cohérence : les règles sont respectées.\n'
                              'Isolation : deux utilisateurs ne perturbent pas mutuellement la '
                              'même donnée.\n'
                              'Durabilité : une donnée validée reste conservée.\n'
                              'Exemple : un ordre et ses examens sont enregistrés ensemble.',
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-37-acid.svg',
                         'alt': 'Quatre propriétés ACID d’une transaction fiable'}},
            {'number': 38,
             'title': 'SQL simple : lire les données utiles',
             'message': 'SELECT, WHERE et une jointure maximum',
             'points': [{'label': 'SELECT', 'detail': 'Champs affichés'},
                        {'label': 'FROM', 'detail': 'Tables'},
                        {'label': 'WHERE', 'detail': 'Filtre'},
                        {'label': 'JOIN', 'detail': 'Relier deux tables'}],
             'speaker_notes': 'Une requête SQL recherche des données.\n'
                              'SELECT indique les colonnes. FROM indique la table principale. '
                              'WHERE filtre les lignes. JOIN relie une autre table.\n'
                              "Exemple métier : afficher les examens d'un ordre. Une jointure "
                              "entre l'ordre et ses examens suffit.\n"
                              "Pour un PO, il n'est pas nécessaire d'écrire SQL. Il faut "
                              "comprendre qu'une recherche peut être rapide ou coûteuse selon les "
                              'données et les filtres.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-38-sql-query.svg',
                         'alt': 'Étapes SELECT, FROM, WHERE et JOIN pour lire les données'}},
            {'type': 'section_divider',
             'title': 'Pourquoi certaines User Stories coûtent cher ?'},
            {'number': 39,
             'title': 'Changement simple : modifier un texte',
             'message': "Peu d'impacts techniques, faible risque",
             'points': [{'label': 'ÉCRAN', 'detail': 'Libellé changé'},
                        {'label': 'API', 'detail': 'Inchangée'},
                        {'label': 'BDD', 'detail': 'Inchangée'},
                        {'label': 'TEST', 'detail': 'Visuel'}],
             'speaker_notes': "Exemple : remplacer « Créer » par « Enregistrer l'ordre ».\n"
                              'Une modification de libellé peut être limitée au Front-End.\n'
                              "Il faut tout de même vérifier la localisation, les tests d'écran et "
                              "le contexte d'accessibilité.\n"
                              'Cet exemple aide à distinguer une modification visible peu risquée '
                              "d'une évolution métier.",
             'minutes': 3,
             'type': 'content'},
            {'number': 40,
             'title': "Ajout d'un champ : un impact en chaîne",
             'message': 'Le nouveau champ traverse plusieurs couches',
             'points': [{'label': 'ANGULAR', 'detail': 'Champ Priorité'},
                        {'label': 'API', 'detail': 'Validation'},
                        {'label': 'MARIADB', 'detail': 'Nouvelle colonne'},
                        {'label': 'TESTS', 'detail': 'Affichage + erreur'}],
             'speaker_notes': "Ajouter le champ « Priorité clinique » n'est pas uniquement "
                              'dessiner une liste.\n'
                              'Angular doit afficher la valeur.\n'
                              "L'API doit recevoir, valider et transmettre la donnée.\n"
                              'MariaDB doit stocker la colonne ou la relation.\n'
                              'Les scénarios incluent obligatoire/optionnel, valeurs autorisées, '
                              'historique et API existantes.\n'
                              'Le coût augmente avec la complexité des données.',
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-40-field-impact.svg',
                         'alt': 'Propagation d’un nouveau champ à travers interface, API et base'}},
            {'number': 41,
             'title': 'Modification de workflow : impacts transverses',
             'message': 'Front, back, base, tests, documentation et migration',
             'points': [{'label': 'FRONT', 'detail': 'Nouvel écran'},
                        {'label': 'BACK', 'detail': 'Règles'},
                        {'label': 'BDD', 'detail': 'Modèle'},
                        {'label': 'TEST', 'detail': 'Scénarios'},
                        {'label': 'DOC', 'detail': 'Manuel'},
                        {'label': 'MIGRATION', 'detail': 'Données'}],
             'speaker_notes': "Modifier un workflow peut changer l'ordre des étapes, les "
                              'validations ou les décisions.\n'
                              'Chaque couche peut être concernée.\n'
                              'Il faut mettre à jour les tests, la documentation et une migration '
                              'si des données existantes doivent être adaptées.\n'
                              'Exemple : rendre la priorité obligatoire pour certains types '
                              "d'ordres.\n"
                              "Le nombre de cas doit être estimé avec l'équipe.",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-41-workflow-impact.svg',
                         'alt': 'Impacts d’un workflow sur le front, back, base, tests et '
                                'documentation'}},
            {'number': 42,
             'title': 'Cas réel middleware : ajouter « Priorité clinique »',
             'message': 'Une donnée métier peut impacter tout le système',
             'points': [{'label': 'ÉCRAN', 'detail': 'Liste de priorités'},
                        {'label': 'API', 'detail': 'Contrôle des valeurs'},
                        {'label': 'BDD', 'detail': 'Stockage + historique'},
                        {'label': 'HL7', 'detail': 'Mapping du champ'},
                        {'label': 'ASTM', 'detail': 'Compatibilité'},
                        {'label': 'IFT', 'detail': 'Affichage'}],
             'speaker_notes': 'Cas réaliste : ajouter « Priorité clinique » à Lab Composer.\n'
                              'Front-End : saisie, affichage et traduction.\n'
                              'API : validation des valeurs autorisées.\n'
                              'BDD : stockage, migration et historique.\n'
                              'HL7 : mapping vers un segment ou champ compatible.\n'
                              'ASTM : prise en charge selon les équipements.\n'
                              'IFT : affichage dans les interfaces.\n'
                              'Tests : erreurs, priorités multiples, anciens ordres et '
                              'intégrations.\n'
                              'La complexité vient des contrats entre les systèmes.',
             'minutes': 6,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-42-middleware-integration.svg',
                         'alt': 'Échanges du middleware avec Lab Composer, IFT et instruments'}},
            {'type': 'section_divider', 'title': 'Conclusion'},
            {'number': 43,
             'title': 'Synthèse visuelle',
             'message': 'Ordinateur → Programme → Architecture → Produit',
             'points': [{'label': 'ORDINATEUR', 'detail': 'CPU • RAM • DISQUE'},
                        {'label': 'PROGRAMME', 'detail': 'Données • règles'},
                        {'label': 'LANGAGES', 'detail': 'C# • TS • SQL'},
                        {'label': 'GIT', 'detail': 'Collaboration'},
                        {'label': 'WEB', 'detail': 'Angular • API • BDD'},
                        {'label': 'PRODUIT', 'detail': 'Lab Composer'}],
             'speaker_notes': 'Synthétiser le parcours complet.\n'
                              'Un ordre est porté par des données stockées dans une mémoire '
                              'persistante.\n'
                              'Des programmes exécutent les règles.\n'
                              'Plusieurs langages interviennent.\n'
                              'Git permet de construire et revoir les changements.\n'
                              "L'architecture web relie l'interface, le serveur et la base.\n"
                              'Le produit délivre la fonctionnalité au biologiste.',
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-43-synthesis.svg',
                         'alt': 'Synthèse allant des composants machine au produit Lab Composer'}},
            {'number': 44,
             'title': '6 messages clés à retenir',
             'message': 'Les évolutions visibles peuvent cacher une grande complexité',
             'points': [{'label': '1', 'detail': "Un logiciel est une suite d'instructions"},
                        {'label': '2', 'detail': 'Les données sont centrales'},
                        {'label': '3', 'detail': 'Une application moderne a plusieurs couches'},
                        {'label': '4', 'detail': 'Git permet le travail collaboratif'},
                        {'label': '5', 'detail': 'Une US peut toucher plusieurs couches'},
                        {'label': '6', 'detail': "La complexité n'est pas visible"}],
             'speaker_notes': 'Conclusion :\n'
                              '1. Un logiciel exécute des instructions.\n'
                              '2. Les données sont centrales dans le middleware.\n'
                              '3. Angular, ASP.NET Core et MariaDB ont des rôles distincts.\n'
                              '4. Git organise le travail collaboratif.\n'
                              '5. Une évolution fonctionnelle peut traverser plusieurs couches et '
                              'protocoles.\n'
                              "6. La complexité visible à l'écran est seulement une petite partie "
                              'du système.\n'
                              'Question finale : pour votre prochaine User Story Priorité '
                              'clinique, quelles couches devriez-vous identifier dès le '
                              'raffinement ?',
             'minutes': 4,
             'type': 'content'}]}
