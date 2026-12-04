# Presentation content model. Edit this data to change the deck.

PRESENTATION_MODEL = {'title': 'Comprendre le développement informatique',
 'subtitle': 'Formation Product Owner — 3 heures',
 'date': 'Décembre 2026',
 'cover_lines': ['Product Owners', 'Éditeur de middleware', 'Laboratoires de biologie médicale'],
 'toc_speaker_notes': 'Présenter le parcours : comprendre la machine, les programmes, la '
                      'collaboration, l’architecture et les impacts des évolutions.',
 'diagram_prompt_defaults': {
     'audience': 'Product Owners francophones travaillant avec des logiciels de laboratoires médicaux.',
     'rendering_instructions': """\
Crée un schéma pédagogique vectoriel éditable en français.
Style plat cohérent avec le deck : fond clair, bleu marine et bleu, accents sobres, bon contraste.
Préserve le sens et les libellés fournis sans les traduire ni les reformuler. Choisis librement la composition et le placement; évite les coordonnées fixes.
Retourne un SVG autonome en viewBox 0 0 640 420, avec des éléments enfants directs <rect>, <circle>, <line> et <text> (<title>/<desc> facultatifs).
Pas d’image raster, de groupe, de chemin, de filtre, de dégradé ni de ressource externe.
""",
 },
 'slides': [{'number': 1,
             'title': 'Comprendre le développement informatique',
             'message': 'Formation Product Owner — 3 heures',
             'points': [{'label': '[LAB COMPOSER]', 'detail': "Ordre d'analyse"},
                        {'label': '[Biologiste]', 'detail': '[Équipe Produit]'}],
             'speaker_notes': """\
Fil conducteur : un biologiste crée un ordre d'analyse dans Lab Composer.

Objectif : comprendre ce qui se passe entre un clic utilisateur et l'enregistrement fiable de l'ordre.
Cette formation ne vise pas l'apprentissage du code. Elle vise le vocabulaire, les impacts techniques et le dialogue avec les équipes.
""",
             'minutes': 8,
             'type': 'cover'},
            {'number': 2,
             'title': 'Pourquoi cette formation ?',
             'message': 'Pour mieux décider, estimer et prioriser',
             'points': [{'label': 'VOCABULAIRE', 'detail': 'Identifier les concepts techniques'},
                        {'label': 'CONTRAINTES', 'detail': 'Voir les dépendances cachées'},
                        {'label': 'ESTIMATIONS',
                         'detail': 'Comprendre pourquoi une évolution coûte'}],
             'speaker_notes': """\
L'objectif est de rendre les échanges quotidiens plus précis.
Exemple : 'Ajouter Priorité clinique à l'ordre' peut être décrit comme une demande simple, mais elle peut toucher l'écran, l'API, la base de données, HL7, les tests et les migrations.
À la fin, les Product Owners pourront poser les bonnes questions : quelle couche est concernée ? quelles données sont modifiées ? quelle intégration est impactée ? quelle validation est nécessaire ?
""",
             'minutes': 2,
             'type': 'content'},
            {'number': 3,
             'title': 'Fil conducteur : que se passe-t-il réellement ?',
             'message': "Biologiste → Création d'un ordre → Ordre enregistré",
             'points': [{'label': 'BIOLOGISTE', 'detail': "Crée l'ordre"},
                        {'label': 'LAB COMPOSER', 'detail': 'Interface utilisateur'},
                        {'label': 'ORDRE ENREGISTRÉ', 'detail': 'Donnée durable'}],
             'speaker_notes': """\
Présenter une première vue globale, sans entrer dans les détails.
Le biologiste saisit les examens dans Lab Composer. Entre l'action 'enregistrer' et la confirmation, plusieurs logiciels échangent des informations.
Question à poser : que se passe-t-il entre ces deux moments ?
La réponse sera construite progressivement : ordinateur, programme, langage, Git, architecture web, base de données et intégrations.
""",
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-03-order-flow.svg',
                         'alt': 'Flux du biologiste à la création et à l’enregistrement d’un '
                                'ordre',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Fil conducteur : que se passe-t-il réellement ?'.
Intention : Flux du biologiste à la création et à l’enregistrement d’un ordre.
Contexte : BIOLOGISTE : Crée l'ordre; LAB COMPOSER : Interface utilisateur; ORDRE ENREGISTRÉ : Donnée durable.
Libellés du schéma : 'DU BESOIN À L'ORDRE ENREGISTRÉ' ; '1' ; 'Biologiste' ; 'saisit la demande' ; '2' ; 'Lab Composer' ; 'valide et traite' ; '3' ; 'Ordre' ; 'enregistré' ; 'Un clic déclenche plusieurs traitements invisibles.'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Comment fonctionne un ordinateur ?'},
            {'number': 4,
             'title': "Une histoire simplifiée de l'informatique",
             'message': 'Des machines pour calculer aux applications métier connectées',
             'points': [{'label': '1936', 'detail': 'Machine de Turing'},
                        {'label': '1940-50', 'detail': 'Premiers ordinateurs'},
                        {'label': '1969', 'detail': 'Internet'},
                        {'label': '1990+', 'detail': 'Applications Web'}],
             'speaker_notes': """\
Turing propose un modèle théorique : une machine peut suivre des instructions sur des symboles.
Les premiers ordinateurs rendent possible l'exécution mécanique de ces instructions.
Internet permet aux machines de communiquer.
Les applications web rendent ces capacités utilisables depuis un navigateur ou une interface utilisateur.
Faire le lien avec Lab Composer : l'application ne remplace pas le laboratoire ; elle automatise les calculs, validations, échanges et enregistrements.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-04-history-timeline.svg',
                         'alt': 'Repères chronologiques de la machine théorique aux applications '
                                'web',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Une histoire simplifiée de l'informatique'.
Intention : Repères chronologiques de la machine théorique aux applications web.
Contexte : 1936 : Machine de Turing; 1940-50 : Premiers ordinateurs; 1969 : Internet; 1990+ : Applications Web.
Libellés du schéma : 'QUATRE REPÈRES DE L'HISTOIRE INFORMATIQUE' ; '1936' ; 'Machine' ; 'de Turing' ; '1940–50' ; 'Premiers' ; 'ordinateurs' ; '1969' ; 'Internet' ; '1990+' ; 'Applications' ; 'Web' ; 'Du calcul théorique aux services accessibles par navigateur.'.
""",
                         }},
            {'number': 5,
             'title': 'Le modèle simplifié : une Machine de Turing',
             'message': "Un ordinateur exécute une séquence d'instructions",
             'points': [{'label': 'ENTRÉES', 'detail': 'Ordre + examens'},
                        {'label': 'MACHINE', 'detail': 'Lire • Décider • Calculer • Écrire'},
                        {'label': 'SORTIE', 'detail': 'Ordre confirmé'}],
             'speaker_notes': """\
Le schéma simplifie volontairement. Une machine de Turing sait lire une instruction, agir selon son état, écrire ou modifier une donnée, puis passer à l'instruction suivante.
Dans Lab Composer, les 'instructions' permettent de lire les informations saisies, vérifier le patient, ajouter les examens, enregistrer l'ordre et afficher la confirmation.
Le concept important pour un PO : aucune interface ne produit seule le résultat ; elle déclenche des instructions exécutées par des composants logiciels.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-05-turing-machine.svg',
                         'alt': 'Entrées, machine exécutant le programme et sortie confirmée',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Le modèle simplifié : une Machine de Turing'.
Intention : Entrées, machine exécutant le programme et sortie confirmée.
Contexte : ENTRÉES : Ordre + examens; MACHINE : Lire • Décider • Calculer • Écrire; SORTIE : Ordre confirmé.
Libellés du schéma : 'UNE MACHINE LIT, AGIT ET PRODUIT' ; 'ENTRÉE' ; 'Ordre +' ; 'examens' ; 'PROGRAMME' ; 'Lire' ; 'Décider · Écrire' ; 'instruction suivante' ; 'SORTIE' ; 'Ordre' ; 'confirmé' ; 'Le résultat dépend des instructions exécutées.'.
""",
                         }},
            {'number': 6,
             'title': 'Les quatre composants essentiels',
             'message': 'CPU, RAM, disque et réseau ont des rôles complémentaires',
             'points': [{'label': 'CPU', 'detail': 'Exécute les instructions'},
                        {'label': 'RAM', 'detail': 'Mémoire temporaire rapide'},
                        {'label': 'DISQUE', 'detail': 'Données persistantes'},
                        {'label': 'RÉSEAU', 'detail': 'Échange entre machines'}],
             'speaker_notes': """\
CPU : unité de calcul. RAM : espace de travail rapide mais temporaire. Disque : stockage durable. Réseau : liaison avec les autres machines ou systèmes.
Analogie : une paillasse de laboratoire. Le CPU traite, la RAM contient les éléments immédiatement utiles, le disque est l'archivage, le réseau correspond aux tubes ou systèmes qui transportent les demandes.
Pour Lab Composer installé en interne : l'application peut s'exécuter sur des serveurs de l'établissement, avec accès réseau aux instruments, IFT ou HL7.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-06-computer.svg',
                         'alt': 'Rôles du processeur, de la mémoire, du disque et du réseau',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les quatre composants essentiels'.
Intention : Rôles du processeur, de la mémoire, du disque et du réseau.
Contexte : CPU : Exécute les instructions; RAM : Mémoire temporaire rapide; DISQUE : Données persistantes; RÉSEAU : Échange entre machines.
Libellés du schéma : 'QUATRE RÔLES COMPLÉMENTAIRES' ; 'CPU' ; 'Calcule' ; 'exécute les instructions' ; 'RAM' ; 'Travaille' ; 'mémoire temporaire' ; 'SSD' ; 'Conserve' ; 'données persistantes' ; 'NET' ; 'Échange' ; 'liaison entre machines'.
""",
                         }},
            {'number': 7,
             'title': 'Créer un ordre dans Lab Composer',
             'message': 'Les données passent par plusieurs composants',
             'points': [{'label': 'Utilisateur', 'detail': 'Saisie'},
                        {'label': 'RAM', 'detail': 'Valeurs en mémoire'},
                        {'label': 'CPU', 'detail': 'Vérifications'},
                        {'label': 'DISQUE', 'detail': 'Ordre enregistré'},
                        {'label': 'RÉSEAU', 'detail': "Réponse à l'interface"}],
             'speaker_notes': """\
Dans une architecture locale, l'écran collecte les données. Elles sont envoyées au serveur, chargées en mémoire pour être vérifiées, puis traitées par le programme.
Si toutes les règles sont satisfaites, l'ordre est écrit sur le disque dans MariaDB.
Le résultat revient au navigateur via le réseau pour afficher 'ordre enregistré'.
La création d'ordre peut durer quelques centaines de millisecondes ou plusieurs secondes selon les validations, les intégrations et la charge.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-07-order-processing.svg',
                         'alt': 'Parcours d’une saisie web par le serveur et le stockage',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Créer un ordre dans Lab Composer'.
Intention : Parcours d’une saisie web par le serveur et le stockage.
Contexte : Utilisateur : Saisie; RAM : Valeurs en mémoire; CPU : Vérifications; DISQUE : Ordre enregistré; RÉSEAU : Réponse à l'interface.
Libellés du schéma : 'DE LA SAISIE À LA CONFIRMATION' ; 'Saisie web' ; 'Vérifications' ; 'Réponse UI' ; 'Serveur' ; 'CPU · RAM' ; 'Disque' ; 'MariaDB' ; 'Les composants s'enchaînent avant l'accusé de réception.'.
""",
                         }},
            {'type': 'section_divider', 'title': "Qu'est-ce qu'un programme ?"},
            {'number': 8,
             'title': "Qu'est-ce qu'un programme ?",
             'message': "Une suite d'instructions lisible par une machine",
             'points': [{'label': '1', 'detail': "Lire l'identifiant patient"},
                        {'label': '2', 'detail': "Vérifier l'existence"},
                        {'label': '3', 'detail': 'Ajouter les examens'},
                        {'label': '4', 'detail': "Enregistrer l'ordre"},
                        {'label': '5', 'detail': 'Afficher la confirmation'}],
             'speaker_notes': """\
Un programme est une suite d'instructions ordonnée.
Le langage humain et le code sont différents : le code décrit précisément les actions que l'application doit réaliser.
Exemple métier : pour l'ordre, l'application lit l'identifiant patient, vérifie son existence, ajoute les examens demandés, enregistre l'ordre puis confirme au biologiste.
Chaque étape peut échouer : patient inconnu, examen incompatible, base indisponible. Ces cas sont donc eux-mêmes prévus par les instructions.
""",
             'minutes': 4,
             'type': 'content'},
            {'number': 9,
             'title': 'Les variables : des données nommées',
             'message': "Une variable conserve une valeur pendant l'exécution",
             'points': [{'label': 'PatientId', 'detail': 'P-10452'},
                        {'label': 'Nom', 'detail': 'Dupont'},
                        {'label': 'Priorité', 'detail': 'Urgente'}],
             'speaker_notes': """\
Une variable est une zone où le programme conserve une donnée. Elle possède un nom lisible et une valeur.
PatientId contient l'identifiant du patient. Nom contient le nom. Priorité contient 'urgente' ou une autre valeur métier.
Les règles peuvent utiliser ces variables : si la priorité est urgente, appliquer la validation appropriée.
Dans le modèle de données, ces valeurs peuvent ensuite être enregistrées dans MariaDB.
""",
             'minutes': 4,
             'type': 'content'},
            {'number': 10,
             'title': 'Les conditions : suivre une règle',
             'message': 'Le programme choisit une voie selon le contexte',
             'points': [{'label': 'SI', 'detail': 'patient existe'},
                        {'label': 'ALORS', 'detail': "Créer l'ordre"},
                        {'label': 'SINON', 'detail': "Afficher l'erreur"}],
             'speaker_notes': """\
Une condition permet d'appliquer une règle.
Si le patient existe, l'application peut poursuivre ; sinon elle affiche une erreur et ne crée pas d'ordre.
Autres exemples : laboratoire absent, examen interdit pour le patient, priorité obligatoire. Les conditions sont des règles explicites.
Une User Story peut donc cacher plusieurs variantes : scénario nominal, erreur métier, données manquantes, timeout ou doublon.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-10-condition.svg',
                         'alt': 'Branche SI, ALORS et SINON selon la présence du patient',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les conditions : suivre une règle'.
Intention : Branche SI, ALORS et SINON selon la présence du patient.
Contexte : SI : patient existe; ALORS : Créer l'ordre; SINON : Afficher l'erreur.
Libellés du schéma : 'UNE CONDITION CHOISIT UNE VOIE' ; 'SI' ; 'patient existe ?' ; 'ALORS' ; 'Créer l'ordre' ; 'SINON' ; 'Afficher l'erreur' ; 'Chaque branche est un scénario à estimer et tester.'.
""",
                         }},
            {'number': 11,
             'title': 'Les boucles : répéter pour plusieurs examens',
             'message': 'Une boucle traite chaque élément de la liste',
             'points': [{'label': 'Pour chaque examen', 'detail': 'Exam. 1'},
                        {'label': 'Exam. 2', 'detail': 'Exam. 3'},
                        {'label': 'résultat', 'detail': 'Résultats validés'}],
             'speaker_notes': """\
Une boucle répète une action pour chaque élément d'une liste.
Dans Lab Composer, pour chaque examen demandé, l'application peut vérifier le code, vérifier la compatibilité, ajouter l'examen à l'ordre et déclencher les règles associées.
Plus la liste contient d'éléments, plus le traitement demande du temps. Le coût peut aussi augmenter si chaque examen déclenche une validation externe ou un appel réseau.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-11-loop.svg',
                         'alt': 'Traitement répété de chaque examen avant de compléter l’ordre',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les boucles : répéter pour plusieurs examens'.
Intention : Traitement répété de chaque examen avant de compléter l’ordre.
Contexte : Pour chaque examen : Exam. 1; Exam. 2 : Exam. 3; résultat : Résultats validés.
Libellés du schéma : 'RÉPÉTER LE TRAITEMENT POUR CHAQUE EXAMEN' ; 'Liste' ; 'd'examens' ; 'POUR CHAQUE' ; 'Examiner' ; 'valider · ajouter' ; 'Ordre' ; 'complet' ; 'Répéter jusqu'au dernier examen'.
""",
                         }},
            {'number': 12,
             'title': 'Les fonctions : donner un nom à une action',
             'message': 'Une fonction rassemble des instructions réutilisables',
             'points': [{'label': 'VerifierPatient()', 'detail': 'Identité + dossier'},
                        {'label': 'CalculerAge()', 'detail': 'Date de naissance'},
                        {'label': 'CreerOrdre()', 'detail': 'Patient + examens'}],
             'speaker_notes': """\
Une fonction est un bloc d'instructions nommé.
Elle rend le code plus lisible et évite de répéter les mêmes actions.
VerifierPatient() peut vérifier plusieurs informations ; CalculerAge() peut prendre une date de naissance et produire un âge ; CreerOrdre() peut centraliser les validations.
Pour un PO, une fonction correspond à une compétence métier identifiée. Elle peut toutefois cacher plusieurs systèmes ou beaucoup de règles.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-12-functions.svg',
                         'alt': 'Entrées transmises à une fonction et résultat produit',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les fonctions : donner un nom à une action'.
Intention : Entrées transmises à une fonction et résultat produit.
Contexte : VerifierPatient() : Identité + dossier; CalculerAge() : Date de naissance; CreerOrdre() : Patient + examens.
Libellés du schéma : 'UNE FONCTION NOMMÉE RÉUTILISE UNE ACTION' ; 'Entrées' ; 'patient + examens' ; 'FONCTION' ; 'CreerOrdre()' ; 'vérifier · enregistrer' ; 'Résultat' ; 'ordre confirmé' ; 'Un nom masque les étapes et facilite leur réutilisation.'.
""",
                         }},
            {'number': 13,
             'title': "L'abstraction : utiliser sans connaître l'intérieur",
             'message': 'Comme un analyseur : interface simple, mécanisme complexe',
             'points': [{'label': 'Appel simple', 'detail': 'VerifierPatient()'},
                        {'label': 'Boîte noire', 'detail': 'Règles internes'},
                        {'label': 'Résultat', 'detail': 'Patient valide'}],
             'speaker_notes': """\
L'abstraction cache les détails complexes derrière une interface simple.
L'utilisateur utilise Lab Composer sans connaître les requêtes SQL, les appels API ou les validations.
Une équipe peut aussi utiliser une fonction sans connaître toutes ses instructions.
Cependant, l'abstraction ne supprime pas les contraintes : disponibilité, performance, erreurs et données restent nécessaires.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-13-abstraction.svg',
                         'alt': 'Interface simple autour d’un mécanisme logiciel complexe',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'L'abstraction : utiliser sans connaître l'intérieur'.
Intention : Interface simple autour d’un mécanisme logiciel complexe.
Contexte : Appel simple : VerifierPatient(); Boîte noire : Règles internes; Résultat : Patient valide.
Libellés du schéma : 'INTERFACE SIMPLE, MÉCANISME COMPLEXE' ; 'Appel simple' ; 'VerifierPatient()' ; 'BOÎTE NOIRE' ; 'règles · API' ; 'données · erreurs' ; 'Résultat' ; 'patient valide' ; 'L'abstraction cache les détails, pas les contraintes.'.
""",
                         }},
            {'number': 14,
             'title': 'Synthèse : quatre briques du programme',
             'message': 'Variables, conditions, boucles et fonctions',
             'points': [{'label': 'VARIABLE', 'detail': 'Conserve les données'},
                        {'label': 'CONDITION', 'detail': 'Décide'},
                        {'label': 'BOUCLE', 'detail': 'Répète'},
                        {'label': 'FONCTION', 'detail': 'Organise'}],
             'speaker_notes': """\
Reprendre les quatre concepts avec un exemple d'ordre.
Variables : PatientId, Nom, Priorité.
Conditions : le patient existe-t-il ?
Boucles : traiter chaque examen.
Fonctions : VérifierPatient(), CalculerAge(), CréerOrdre().
Ce vocabulaire permet déjà de comprendre une User Story comme une description des données, décisions, répétitions et actions attendues.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-14-concepts.svg',
                         'alt': 'Variables, conditions, boucles et fonctions',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Synthèse : quatre briques du programme'.
Intention : Variables, conditions, boucles et fonctions.
Contexte : VARIABLE : Conserve les données; CONDITION : Décide; BOUCLE : Répète; FONCTION : Organise.
Libellés du schéma : 'QUATRE BRIQUES POUR DÉCRIRE UN PROGRAMME' ; 'VARIABLE' ; 'conserve une donnée' ; 'CONDITION' ; 'décide selon la règle' ; 'BOUCLE' ; 'répète pour une liste' ; 'FONCTION' ; 'organise les actions'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Les langages de programmation'},
            {'number': 15,
             'title': 'Pourquoi existe-t-il plusieurs langages ?',
             'message': 'Chaque langage est adapté à une technologie ou un usage',
             'points': [{'label': 'C#', 'detail': 'Logique serveur'},
                        {'label': 'TypeScript', 'detail': 'Interface Angular'},
                        {'label': 'SQL', 'detail': 'Données'},
                        {'label': 'PowerShell', 'detail': 'Automatisation'}],
             'speaker_notes': """\
Les langages ne sont pas concurrents sur un même écran : ils interviennent à des endroits différents.
C# sert principalement au back-end ASP.NET Core.
TypeScript développe l'interface Angular.
SQL interroge ou modifie MariaDB.
PowerShell automatise des tâches d'exploitation.
Un langage est donc un outil, choisi selon les contraintes du composant.
""",
             'minutes': 3,
             'type': 'content'},
            {'number': 16,
             'title': "Les langages utilisés dans l'entreprise",
             'message': 'Du navigateur au serveur, puis au système sur place',
             'points': [{'label': 'Navigateur', 'detail': 'TypeScript + Angular'},
                        {'label': 'Serveur', 'detail': 'C# + ASP.NET Core'},
                        {'label': 'BDD', 'detail': 'SQL + MariaDB'},
                        {'label': 'Installation', 'detail': 'PowerShell'}],
             'speaker_notes': """\
Présenter le trajet d'une donnée pour introduire les technologies.
Angular affiche les écrans. C# implémente les règles serveur. SQL échange avec MariaDB. PowerShell facilite l'installation, les sauvegardes ou les opérations.
Pour le PO, l'enjeu n'est pas d'écrire ces langages, mais de comprendre qu'une évolution peut traverser plusieurs langages.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-16-language-stack.svg',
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
            {'number': 17,
             'title': 'Code → compilation → application',
             'message': 'Le code est transformé avant exécution',
             'points': [{'label': 'CODE C#', 'detail': 'Instructions source'},
                        {'label': 'COMPILATION', 'detail': 'Vérifie et produit'},
                        {'label': 'APPLICATION', 'detail': 'Exécutable déployé'}],
             'speaker_notes': """\
La compilation transforme le code source en une forme compréhensible par l'exécution.
Elle peut détecter certaines erreurs avant la mise en production.
L'application compilée est ensuite déployée sur le serveur du laboratoire.
Dans un environnement on premise, une nouvelle compilation correspond généralement à une nouvelle version installée sur le réseau interne.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-17-compilation.svg',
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
            {'number': 18,
             'title': 'Pourquoi Git existe ?',
             'message': "Garder l'historique et travailler à plusieurs",
             'points': [{'label': 'AVANT', 'detail': 'Fichiers écrasés'},
                        {'label': 'MAINTENANT', 'detail': 'Historique partagé'},
                        {'label': 'RÉSOLUTION', 'detail': 'Convergence contrôlée'}],
             'speaker_notes': """\
Avant Git, partager un fichier pouvait écraser le travail d'un autre développeur.
Git conserve les modifications sous forme d'historique. Il permet de savoir qui a changé quoi, de revenir à une version et de fusionner les contributions.
Pour Lab Composer, plusieurs équipes peuvent travailler sur l'écran, l'API, les protocoles ou l'installation sans perdre les changements validés.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-18-git-history.svg',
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
            {'number': 19,
             'title': 'Repository et commits',
             'message': 'Le repository contient le projet ; le commit garde une modification',
             'points': [{'label': 'Repository', 'detail': 'Projet complet'},
                        {'label': 'Commit 1', 'detail': "Ajouter l'écran"},
                        {'label': 'Commit 2', 'detail': "Ajouter l'API"},
                        {'label': 'Commit 3', 'detail': 'Enregistrer priorité'}],
             'speaker_notes': """\
Un repository est un espace de stockage du code.
Un commit est une photographie validée d'un ensemble de modifications, accompagnée d'un message.
Exemple : commit sur l'écran pour Priorité clinique, puis commit sur l'API, puis commit sur MariaDB.
L'historique permet aux développeurs de comprendre la progression et aux équipes de revenir à une version connue.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-19-commits.svg',
                         'alt': 'Repository et progression du changement à travers trois commits',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Repository et commits'.
Intention : Repository et progression du changement à travers trois commits.
Contexte : Repository : Projet complet; Commit 1 : Ajouter l'écran; Commit 2 : Ajouter l'API; Commit 3 : Enregistrer priorité.
Libellés du schéma : 'UN REPOSITORY CONTIENT UN HISTORIQUE DE COMMITS' ; 'REPOSITORY' ; 'projet complet' ; 'COMMIT 1' ; 'écran' ; 'd'ordre' ; 'COMMIT 2' ; 'API' ; 'métier' ; '3' ; 'BDD' ; 'Chaque commit décrit une étape vérifiable du changement.'.
""",
                         }},
            {'number': 20,
             'title': 'Les branches : isoler une évolution',
             'message': 'main reste stable pendant la création de la fonctionnalité',
             'points': [{'label': 'main', 'detail': 'Produit stable'},
                        {'label': 'feature/order', 'detail': 'Priorité clinique'},
                        {'label': 'merge', 'detail': 'Après revue'}],
             'speaker_notes': """\
Une branche crée une ligne de travail indépendante.
La branche main représente généralement le produit stable.
La branche feature/order contient les changements pour une évolution sans perturber directement la version principale.
Après revue et tests, les modifications peuvent être fusionnées.
Pour un PO : une branche n'est pas une livraison et une fonctionnalité peut être développée sans être encore mise en production.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-20-branches.svg',
                         'alt': 'Branche de fonctionnalité fusionnée dans main après revue',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les branches : isoler une évolution'.
Intention : Branche de fonctionnalité fusionnée dans main après revue.
Contexte : main : Produit stable; feature/order : Priorité clinique; merge : Après revue.
Libellés du schéma : 'UNE BRANCHE ISOLE LE TRAVAIL AVANT FUSION' ; 'main' ; 'feature/order · priorité clinique' ; 'merge après revue' ; 'La branche principale reste stable pendant le développement.'.
""",
                         }},
            {'number': 21,
             'title': 'Pull Request et revue',
             'message': 'Une Pull Request demande une validation avant fusion',
             'points': [{'label': 'MODIFICATIONS', 'detail': 'Code proposé'},
                        {'label': 'REVUE', 'detail': 'Design + règles'},
                        {'label': 'TESTS', 'detail': 'Qualité'},
                        {'label': 'FUSION', 'detail': 'Code intégré'}],
             'speaker_notes': """\
Une Pull Request propose les changements et déclenche une revue.
Les développeurs vérifient la lisibilité, les effets secondaires, les erreurs et les tests.
D'autres rôles peuvent être associés : architecte, expert HL7, responsable qualité ou testeur.
Une revue n'augmente pas seulement la qualité ; elle peut révéler une complexité non prévue dans l'estimation.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-21-pull-request.svg',
                         'alt': 'Étapes de revue, tests et fusion d’une Pull Request',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Pull Request et revue'.
Intention : Étapes de revue, tests et fusion d’une Pull Request.
Contexte : MODIFICATIONS : Code proposé; REVUE : Design + règles; TESTS : Qualité; FUSION : Code intégré.
Libellés du schéma : 'PROPOSER · RELIRE · TESTER · FUSIONNER' ; 'CHANGEMENTS' ; 'code proposé' ; 'REVUE' ; 'règles · design' ; 'TESTS' ; 'qualité' ; 'FUSION' ; 'les retours entraînent des corrections'.
""",
                         }},
            {'number': 22,
             'title': 'Release et versioning',
             'message': 'Une version produit assemble plusieurs évolutions',
             'points': [{'label': '25.04', 'detail': 'Release avril'},
                        {'label': '25.06', 'detail': 'Release juin'},
                        {'label': '26.02', 'detail': 'Release février'}],
             'speaker_notes': """\
Une release regroupe plusieurs changements dans une version livrable.
Chez un éditeur, les numéros peuvent représenter une année et un mois.
Exemples : 25.04, 25.06, 26.02.
Une US peut être développée sur une branche puis intégrée à une release selon les tests, validations, migrations et fenêtres de déploiement.
Le PO doit distinguer 'développé' de 'livré'.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-22-releases.svg',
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
            {'number': 23,
             'title': "Vue globale : trois types d'applications",
             'message': 'Scripts, services et applications web répondent à des besoins différents',
             'points': [{'label': 'SCRIPT', 'detail': 'Automatiser une tâche'},
                        {'label': 'SERVICE', 'detail': 'Fonctionner en continu'},
                        {'label': 'WEB', 'detail': 'Interface utilisateur'}],
             'speaker_notes': """\
Les logiciels ne se présentent pas tous sous la forme d'une application visible.
Un script exécute une séquence limitée.
Un service tourne en permanence et écoute ou traite.
Une application web présente une interface et dialogue avec des services.
Dans Lab Composer : un script peut installer, un service peut recevoir HL7, une application web permet au biologiste de créer l'ordre.
""",
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-23-app-types.svg',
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
            {'number': 24,
             'title': 'Les scripts : automatiser une tâche précise',
             'message': 'PowerShell peut préparer une installation ou un diagnostic',
             'points': [{'label': 'ÉTAPE 1', 'detail': 'Sauvegarde'},
                        {'label': 'ÉTAPE 2', 'detail': 'Configuration'},
                        {'label': 'ÉTAPE 3', 'detail': 'Contrôle'},
                        {'label': 'RÉSULTAT', 'detail': 'Tâche répétable'}],
             'speaker_notes': """\
Un script est utile pour une tâche automatique et limitée.
PowerShell peut vérifier une installation, sauvegarder une configuration ou préparer un déploiement on premise.
L'avantage est la répétition fiable.
La limite est qu'un script ne constitue pas toujours une interface métier continue et peut nécessiter une maintenance.
""",
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-24-script-steps.svg',
                         'alt': 'Étapes de sauvegarde, configuration et contrôle d’un script',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les scripts : automatiser une tâche précise'.
Intention : Étapes de sauvegarde, configuration et contrôle d’un script.
Contexte : ÉTAPE 1 : Sauvegarde; ÉTAPE 2 : Configuration; ÉTAPE 3 : Contrôle; RÉSULTAT : Tâche répétable.
Libellés du schéma : 'UN SCRIPT REND UNE TÂCHE RÉPÉTABLE' ; '1 · SAUVEGARDE' ; 'copie des fichiers' ; '2 · CONFIGURATION' ; 'paramètres système' ; '3 · CONTRÔLE' ; 'résultat vérifié' ; 'DÉPLOIEMENT RÉPÉTABLE'.
""",
                         }},
            {'number': 25,
             'title': 'Les services : travailler en arrière-plan',
             'message': 'Les connexions et protocoles tournent sans écran',
             'points': [{'label': 'INSTRUMENT', 'detail': 'ASTM'},
                        {'label': 'CONNECTEUR', 'detail': 'Service middleware'},
                        {'label': 'LAB COMPOSER', 'detail': 'Réception / commandes'}],
             'speaker_notes': """\
Un service fonctionne en continu.
Un driver HL7 ou un connecteur ASTM peut recevoir des messages, valider leur structure, traduire les données et les transmettre.
Ces composants peuvent fonctionner même si aucun utilisateur n'a ouvert Lab Composer.
Une évolution peut donc concerner un producteur, un service intermédiaire et plusieurs destinataires.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-25-middleware.svg',
                         'alt': 'Service middleware reliant un instrument ASTM à Lab Composer',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les services : travailler en arrière-plan'.
Intention : Service middleware reliant un instrument ASTM à Lab Composer.
Contexte : INSTRUMENT : ASTM; CONNECTEUR : Service middleware; LAB COMPOSER : Réception / commandes.
Libellés du schéma : 'UN SERVICE RELIE DES SYSTÈMES EN CONTINU' ; 'INSTRUMENT' ; 'ASTM' ; 'SERVICE' ; 'reçoit' ; 'valide · traduit' ; 'transmet' ; 'DESTINATION' ; 'Lab Composer' ; 'Le flux continue même sans utilisateur connecté.'.
""",
                         }},
            {'number': 26,
             'title': "Les applications Web : l'expérience utilisateur",
             'message': "Lab Composer et l'IFT ont des rôles complémentaires",
             'points': [{'label': 'LAB COMPOSER', 'detail': "Saisie de l'ordre"},
                        {'label': 'IFT', 'detail': 'Consultation / suivi'},
                        {'label': 'ANGULAR', 'detail': 'Interface web'},
                        {'label': 'API', 'detail': 'Échanges métier'}],
             'speaker_notes': """\
Lab Composer permet au biologiste de créer l'ordre.
L'IFT peut en afficher les données ou suivre le flux.
Dans une architecture web moderne, Angular affiche l'écran et appelle des API.
Les interfaces peuvent être différentes tout en partageant la même logique serveur et les mêmes données.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-26-web-roles.svg',
                         'alt': 'Lab Composer et IFT utilisent des services métier partagés',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Les applications Web : l'expérience utilisateur'.
Intention : Lab Composer et IFT utilisent des services métier partagés.
Contexte : LAB COMPOSER : Saisie de l'ordre; IFT : Consultation / suivi; ANGULAR : Interface web; API : Échanges métier.
Libellés du schéma : 'PLUSIEURS INTERFACES, DES SERVICES PARTAGÉS' ; 'LAB COMPOSER' ; 'créer un ordre' ; 'IFT' ; 'suivre le flux' ; 'API MÉTIER' ; 'échanges partagés' ; 'DONNÉES + RÈGLES'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Architecture Web moderne'},
            {'number': 27,
             'title': 'Principe client / serveur',
             'message': 'Le client demande ; le serveur prépare et sécurise',
             'points': [{'label': 'CLIENT', 'detail': 'Navigateur Angular'},
                        {'label': 'REQUÊTE', 'detail': "Créer l'ordre"},
                        {'label': 'SERVEUR', 'detail': 'API ASP.NET Core'},
                        {'label': 'RÉPONSE', 'detail': 'Résultat'}],
             'speaker_notes': """\
Le client est l'application utilisée par l'utilisateur. Le serveur reçoit une demande, applique les règles, accède aux données et renvoie une réponse.
Le navigateur ne doit pas être considéré comme la seule source de vérité : une règle sensible doit être vérifiée côté serveur.
Exemple : empêcher la création d'un ordre incomplet ou non autorisé.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-27-client-server.svg',
                         'alt': 'Requête du client et réponse du serveur applicatif',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Principe client / serveur'.
Intention : Requête du client et réponse du serveur applicatif.
Contexte : CLIENT : Navigateur Angular; REQUÊTE : Créer l'ordre; SERVEUR : API ASP.NET Core; RÉPONSE : Résultat.
Libellés du schéma : 'LE CLIENT DEMANDE, LE SERVEUR DÉCIDE' ; 'CLIENT' ; 'Navigateur' ; 'saisie + affichage' ; 'SERVEUR' ; 'API métier' ; 'règles + données' ; 'REQUÊTE' ; 'RÉPONSE' ; 'Les règles sensibles sont vérifiées côté serveur.'.
""",
                         }},
            {'number': 28,
             'title': 'Architecture globale cible',
             'message': 'Trois couches principales et des intégrations métier',
             'points': [{'label': 'ANGULAR', 'detail': 'Front-End'},
                        {'label': 'ASP.NET CORE', 'detail': 'Back-End / API'},
                        {'label': 'MARIADB', 'detail': 'Base de données'},
                        {'label': 'HL7 / ASTM / REST', 'detail': 'Protocoles'}],
             'speaker_notes': """\
Architecture cible : Angular pour l'interface, ASP.NET Core pour les API et les règles, MariaDB pour les données.
HL7 et ASTM permettent les échanges avec les systèmes et équipements. REST permet des intégrations API.
Le produit est généralement déployé on premise : les composants sont installés dans l'environnement du laboratoire.
Cette vue doit devenir un réflexe lors de l'analyse d'une User Story.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-28-architecture.svg',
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
            {'number': 29,
             'title': 'Responsabilités du Front-End',
             'message': "Angular rend l'action compréhensible et guide l'utilisateur",
             'points': [{'label': 'AFFICHER', 'detail': 'Écrans et données'},
                        {'label': 'SAISIR', 'detail': 'Patient + examens'},
                        {'label': 'VALIDER', 'detail': 'Champs obligatoires'},
                        {'label': 'APPELER', 'detail': 'API REST'}],
             'speaker_notes': """\
Le Front-End Angular affiche les écrans, organise la saisie et fournit les retours immédiats.
Il vérifie par exemple qu'un champ est rempli avant l'envoi.
Il traduit les réponses de l'API en messages compréhensibles.
Certaines validations sont répétées côté serveur pour éviter qu'une demande directe ne contourne l'interface.
""",
             'minutes': 4,
             'type': 'content'},
            {'number': 30,
             'title': 'Responsabilités du Back-End',
             'message': 'ASP.NET Core applique les règles et protège les données',
             'points': [{'label': 'RECEVOIR', 'detail': 'Requête HTTP'},
                        {'label': 'VALIDER', 'detail': 'Règles métier'},
                        {'label': 'ORCHESTRER', 'detail': 'Services'},
                        {'label': 'PERSISTER', 'detail': 'Base de données'}],
             'speaker_notes': """\
Le Back-End reçoit les demandes via des API.
Il vérifie les règles métier : patient valide, examens compatibles, priorité autorisée.
Il appelle les composants nécessaires puis accède à MariaDB.
Il renvoie une réponse structurée : succès ou erreur, avec les informations utiles à l'interface.
""",
             'minutes': 5,
             'type': 'content'},
            {'number': 31,
             'title': 'Responsabilités de la base de données',
             'message': 'MariaDB conserve les données de façon organisée et durable',
             'points': [{'label': 'TABLES', 'detail': 'Patient • Ordre • Examen'},
                        {'label': 'LIENS', 'detail': 'Relations'},
                        {'label': 'CONTRAINTES', 'detail': 'Doublons • intégrité'},
                        {'label': 'TRANSACTIONS', 'detail': 'Tout ou rien'}],
             'speaker_notes': """\
MariaDB stocke les données structurées et garantit des relations cohérentes.
Une Patient peut être liée à plusieurs Ordres ; un Ordre peut contenir plusieurs Examens.
Les contraintes empêchent certaines erreurs : identifiant absent, relation invalide, doublon.
Les transactions permettent de valider ensemble plusieurs écritures liées.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-31-relational-db.svg',
                         'alt': 'Tables reliées et transactions garantissant les données',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Responsabilités de la base de données'.
Intention : Tables reliées et transactions garantissant les données.
Contexte : TABLES : Patient • Ordre • Examen; LIENS : Relations; CONTRAINTES : Doublons • intégrité; TRANSACTIONS : Tout ou rien.
Libellés du schéma : 'UNE BASE STRUCTURE, RELIE ET PROTÈGE' ; 'TABLES' ; 'Patient · Ordre · Examen' ; 'relations entre données' ; 'contraintes d'intégrité' ; 'TRANSACTIONS' ; 'modifications cohérentes' ; 'plusieurs utilisateurs' ; 'stockage durable' ; 'Les règles empêchent une donnée invalide ou incomplète.'.
""",
                         }},
            {'number': 32,
             'title': "Cycle complet d'une requête",
             'message': "Chaque couche transforme ou sécurise l'information",
             'points': [{'label': 'Utilisateur', 'detail': 'Clique'},
                        {'label': 'Angular', 'detail': 'Prépare'},
                        {'label': 'API', 'detail': 'Valide'},
                        {'label': 'BDD', 'detail': 'Enregistre'},
                        {'label': 'API', 'detail': 'Répond'},
                        {'label': 'Angular', 'detail': 'Confirme'}],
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
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-32-request-cycle.svg',
                         'alt': 'Cycle entre utilisateur, Angular, API et base de données',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Cycle complet d'une requête'.
Intention : Cycle entre utilisateur, Angular, API et base de données.
Contexte : Utilisateur : Clique; Angular : Prépare; API : Valide; BDD : Enregistre; API : Répond; Angular : Confirme.
Libellés du schéma : 'CYCLE D'UNE REQUÊTE WEB' ; 'ANGULAR' ; 'prépare / confirme' ; 'API' ; 'valide / répond' ; 'BASE' ; 'enregistre' ; 'UTILISATEUR' ; 'clique / voit' ; 'REQUÊTE' ; 'RÉPONSE'.
""",
                         }},
            {'number': 33,
             'title': "Exemple réel : création d'un ordre",
             'message': "Du clic utilisateur jusqu'à l'enregistrement durable",
             'points': [{'label': '1', 'detail': 'Saisie'},
                        {'label': '2', 'detail': 'POST /orders'},
                        {'label': '3', 'detail': 'Vérification'},
                        {'label': '4', 'detail': 'INSERT'},
                        {'label': '5', 'detail': '202 + ID'},
                        {'label': '6', 'detail': 'Confirmation'}],
             'speaker_notes': """\
Le biologiste saisit un patient et les examens.
Angular envoie une requête API pour créer l'ordre.
ASP.NET Core vérifie les données et les règles métier.
MariaDB enregistre l'ordre et ses examens.
La réponse contient l'identifiant ou les informations nécessaires.
Angular affiche enfin que l'ordre est enregistré.
Si une étape échoue, l'utilisateur doit recevoir un message utile sans ordre partiellement créé.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-33-order-creation.svg',
                         'alt': 'Étapes de création d’un ordre entre saisie et confirmation',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Exemple réel : création d'un ordre'.
Intention : Étapes de création d’un ordre entre saisie et confirmation.
Contexte : 1 : Saisie; 2 : POST /orders; 3 : Vérification; 4 : INSERT; 5 : 202 + ID; 6 : Confirmation.
Libellés du schéma : 'CRÉER UN ORDRE : DU CLIC À LA CONFIRMATION' ; '1 · SAISIE' ; 'examens' ; '2 · POST /orders' ; 'requête API' ; '3–4 · VALIDER' ; 'puis INSERT' ; '5–6 · RÉPONSE' ; '202 + ID · écran' ; 'Chaque étape peut échouer et doit être testée.'.
""",
                         }},
            {'type': 'section_divider', 'title': 'Les bases de données'},
            {'number': 34,
             'title': 'Pourquoi une base de données ?',
             'message': 'Une donnée durable doit survivre aux usages et aux redémarrages',
             'points': [{'label': 'Mémoire', 'detail': 'Temporaire'},
                        {'label': 'Disque', 'detail': 'Persistant'},
                        {'label': 'Base', 'detail': 'Structuré + consultable'},
                        {'label': 'Sauvegarde', 'detail': 'Récupération'}],
             'speaker_notes': """\
Une variable disparaît quand le programme s'arrête. MariaDB conserve les ordres, patients et examens sur disque.
La base permet aussi de rechercher, relier et contrôler les données.
Une sauvegarde ajoute une stratégie de récupération.
Pour un laboratoire, cela permet de retrouver les ordres après redémarrage du serveur ou incident.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-34-storage.svg',
                         'alt': 'Mémoire temporaire, disque, base structurée et sauvegarde',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Pourquoi une base de données ?'.
Intention : Mémoire temporaire, disque, base structurée et sauvegarde.
Contexte : Mémoire : Temporaire; Disque : Persistant; Base : Structuré + consultable; Sauvegarde : Récupération.
Libellés du schéma : 'DE LA MÉMOIRE VOLATILE AUX DONNÉES RESTAURABLES' ; 'RAM' ; 'temporaire' ; 'arrêt = perte' ; 'DISQUE' ; 'persistant' ; 'stockage durable' ; 'BASE' ; 'structurée' ; 'requêtable' ; 'COPIE' ; 'restauration' ; 'La sauvegarde protège contre la perte du support.'.
""",
                         }},
            {'number': 35,
             'title': 'Modèle relationnel : Patient → Ordre → Examen',
             'message': 'Les données sont reliées par des identifiants',
             'points': [{'label': 'PATIENT', 'detail': 'PatientId'},
                        {'label': 'ORDRE', 'detail': 'PatientId + OrderId'},
                        {'label': 'EXAMEN', 'detail': 'OrderId + ExamCode'}],
             'speaker_notes': """\
Le modèle relationnel organise les données en tables reliées.
Un patient possède plusieurs ordres.
Un ordre contient plusieurs examens.
Des identifiants permettent de retrouver les relations sans dupliquer toutes les informations.
Cette structure facilite les recherches : tous les examens d'un ordre ou tous les ordres d'un patient.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-35-data-model.svg',
                         'alt': 'Relations Patient, Ordre et Examen par leurs identifiants',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Modèle relationnel : Patient → Ordre → Examen'.
Intention : Relations Patient, Ordre et Examen par leurs identifiants.
Contexte : PATIENT : PatientId; ORDRE : PatientId + OrderId; EXAMEN : OrderId + ExamCode.
Libellés du schéma : 'LES IDENTIFIANTS RELIENT LES TABLES' ; 'PATIENT' ; 'PatientId · Nom' ; 'clé primaire' ; 'ORDRE' ; 'PatientId' ; 'OrderId' ; 'EXAMEN' ; 'OrderId · Code' ; 'clé étrangère' ; 'Patient 1 → plusieurs ordres → plusieurs examens.'.
""",
                         }},
            {'number': 36,
             'title': 'CRUD : les quatre opérations sur les données',
             'message': 'Toute fonctionnalité manipule des données',
             'points': [{'label': 'CREATE', 'detail': 'Créer'},
                        {'label': 'READ', 'detail': 'Lire'},
                        {'label': 'UPDATE', 'detail': 'Modifier'},
                        {'label': 'DELETE', 'detail': 'Supprimer'}],
             'speaker_notes': """\
CRUD décrit les quatre opérations principales.
Créer un ordre, lire un ordre, modifier sa priorité, supprimer ou annuler selon les règles.
Dans un produit middleware, 'supprimer' est souvent remplacé par une annulation ou un état, pour conserver la traçabilité.
Une User Story peut être simple à l'écran mais modifier plusieurs opérations CRUD.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-36-crud.svg',
                         'alt': 'Opérations Create, Read, Update et Delete sur une donnée',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'CRUD : les quatre opérations sur les données'.
Intention : Opérations Create, Read, Update et Delete sur une donnée.
Contexte : CREATE : Créer; READ : Lire; UPDATE : Modifier; DELETE : Supprimer.
Libellés du schéma : 'QUATRE OPÉRATIONS SUR UNE DONNÉE' ; 'DONNÉE' ; 'Patient · Ordre' ; 'CREATE · Créer' ; 'READ · Lire' ; 'UPDATE · Modifier' ; 'DELETE · Supprimer'.
""",
                         }},
            {'number': 37,
             'title': "ACID : fiabilité d'une transaction",
             'message': 'Atomicité, cohérence, isolation et durabilité',
             'points': [{'label': 'ATOMICITÉ', 'detail': 'Tout ou rien'},
                        {'label': 'COHÉRENCE', 'detail': 'Règles respectées'},
                        {'label': 'ISOLATION', 'detail': 'Usages séparés'},
                        {'label': 'DURABILITÉ', 'detail': 'Donnée conservée'}],
             'speaker_notes': """\
Version vulgarisée :
Atomicité : l'opération complète réussit ou rien n'est enregistré.
Cohérence : les règles sont respectées.
Isolation : deux utilisateurs ne perturbent pas mutuellement la même donnée.
Durabilité : une donnée validée reste conservée.
Exemple : un ordre et ses examens sont enregistrés ensemble.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-37-acid.svg',
                         'alt': 'Quatre propriétés ACID d’une transaction fiable',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'ACID : fiabilité d'une transaction'.
Intention : Quatre propriétés ACID d’une transaction fiable.
Contexte : ATOMICITÉ : Tout ou rien; COHÉRENCE : Règles respectées; ISOLATION : Usages séparés; DURABILITÉ : Donnée conservée.
Libellés du schéma : 'UNE TRANSACTION FIABLE : ACID' ; 'ATOMICITÉ' ; 'tout ou rien' ; 'COHÉRENCE' ; 'règles respectées' ; 'ISOLATION' ; 'usages séparés' ; 'DURABILITÉ' ; 'donnée conservée'.
""",
                         }},
            {'number': 38,
             'title': 'SQL simple : lire les données utiles',
             'message': 'SELECT, WHERE et une jointure maximum',
             'points': [{'label': 'SELECT', 'detail': 'Champs affichés'},
                        {'label': 'FROM', 'detail': 'Tables'},
                        {'label': 'WHERE', 'detail': 'Filtre'},
                        {'label': 'JOIN', 'detail': 'Relier deux tables'}],
             'speaker_notes': """\
Une requête SQL recherche des données.
SELECT indique les colonnes. FROM indique la table principale. WHERE filtre les lignes. JOIN relie une autre table.
Exemple métier : afficher les examens d'un ordre. Une jointure entre l'ordre et ses examens suffit.
Pour un PO, il n'est pas nécessaire d'écrire SQL. Il faut comprendre qu'une recherche peut être rapide ou coûteuse selon les données et les filtres.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-38-sql-query.svg',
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
            {'number': 39,
             'title': 'Changement simple : modifier un texte',
             'message': "Peu d'impacts techniques, faible risque",
             'points': [{'label': 'ÉCRAN', 'detail': 'Libellé changé'},
                        {'label': 'API', 'detail': 'Inchangée'},
                        {'label': 'BDD', 'detail': 'Inchangée'},
                        {'label': 'TEST', 'detail': 'Visuel'}],
             'speaker_notes': """\
Exemple : remplacer 'Créer' par 'Enregistrer l'ordre'.
Une modification de libellé peut être limitée au Front-End.
Il faut tout de même vérifier la localisation, les tests d'écran et le contexte d'accessibilité.
Cet exemple aide à distinguer une modification visible peu risquée d'une évolution métier.
""",
             'minutes': 3,
             'type': 'content'},
            {'number': 40,
             'title': "Ajout d'un champ : un impact en chaîne",
             'message': 'Le nouveau champ traverse plusieurs couches',
             'points': [{'label': 'ANGULAR', 'detail': 'Champ Priorité'},
                        {'label': 'API', 'detail': 'Validation'},
                        {'label': 'MARIADB', 'detail': 'Nouvelle colonne'},
                        {'label': 'TESTS', 'detail': 'Affichage + erreur'}],
             'speaker_notes': """\
Ajouter le champ 'Priorité clinique' n'est pas uniquement dessiner une liste.
Angular doit afficher la valeur.
L'API doit recevoir, valider et transmettre la donnée.
MariaDB doit stocker la colonne ou la relation.
Les scénarios incluent obligatoire/optionnel, valeurs autorisées, historique et API existantes.
Le coût augmente avec la complexité des données.
""",
             'minutes': 4,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-40-field-impact.svg',
                         'alt': 'Propagation d’un nouveau champ à travers interface, API et base',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Ajout d'un champ : un impact en chaîne'.
Intention : Propagation d’un nouveau champ à travers interface, API et base.
Contexte : ANGULAR : Champ Priorité; API : Validation; MARIADB : Nouvelle colonne; TESTS : Affichage + erreur.
Libellés du schéma : 'UN CHAMP TRAVERSE PLUSIEURS COUCHES' ; 'ANGULAR' ; 'champ UI' ; 'API' ; 'valide la valeur' ; 'MARIADB' ; 'colonne' ; 'TESTS · données · erreurs · affichage'.
""",
                         }},
            {'number': 41,
             'title': 'Modification de workflow : impacts transverses',
             'message': 'Front, back, base, tests, documentation et migration',
             'points': [{'label': 'FRONT', 'detail': 'Nouvel écran'},
                        {'label': 'BACK', 'detail': 'Règles'},
                        {'label': 'BDD', 'detail': 'Modèle'},
                        {'label': 'TEST', 'detail': 'Scénarios'},
                        {'label': 'DOC', 'detail': 'Manuel'},
                        {'label': 'MIGRATION', 'detail': 'Données'}],
             'speaker_notes': """\
Modifier un workflow peut changer l'ordre des étapes, les validations ou les décisions.
Chaque couche peut être concernée.
Il faut mettre à jour les tests, la documentation et une migration si des données existantes doivent être adaptées.
Exemple : rendre la priorité obligatoire pour certains types d'ordres.
Le nombre de cas doit être estimé avec l'équipe.
""",
             'minutes': 5,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-41-workflow-impact.svg',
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
            {'number': 42,
             'title': 'Cas réel middleware : ajouter « Priorité clinique »',
             'message': 'Une donnée métier peut impacter tout le système',
             'points': [{'label': 'ÉCRAN', 'detail': 'Liste de priorités'},
                        {'label': 'API', 'detail': 'Contrôle des valeurs'},
                        {'label': 'BDD', 'detail': 'Stockage + historique'},
                        {'label': 'HL7', 'detail': 'Mapping du champ'},
                        {'label': 'ASTM', 'detail': 'Compatibilité'},
                        {'label': 'IFT', 'detail': 'Affichage'}],
             'speaker_notes': """\
Cas réaliste : ajouter 'Priorité clinique' à Lab Composer.
Front-End : saisie, affichage et traduction.
API : validation des valeurs autorisées.
BDD : stockage, migration et historique.
HL7 : mapping vers un segment ou champ compatible.
ASTM : prise en charge selon les équipements.
IFT : affichage dans les interfaces.
Tests : erreurs, priorités multiples, anciens ordres et intégrations.
La complexité vient des contrats entre les systèmes.
""",
             'minutes': 6,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-42-middleware-integration.svg',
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
            {'number': 43,
             'title': 'Synthèse visuelle',
             'message': 'Ordinateur → Programme → Architecture → Produit',
             'points': [{'label': 'ORDINATEUR', 'detail': 'CPU • RAM • DISQUE'},
                        {'label': 'PROGRAMME', 'detail': 'Données • règles'},
                        {'label': 'LANGAGES', 'detail': 'C# • TS • SQL'},
                        {'label': 'GIT', 'detail': 'Collaboration'},
                        {'label': 'WEB', 'detail': 'Angular • API • BDD'},
                        {'label': 'PRODUIT', 'detail': 'Lab Composer'}],
             'speaker_notes': """\
Synthétiser le parcours complet.
Un ordre est porté par des données stockées dans une mémoire persistante.
Des programmes exécutent les règles.
Plusieurs langages interviennent.
Git permet de construire et revoir les changements.
L'architecture web relie l'interface, le serveur et la base.
Le produit délivre la fonctionnalité au biologiste.
""",
             'minutes': 3,
             'type': 'content',
             'diagram': {'asset': 'resources/diagrams/slide-43-synthesis.svg',
                         'alt': 'Synthèse allant des composants machine au produit Lab Composer',
                         'state': 'to_review',
                         'prompt': """\
Diapositive : 'Synthèse visuelle'.
Intention : Synthèse allant des composants machine au produit Lab Composer.
Contexte : ORDINATEUR : CPU • RAM • DISQUE; PROGRAMME : Données • règles; LANGAGES : C# • TS • SQL; GIT : Collaboration; WEB : Angular • API • BDD; PRODUIT : Lab Composer.
Libellés du schéma : 'DE LA MACHINE AU PRODUIT' ; 'ORDINATEUR · CPU / RAM' ; 'PROGRAMME · règles' ; 'C# · TypeScript · SQL' ; 'ARCHITECTURE · API / BDD' ; 'PRODUIT · Lab Composer'.
""",
                         }},
            {'number': 44,
             'title': '6 messages clés à retenir',
             'message': 'Les évolutions visibles peuvent cacher une grande complexité',
             'points': [{'label': '1', 'detail': "Un logiciel est une suite d'instructions"},
                        {'label': '2', 'detail': 'Les données sont centrales'},
                        {'label': '3', 'detail': 'Une application moderne a plusieurs couches'},
                        {'label': '4', 'detail': 'Git permet le travail collaboratif'},
                        {'label': '5', 'detail': 'Une US peut toucher plusieurs couches'},
                        {'label': '6', 'detail': "La complexité n'est pas visible"}],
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
             'type': 'content'}]}
