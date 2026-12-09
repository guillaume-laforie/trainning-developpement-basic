# Presentation content model. Edit this data to change the deck.

PRESENTATION_MODEL = {
    "title": "Comprendre le développement informatique",
    "subtitle": "Formation Product Owner — 3 heures",
    "diagram_prompt_defaults": {
        "audience": "Product Owners francophones travaillant sur des logiciels de gestion de laboratoires médicaux.",
        "rendering_instructions": """\
Crée un schéma pédagogique vectoriel éditable en français.
Style plat cohérent avec le deck : fond clair, bleu marine et bleu, accents sobres, bon contraste.
Préserve le sens et les libellés fournis sans les traduire ni les reformuler. Choisis librement la composition et le placement; évite les coordonnées fixes.
Retourne un SVG autonome en viewBox 0 0 640 420, avec des éléments enfants directs <rect>, <circle>, <line> et <text> (<title>/<desc> facultatifs).
Pas d’image raster, de groupe, de chemin, de filtre, de dégradé ni de ressource externe.
""",
    },
    "slides": [
        {
            "title": "Comprendre le développement informatique",
            "speaker_notes": """\
Cette formation ne vise pas l'apprentissage du code. Elle vise le vocabulaire, les notions de base, la compréhension de l'architecture et le dialogue avec les équipes.
""",
            "minutes": 4,
            "type": "cover",
        },
        {
            "title": "Pourquoi cette formation ?",
            "points": [
                "Comprendre les concepts techniques",
                "Avoir des bases de programmation",
                "Être capable de dialoguer avec les développeurs",
                "Être capable de requêter simplement une base de données",
            ],
            "speaker_notes": """\
L'objectif est de rendre les échanges quotidiens plus précis.
Exemple : demander l'ajout du champ « Priorité clinique » peut sembler simple, mais cette évolution peut toucher l'écran, l'API, la base de données, les trames HL7/ASTM, les tests et les migrations.
À la fin, les Product Owners pourront poser les bonnes questions : quelles couches sont concernées ? Quelles données sont modifiées ? Quelle intégration est impactée ? Quelle validation est nécessaire ?
""",
            "minutes": 2,
        },
        {"type": "section_divider", "title": "Comment fonctionne un ordinateur ?"},
        {
            "title": "Une histoire simplifiée de l'informatique",
            "points": [
                "1936 :Machine de Turing",
                "1940-50 :Premiers ordinateurs",
                "1969 : Internet",
                "1990+ : Applications Web",
            ],
            "speaker_notes": """\
Turing propose un modèle théorique : une machine peut suivre des instructions sur des symboles.
Les premiers ordinateurs rendent possible l'exécution mécanique de ces instructions.
Internet permet aux machines de communiquer.
Voici quelques ordres de grandeur : la Bombe britannique (1936) effectuait 100 à 300 rotations/s ; l'ENIAC (1940-50) réalisait 5 000 additions/s avec 200 octets de mémoire ; l'IBM System/360 (1946) exécutait 1 à 3 millions d'instructions par seconde, avec 1 Mo de RAM et environ 20 Mo de stockage ; un PC moderne dépasse 100 milliards d'opérations/s et dispose de 256 Go de RAM et de 3 To de stockage.
Les applications web rendent ces capacités utilisables depuis un navigateur ou une interface utilisateur.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/history-timeline.svg",
                "alt": "Repères chronologiques de la machine théorique aux applications "
                "web",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'Une histoire simplifiée de l'informatique'.
Intention : Repères chronologiques de la machine théorique aux applications web.
Contexte : 1936 : Machine de Turing; 1940-50 : Premiers ordinateurs; 1969 : Internet; 1990+ : Applications Web.
Libellés du schéma : 'QUATRE REPÈRES DE L'HISTOIRE INFORMATIQUE' ; '1936' ; 'Machine' ; 'de Turing' ; '1940–50' ; 'Premiers' ; 'ordinateurs' ; '1969' ; 'Internet' ; '1990+' ; 'Applications' ; 'Web' ; 'Du calcul théorique aux services accessibles par navigateur.'.
""",
            },
            "pictures": [
                "resources/Alan_Turing.jpg",
                "resources/turing_Bombe.jpg",
                "resources/eniac.jpg",
            ],
        },
        {
            "title": "Le modèle simplifié : une Machine de Turing",
            "points": [
                "ENTRÉES : données connues",
                "MACHINE : Lire • Décider • Calculer • Écrire",
                "SORTIE : nouvelles données",
            ],
            "speaker_notes": """\
Le schéma simplifie volontairement. Une machine de Turing sait lire une instruction, agir selon son état, écrire ou modifier une donnée, puis passer à l'instruction suivante.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/turing-machine.svg",
                "alt": "Entrées, machine exécutant le programme et sortie confirmée",
                "state": "reviewed",
                "prompt": """\
Intention : Entrées, machine exécutant le programme en boucle et sortie.
Contexte : ENTRÉES; MACHINE : boucle sur Lire • Décider • Calculer • Écrire; SORTIES.
Libellés du schéma : 'UNE MACHINE LIT, AGIT ET PRODUIT' ; 'ENTRÉE' ; 'PROGRAMME' ; 'Lire' ; 'Décider · Écrire' ; 'instruction suivante' ; 'SORTIE' ; 'Le résultat dépend des instructions exécutées.'.
""",
            },
        },
        {
            "title": "Les quatre composants essentiels",
            "points": [
                "CPU : Exécute les instructions",
                "RAM : Mémoire temporaire rapide",
                "DISQUE : Données persistantes",
                "RÉSEAU : Échange entre machines",
            ],
            "speaker_notes": """\
CPU : unité de calcul. RAM : espace de travail rapide mais temporaire. Disque : stockage durable. Réseau : liaison avec les autres machines ou systèmes.
Analogie : une paillasse de laboratoire. Le CPU traite, la RAM contient les éléments immédiatement utiles, le disque est l'archivage, le réseau correspond aux tubes ou systèmes qui transportent les demandes.
Pour Lab Composer installé en interne : l'application peut s'exécuter sur des serveurs de l'établissement, avec accès réseau aux instruments, IFT ou HL7.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/computer.svg",
                "alt": "Rôles du processeur, de la mémoire, du disque et du réseau",
                "state": "reviewed",
                "prompt": """\
Contexte : CPU : Exécute les instructions; RAM : Mémoire temporaire rapide; DISQUE : Données persistantes; RÉSEAU : Échange entre machines.
le CPU est central accède aux autre composant, le réseaux permettant de communiquer avec d'autre ordinateur
""",
            },
        },
        {"type": "section_divider", "title": "Qu'est-ce qu'un programme ?"},
        {
            "title": "Qu'est-ce qu'un programme ?",
            "points": [
                "Un programme est une suite d'instructions ordonnée.",
                "Lire une donnée",
                "Modifier une donnée",
                "Enregistrer une donnée",
                "Afficher une donnée",
                "etc.",
            ],
            "speaker_notes": """\
Un programme est une suite d'instructions ordonnée.
Le langage humain et le code sont différents : le code décrit précisément les actions que l'application doit réaliser.
""",
            "minutes": 2,
        },
        {
            "title": "Les variables : des données nommées",
            "points": [
                'Id = "P-10452"',
                'Nom = "Dupont"',
                'Priorité = "Urgente"',
                "Nom_Naissance = Nom",
            ],
            "speaker_notes": """\
Une variable est une zone où le programme conserve une donnée. Elle possède un nom lisible et une valeur.
PatientId contient l'identifiant du patient. Nom contient le nom. Priorité contient 'urgente' ou une autre valeur métier.
Les règles peuvent utiliser ces variables : si la priorité est urgente, appliquer la validation appropriée.
Dans le modèle de données, ces valeurs peuvent ensuite être enregistrées dans MariaDB.
""",
            "minutes": 2,
        },
        {
            "title": "Les conditions : suivre une règle",
            "points": [
                "Une condition permet d'appliquer une règle et de conditionner une action en fonction du résultat.",
                "SI : patient existe",
                'ALORS : Passer la priorité en "Urgent"',
                "SINON : Afficher l'erreur",
            ],
            "speaker_notes": """\
Une condition permet d'appliquer une règle et de conditionner une action en fonction du résultat.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/condition.svg",
                "alt": "Branche SI, ALORS et SINON selon la présence du patient",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'Les conditions : suivre une règle'.
Intention : Branche SI, ALORS et SINON selon la présence du patient.
Contexte : SI : patient existe; ALORS : Passer la priorité en "Urgent"; SINON : Afficher l'erreur.
Libellés du schéma : 'UNE CONDITION CHOISIT UNE VOIE' ; 'SI' : 'patient existe ?' ; 'ALORS' : 'Passer la priorité en "Urgent"' ; 'SINON' : 'Afficher l'erreur'.
""",
            },
        },
        {
            "title": "Les boucles : répéter les instructions",
            "points": [
                "Pour chaque analyse : NA, TP, Rh",
                "Résultat : valider le résultat",
            ],
            "speaker_notes": """\
Une boucle répète une action pour chaque élément d'une liste.
Plus la liste contient d'éléments, plus le traitement demande du temps. Le coût peut aussi augmenter si chaque analyse déclenche une validation externe ou un appel réseau.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/loop.svg",
                "alt": "Traitement répété de chaque analyse",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'Les boucles : répéter les instructions'.
Intention : Traitement répété de chaque analyse.
Contexte : pour chaque analyse (NA, TP, Rh) ; résultat : valider le résultat.
Libellés du schéma : 'RÉPÉTER LE TRAITEMENT POUR CHAQUE ANALYSE' ; 'Liste' ; 'd'analyses' ; 'POUR CHAQUE' ; 'Vérifier' ; 'valider' ; 'Répéter jusqu'à la dernière analyse'.
""",
            },
        },
        {
            "title": "Les fonctions : donner un nom à une action",
            "points": [
                "VerifierPatient() : Identité + dossier",
                "CalculerAge() : Date de naissance",
                "CreerAnalyse() : Patient + analyses",
            ],
            "speaker_notes": """\
Une fonction est un bloc d'instructions nommé.
Elle rend le code plus lisible et évite de répéter les mêmes actions.
VerifierPatient() peut vérifier plusieurs informations ; CalculerAge() peut prendre une date de naissance et produire un âge ; CreerAnalyse() peut centraliser les validations.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/functions.svg",
                "alt": "Entrées transmises à une fonction et résultat produit",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'Les fonctions : donner un nom à une action'.
Intention : Entrées transmises à une fonction et résultat produit.
Contexte : VerifierPatient() : identité + dossier ; CalculerAge() : date de naissance ; CreerDemande() : patient + analyses.
Libellés du schéma : 'UNE FONCTION NOMMÉE RÉUTILISE UNE ACTION' ; 'Entrées' ; 'patient + analyses' ; 'FONCTION' ; 'CreerDemande()' ; 'vérifier · enregistrer' ; 'Résultat' ; 'demande confirmée' ; 'Un nom masque les étapes et facilite leur réutilisation.'.
""",
            },
        },
        {
            "title": "L'abstraction : utiliser sans connaître l'intérieur",
            "points": [
                "Appel simple : ValiderPatient()",
                "Boîte noire : Règles internes",
                "Résultat : Patient validé",
            ],
            "speaker_notes": """\
L'abstraction cache les détails complexes derrière une interface simple.
L'utilisateur utilise le produit sans connaître les requêtes SQL, les appels API ou les validations.
Une équipe peut aussi utiliser une fonction sans connaître toutes ses instructions.
Cependant, l'abstraction ne supprime pas les contraintes : disponibilité, performance, erreurs et données restent nécessaires.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/abstraction.svg",
                "alt": "Interface simple autour d’un mécanisme logiciel complexe",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'L'abstraction : utiliser sans connaître l'intérieur'.
Intention : Interface simple autour d’un mécanisme logiciel complexe.
Contexte : Appel simple : ValiderPatient(); Boîte noire : REX-droits-traçabilté-etc...; Résultat : Patient validé.
Libellés du schéma : 'INTERFACE SIMPLE, MÉCANISME COMPLEXE' ; 'Appel simple' ; 'ValiderPatient()' ; 'BOÎTE NOIRE' ; 'REX-droits-traçabilté-etc...' ; 'Résultat' ; 'patient validé' ; 'L'abstraction cache les détails, pas les contraintes.'.
""",
            },
        },
        {
            "title": "Synthèse : quatre briques du programme",
            "points": [
                "VARIABLE : Conserve les données",
                "CONDITION : Décide",
                "BOUCLE : Répète",
                "FONCTION : Organise",
            ],
            "speaker_notes": """\
Reprendre les quatre concepts avec un exemple de demande.
Variables : PatientId, Nom, Priorité.
Conditions : le patient existe-t-il ?
Boucles : traiter chaque analyse.
Fonctions : VérifierPatient(), CalculerAge(), CréerDemande().
Ce vocabulaire permet déjà de comprendre une User Story comme une description des données, décisions, répétitions et actions attendues.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/concepts.svg",
                "alt": "Variables, conditions, boucles et fonctions",
                "state": "reviewed",
                "prompt": """\
Diapositive : 'Synthèse : quatre briques du programme'.
Intention : Variables, conditions, boucles et fonctions.
Contexte : VARIABLE : Conserve les données; CONDITION : Décide; BOUCLE : Répète; FONCTION : Organise.
Libellés du schéma : 'QUATRE BRIQUES POUR DÉCRIRE UN PROGRAMME' ; 'VARIABLE' ; 'conserve une donnée' ; 'CONDITION' ; 'décide selon la règle' ; 'BOUCLE' ; 'répète pour une liste' ; 'FONCTION' ; 'organise les actions'.
""",
            },
        },
        {"type": "section_divider", "title": "Les langages de programmation"},
        {
            "title": "Qu'est-ce qu'un langage de programmation ?",
            "content": "Un langage de programmation est une abstraction qui permet à un humain de décrire un traitement complexe à partir d'un nombre limité de concepts (variables, conditions, boucles, fonctions), sans avoir à manipuler directement les instructions élémentaires de la machine.",
            "speaker_notes": """\
""",
            "minutes": 1,
        },
        {
            "title": "Le langage de la machine",
            "content": """\
Un ordinateur ne comprend que deux états :
- 0 (OFF)
- 1 (ON)
Toute l'information est donc représentée en binaire (base 2):
- 11001010
- 1*128 1*64 0*32 0*16 1*8 0*4 1*2 0*1
- 128 + 64 + 8 +2 = 202
""",
            "speaker_notes": """\
""",
            "minutes": 1,
        },
        {
            "title": "Les unités en binaire",
            "content": """\
- 1 bit = 0 ou 1
- 8 bits = 1 octet (byte)

Unités principales :
- 1 Ko = 1 024 octets
- 1 Mo = 1 024 Ko
- 1 Go = 1 024 Mo
- 1 To = 1 024 Go
""",
            "speaker_notes": """\
Lettre : ~1 octet
Document : quelques Ko
Image : quelques Mo
Base de données : plusieurs Go
""",
            "minutes": 1,
        },
        {
            "title": "Pourquoi l'hexadécimal ?",
            "content": """\
Le binaire devient vite difficile à lire :
- 1100101010111110

Les informaticiens utilisent alors l'hexadécimal (base 16) :
- 0123456789ABCDEF

Exemple :
- 0b11001010
- 0xCA = 12 × 16 + 10
- 202
""",
            "speaker_notes": """\
""",
            "minutes": 1,
        },
        {
            "title": "Pourquoi existe-t-il plusieurs langages ?",
            "points": [
                "C# : logique serveur",
                "TypeScript : interface Angular",
                "SQL : données",
                "PowerShell : Automatisation",
            ],
            "speaker_notes": """\
Les langages ne sont pas concurrents sur un même écran : ils interviennent à des endroits différents.
C# sert principalement au back-end ASP.NET Core.
TypeScript développe l'interface Angular.
SQL interroge ou modifie MariaDB.
PowerShell automatise des tâches d'exploitation.
Un langage est donc un outil, choisi selon les contraintes du composant.
""",
            "minutes": 1,
        },
        {
            "title": "Pourquoi existe-t-il plusieurs types de langages ?",
            "content": """\
Un langage de programmation permet de décrire des traitements exécutés par une machine.

Le processeur ne comprend que le langage machine.

Les programmes doivent donc être traduits avant exécution.

Deux grandes approches :
- Langages compilés
- Langages interprétés
""",
            "speaker_notes": """\
Cette slide introduit le problème fondamental. Les développeurs écrivent du code dans un langage compréhensible par les humains, mais le processeur ne comprend que des instructions machine. Il faut donc une étape de traduction. Historiquement deux approches sont apparues : la compilation et l'interprétation. L'objectif de cette partie est de comprendre ces concepts sans entrer dans les détails techniques.
""",
            "minutes": 1,
        },
        {
            "title": "Les langages compilés",
            "content": """\
Principe :
Code source → Compilation → Exécutable → Exécution
Exemples :
- C
- C++
<pause>

Avantages :
- Très rapide
- Pas d'interpréteur nécessaire pendant l'exécution
Inconvénient :
- Nécessite une phase de compilation
""",
            "speaker_notes": """\
Comparer la compilation à la traduction complète d'un livre avant sa publication. Une fois le travail effectué, le résultat peut être lu directement. Le programme compilé est déjà traduit pour la machine. C'est souvent l'approche privilégiée pour les applications nécessitant les meilleures performances.
""",
            "minutes": 2,
        },
        {
            "title": "Les langages interprétés",
            "content": """\
Principe :
Code source → Interpréteur → Exécution
Exemples :
- Python
- PowerShell
<pause>

Avantages :
- Développement rapide
- Pas de compilation préalable
Inconvénient :
- Exécution généralement plus lente
- Dépendance à l'interpréteur
""",
            "speaker_notes": """\
Comparer cette approche à un interprète humain qui traduit une conversation en temps réel. Chaque instruction est lue puis exécutée au fur et à mesure. Cette approche facilite le développement et l'administration système. PowerShell est un bon exemple connu dans les environnements Windows.
""",
            "minutes": 2,
        },
        {
            "title": "Le modèle moderne : le bytecode",
            "content": """\
Approche hybride :
Code source → Compilation → Bytecode → Runtime → Machine
Exemples :
- Java → JVM
- C# → .NET Runtime
<pause>

Avantages :
- Portable
- Bon compromis entre performance et flexibilité
""",
            "speaker_notes": """\
Expliquer que beaucoup de technologies modernes utilisent une solution intermédiaire. Le code n'est pas traduit directement en langage machine mais dans un langage intermédiaire appelé bytecode. Celui-ci est ensuite exécuté par un runtime. C'est le modèle utilisé par Java et .NET, deux technologies très répandues en entreprise.
""",
            "minutes": 2,
        },
        {
            "title": "Les langages utilisés dans l'entreprise",
            "points": [
                "Navigateur : TypeScript + Angular",
                "Serveur : C# + ASP.NET Core",
                "BDD : SQL + MariaDB",
                "Installation et support : PowerShell",
            ],
            "speaker_notes": """\
Présenter le trajet d'une donnée pour introduire les technologies.
Angular affiche les écrans. C# implémente les règles serveur. SQL échange avec MariaDB. PowerShell facilite l'installation, les sauvegardes ou les opérations.
Pour le PO, l'enjeu n'est pas d'écrire ces langages, mais de comprendre qu'une évolution peut traverser plusieurs langages.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/language-stack.svg",
                "alt": "Langages employés dans le navigateur, le serveur, la base et "
                "l’installation",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Les langages utilisés dans l'entreprise'.
Intention : Langages employés dans le navigateur, le serveur, la base et l’installation.
Contexte : Navigateur : TypeScript + Angular; Serveur : C# + ASP.NET Core; BDD : SQL + MariaDB; Support (en transverse sur ASP.NET Core et MariaDB) : PowerShell.
Libellés du schéma : 'UN LANGAGE PAR ZONE DU PRODUIT' ; 'NAVIGATEUR' ; 'TypeScript · Angular' ; 'SERVEUR' ; 'C# · ASP.NET Core' ; 'BASE DE DONNÉES' ; 'SQL · MariaDB' ; 'PowerShell · Support'.
""",
            },
        },
        {
            "title": "PowerShell : manipuler des fichiers",
            "code": {
                "language": "powershell",
                "content": """\
$Repertoire = "C:\\Travail\\repos\\trainning-developpement-basic"

# Recherche récursive des fichiers
$Fichiers = Get-ChildItem -Path $Repertoire -File -Recurse

# Tri par taille décroissante
$FichiersTries = $Fichiers | Sort-Object Length -Descending

# Les 10 plus gros fichiers
$Top10 = $FichiersTries | Select-Object -First 10

# Affichage
foreach ($Fichier in $Top10)
{
    $TailleMo = [Math]::Round($Fichier.Length / 1MB, 2)

    if ($Fichier.Extension -eq ".jpg")
    {
        Write-Host "[IMG] $TailleMo Mo - $($Fichier.Name)"
    }
    else
    {
        Write-Host "      $TailleMo Mo - $($Fichier.Name)"
    }
}
                 """,
            },
            "speaker_notes": """\
Ce script reprend les quatre concepts :
- Variables
- Condition
- Boucle
PowerShell est souvent utilisé pour automatiser l'installation, la configuration ou le diagnostic d'un environnement.
""",
            "minutes": 3,
        },
        {"type": "interlude", "content": "Exercice", "minutes": 10},
        {
            "title": "C# : exemple en C#",
            "code": {
                "language": "csharp",
                "content": """\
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
            "speaker_notes": """\
Le même besoin est décrit en C# :
- Variables : patientId est une chaîne et analyses est un tableau de chaînes.
- Condition : if vérifie que l'identifiant n'est ni vide ni composé d'espaces.
- Boucle : foreach parcourt les analyses disponibles.
- Fonction : AfficherAnalyse rassemble l'affichage dans une méthode réutilisable.
Dans l'application, une règle métier côté serveur doit être contrôlée par le Back-End, même si l'interface effectue aussi une validation. Cet exemple illustre la syntaxe, pas une règle métier ni une décision médicale.
""",
            "minutes": 3,
        },
        {
            "title": "Environnement de développement",
            "content": """\
Il est possible de développer avec Notepad et de lancer les outils en ligne de commande.
Il est généralement plus simple d'utiliser un IDE.
                 """,
            "speaker_notes": """\
IDE signifie « environnement de développement intégré » (Integrated Development Environment).
""",
            "minutes": 1,
        },
        {"type": "section_divider", "title": "Développement collaboratif"},
        {
            "title": "Pourquoi Git, TFS, SVN et CVS existent-ils ?",
            "content": """\
Plusieurs besoins :
- Conservation de l'historique
- Traçabilité
- Travail collaboratif
""",
            "speaker_notes": """\
Avant Git, partager un fichier pouvait écraser le travail d'un autre développeur.
Git conserve les modifications sous forme d'historique. Il permet de savoir qui a changé quoi, de revenir à une version et de fusionner les contributions.
Pour Lab Composer, plusieurs équipes peuvent travailler sur l'écran, l'API, les protocoles ou l'installation sans perdre les changements validés.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/git-history.svg",
                "alt": "Comparaison entre les fichiers écrasés et l’historique Git partagé",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Pourquoi Git existe ?'.
Intention : Comparaison entre les fichiers écrasés et l’historique Git partagé.
Contexte : AVANT : Fichiers écrasés; MAINTENANT : Historique partagé; RÉSOLUTION : Convergence contrôlée.
Libellés du schéma : 'DE FICHIERS ÉCRASÉS À L'HISTORIQUE PARTAGÉ' ; 'SANS HISTORIQUE' ; 'v1' ; 'v2?' ; 'AVEC GIT' ; 'commit' ; 'revue' ; 'fusion' ; 'Comparer, revenir en arrière et réunir les contributions.'.
""",
            },
        },
        {
            "title": "Repository, commits, branches, tags",
            "points": [
                "Repository : le projet complet",
                "Commit : une modification d'un ou de plusieurs fichiers",
                "Tag : étiquette associée à un état du repository",
            ],
            "speaker_notes": """\
Un repository est un espace de stockage du code.
Un commit est une photographie validée d'un ensemble de modifications, accompagnée d'un message.
Exemple : commit sur l'écran pour Priorité clinique, puis commit sur l'API, puis commit sur MariaDB.
L'historique permet aux développeurs de comprendre la progression et aux équipes de revenir à une version connue.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/commits.svg",
                "alt": "Repository et progression du changement à travers trois commits",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Repository, commits, branches, tags'.
Intention : Repository et progression du changement à travers des commits et tags (sans branches).
Contexte : Repository : Projet complet; 3 Commits et un tag sur le commit 2.
Libellés du schéma : 'UN REPOSITORY CONTIENT UN HISTORIQUE DE COMMITS' ; 'REPOSITORY' ; 'projet complet' ; 'COMMITS' ; 'commit 1' ; 'commit 2' / tag 'v1' ; 'commit 3' ; 'Chaque commit décrit une étape vérifiable du changement.'.
""",
            },
        },
        {
            "title": "Les branches : isoler une évolution",
            "points": [
                "Branch : ligne de travail issue du repository",
                "Merge : fusion d'une branche dans une autre",
            ],
            "speaker_notes": """\
Une branche crée une ligne de travail indépendante.
La branche main représente généralement le produit stable.
La branche feature/stat contient les changements pour une évolution sans perturber directement la version principale.
Après revue et tests, les modifications peuvent être fusionnées.
Pour un PO : une branche n'est pas une livraison et une fonctionnalité peut être développée sans être encore mise en production.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/branches.svg",
                "alt": "Branche de fonctionnalité fusionnée dans main après revue",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Les branches : isoler une évolution'.
Intention : Branche de fonctionnalité fusionnée dans main après revue.
Contexte : main : Produit stable; feature/stat : Priorité clinique; merge : Après revue.
Libellés du schéma : 'UNE BRANCHE ISOLE LE TRAVAIL AVANT FUSION' ; 'main' ; 'feature/stat · priorité clinique' ; 'merge après revue' ; 'La branche principale reste stable pendant le développement.'.
""",
            },
        },
        {
            "title": "Pull Request et revue",
            "points": [
                "MODIFICATIONS : Code proposé",
                "REVUE : Design + règles",
                "TESTS : Qualité",
                "FUSION : Code intégré",
            ],
            "speaker_notes": """\
Une Pull Request propose les changements et déclenche une revue.
Les développeurs vérifient la lisibilité, les effets secondaires, les erreurs et les tests.
D'autres rôles peuvent être associés : architecte, expert HL7, responsable qualité ou testeur.
Une revue n'augmente pas seulement la qualité ; elle peut révéler une complexité non prévue dans l'estimation.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/pull-request.svg",
                "alt": "Étapes de revue, tests et fusion d’une Pull Request",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Pull Request et revue'.
Intention : Étapes de revue, tests et fusion d’une Pull Request.
Contexte : MODIFICATIONS : Code proposé; REVUE : Design + règles; TESTS : Qualité; FUSION : Code intégré.
Libellés du schéma : 'PROPOSER · RELIRE · TESTER · FUSIONNER' ; 'CHANGEMENTS' ; 'code proposé' ; 'REVUE' ; 'règles · design' ; 'TESTS' ; 'qualité' ; 'FUSION' ; 'les retours entraînent des corrections'.
""",
            },
        },
        {
            "title": "Les particularités de Git",
            "content": """\
Git a été conçu pour faciliter le travail collaboratif.

Ses principales caractéristiques :
- Chaque développeur possède une copie complète du dépôt et de son historique
- Le travail se fait principalement dans des branches isolées
- La création d'une branche est simple et peu coûteuse
- Les modifications sont fusionnées ensuite dans la branche principale
- Le travail peut continuer même sans connexion au serveur
- Les opérations courantes sont rapides car elles sont effectuées localement

Conséquence :
Les équipes peuvent travailler en parallèle sur de nombreuses fonctionnalités.
""",
            "speaker_notes": """\
Avant Git, de nombreux systèmes de gestion de source reposaient sur un serveur central contenant l'unique copie complète du projet.
Git adopte une autre approche : chaque développeur possède une copie intégrale du dépôt, y compris tout l'historique.
Cette architecture favorise le travail en parallèle. Dans Git, créer une branche est une opération très légère. Les développeurs créent donc fréquemment une branche par User Story, bug ou fonctionnalité.
L'autre différence importante est que la plupart des opérations sont réalisées localement, ce qui améliore les performances et permet de continuer à travailler même en cas d'indisponibilité du serveur central.
Cette philosophie explique pourquoi aujourd'hui les workflows modernes reposent largement sur les branches, les Pull Requests et les revues de code.
""",
            "minutes": 3,
        },
        {
            "title": "Git : FETCH, PULL et PUSH",
            "content": """\
Git travaille avec deux dépôts :
- Dépôt local (votre poste)
- Dépôt distant (serveur Git)

FETCH
- Récupère les nouveaux commits du serveur
- Ne modifie pas votre branche locale

PULL
- FETCH + intégration dans votre branche

PUSH
- Envoie vos commits vers le serveur
""",
            "speaker_notes": """\
Ces trois commandes sont souvent confondues par les débutants.
FETCH permet simplement de récupérer les nouveautés présentes sur le serveur. Votre travail local n'est pas modifié.
PULL va plus loin : il récupère les nouveautés puis les fusionne dans la branche sur laquelle vous travaillez.
PUSH est l'opération inverse : elle publie vos commits locaux vers le serveur afin que les autres membres de l'équipe puissent les voir.
Une façon simple de s'en souvenir :

FETCH = Je regarde les nouveautés.
PULL = Je récupère les nouveautés.
PUSH = Je partage mes nouveautés.
""",
            "minutes": 2,
        },
        {
            "title": "Exemple de cycle de travail",
            "content": """\
1. PULL
   Récupérer les derniers changements
2. Développer
   Modifier le code
3. COMMIT
   Sauvegarder localement
4. PUSH
   Publier les changements
""",
            "speaker_notes": """\
Dans un cycle de développement typique, le développeur commence souvent par un PULL afin de partir de la dernière version du projet.
Il réalise ensuite ses modifications, effectue un ou plusieurs commits locaux puis utilise PUSH pour publier son travail.
C'est ce mécanisme qui permet à plusieurs développeurs de collaborer sur le même produit sans s'échanger des fichiers ou des archives par email.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/git-work-cycle.svg",
                "alt": "Échanges entre le poste local et le serveur distant avec les directions PUSH et PULL",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Exemple de cycle de travail'.
Intention : Montrer les directions opposées de publication locale et de récupération depuis le dépôt distant.
Contexte : PUSH envoie les commits du poste local vers le serveur. PULL récupère les commits du serveur vers le poste local.
Libellés du schéma : 'SERVEUR' ; 'Dépôt partagé' ; 'MON POSTE' ; 'Dépôt local' ; 'PUSH' ; 'PULL' ; 'PUSH : mon poste envoie ses commits au serveur' ; 'PULL : mon poste récupère les commits du serveur'.
""",
            },
        },
        {
            "title": "FETCH vs PULL",
            "content": """\
Situation :
Le serveur contient de nouveaux commits.

FETCH
- Télécharge les commits
- N'impacte pas votre travail

PULL
- Télécharge les commits
- Met à jour votre branche

À retenir :
FETCH = Observer
PULL = Synchroniser
""",
            "speaker_notes": """\
Cette différence est probablement la plus importante à comprendre.
FETCH est une opération sans risque : elle permet simplement de voir ce qui a changé sur le serveur.
PULL est une opération plus intrusive car elle modifie votre copie de travail en intégrant les changements récupérés.
C'est pourquoi certains développeurs préfèrent effectuer un FETCH avant de décider comment intégrer les évolutions de leurs collègues.
""",
            "minutes": 2,
        },
        {"type": "interlude", "content": "Démonstration", "minutes": 10},
        {"type": "interlude", "content": "Exercice", "minutes": 10},
        {"type": "section_divider", "title": "Architecture web moderne"},
        {
            "title": "Principe client / serveur / base de données",
            "points": [
                "CLIENT : navigateur et Angular",
                "SERVEUR : API et ASP.NET Core",
                "BASE DE DONNÉES : MariaDB",
            ],
            "speaker_notes": """\
Le client est l'application utilisée par l'utilisateur. Le serveur reçoit une demande, applique les règles, accède aux données et renvoie une réponse.
Le navigateur ne doit pas être considéré comme la seule source de vérité : une règle sensible doit être vérifiée côté serveur.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/client-server.svg",
                "alt": "Requête du client et réponse du serveur applicatif",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Principe client / serveur / Base de Données'.
Intention : Architecture simplifiée d'une application web composée d'un client (navigateur), d'un serveur (API métier) et d'une base de données.
Contexte : CLIENT : navigateur; SERVEUR : API web; BASE DE DONNÉES : SQL.
Libellés du schéma : 'LE CLIENT DEMANDE, LE SERVEUR DÉCIDE, LA BASE PERSISTE' ; 'CLIENT' ; 'Navigateur' ; 'saisie + affichage' ; 'SERVEUR' ; 'API métier' ; 'règles + données' ; 'DATA' ; 'Persistance'.
""",
            },
        },
        {
            "title": "Responsabilités du Front-End",
            "points": [
                "AFFICHER : Écrans et données",
                "SAISIR : Capturer les interactions avec l'utilisateur",
                "PRÉVALIDER : Vérifier les saisies pour un retour immédiat",
                "APPELER : contacter le serveur et traiter les réponses",
            ],
            "speaker_notes": """\
Le Front-End Angular affiche les écrans, organise la saisie et fournit les retours immédiats.
Il vérifie par exemple qu'un champ est rempli avant l'envoi.
Il traduit les réponses de l'API en messages compréhensibles.
Certaines validations sont répétées côté serveur pour éviter qu'une demande directe ne contourne l'interface.
""",
            "minutes": 2,
        },
        {
            "title": "Responsabilités du Back-End",
            "points": [
                "RECEVOIR : les demandes du Front-End",
                "VALIDER : Appliquer les règles métier",
                "ORCHESTRER : organiser le traitement par fonction/module",
                "PERSISTER : Appeler la base de données",
            ],
            "speaker_notes": """\
Le Back-End reçoit les demandes via des API.
Il vérifie les règles métier : patient valide, analyses compatibles, priorité autorisée.
Il appelle les composants nécessaires puis accède à MariaDB.
Il renvoie une réponse structurée : succès ou erreur, avec les informations utiles à l'interface.
""",
            "minutes": 3,
        },
        {
            "title": "Responsabilités de la base de données",
            "points": [
                "PERSISTANCE : garantir la sauvegarde",
                "CROISER : utiliser les relations pour croiser les données",
                "CONTRAINTES : vérifier l'intégrité",
            ],
            "speaker_notes": """\
MariaDB stocke les données structurées et garantit des relations cohérentes.
Les contraintes empêchent certaines erreurs : identifiant absent, relation invalide, doublon.

""",
            "minutes": 2,
        },
        {
            "title": "Cycle complet d'une requête",
            "points": [
                "Utilisateur : Clique",
                "Angular : Prépare",
                "API : Valide",
                "BDD : Enregistre",
                "API : Répond",
                "Angular : Confirme",
            ],
            "speaker_notes": """\
Décrire une lecture progressive :
1. L'utilisateur clique sur 'enregistrer'.
2. Angular prépare une requête.
3. ASP.NET Core valide les règles.
4. MariaDB enregistre les données.
5. L'API renvoie le résultat.
6. Angular affiche la confirmation.
Chaque flèche peut échouer. Il faut donc prévoir les cas techniques et métier.
""",
            "minutes": 4,
            "diagram": {
                "asset": "resources/diagrams/request-cycle.svg",
                "alt": "Cycle entre utilisateur, Angular, API et base de données",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Cycle complet d'une requête'.
Intention : Cycle entre utilisateur, Angular, API et base de données.
Contexte : Utilisateur : Clique; Angular : Prépare; API : Valide; BDD : Enregistre; API : Répond; Angular : Confirme.
Libellés du schéma : 'CYCLE D'UNE REQUÊTE WEB' ; 'ANGULAR' ; 'prépare / confirme' ; 'API' ; 'valide / répond' ; 'BASE' ; 'enregistre' ; 'UTILISATEUR' ; 'clique / voit' ; 'REQUÊTE' ; 'RÉPONSE'.
""",
            },
        },
        {"type": "interlude", "content": "Démonstration", "minutes": 10},
        {"type": "section_divider", "title": "Les bases de données"},
        {
            "title": "Pourquoi une base de données ?",
            "points": [
                "Mémoire : Temporaire",
                "Disque : Persistant",
                "Base : Structuré + consultable",
                "Sauvegarde : Récupération",
            ],
            "speaker_notes": """\
Une variable disparaît quand le programme s'arrête. MariaDB conserve les demandes, patients et analyses sur disque.
La base permet aussi de rechercher, relier et contrôler les données.
Une sauvegarde ajoute une stratégie de récupération.
Pour un laboratoire, cela permet de retrouver les demandes après redémarrage du serveur ou incident.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/storage.svg",
                "alt": "Mémoire temporaire, disque, base structurée et sauvegarde",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Pourquoi une base de données ?'.
Intention : Mémoire temporaire, disque, base structurée et sauvegarde.
Contexte : Mémoire : Temporaire; Disque : Persistant; Base : Structuré + consultable; Sauvegarde : Récupération.
Libellés du schéma : 'DE LA MÉMOIRE VOLATILE AUX DONNÉES RESTAURABLES' ; 'RAM' ; 'temporaire' ; 'arrêt = perte' ; 'DISQUE' ; 'persistant' ; 'stockage durable' ; 'BASE' ; 'structurée' ; 'requêtable' ; 'COPIE' ; 'restauration' ; 'La sauvegarde protège contre la perte du support.'.
""",
            },
        },
        {
            "title": "CRUD : les quatre opérations sur les données",
            "points": [
                "CREATE : Créer",
                "READ : Lire",
                "UPDATE : Modifier",
                "DELETE : Supprimer",
            ],
            "speaker_notes": """\
CRUD décrit les quatre opérations principales.
Créer une demande, lire une demande, modifier sa priorité, supprimer ou annuler selon les règles.
Dans un produit middleware, 'supprimer' est souvent remplacé par une annulation ou un état, pour conserver la traçabilité.
Une User Story peut être simple à l'écran mais modifier plusieurs opérations CRUD.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/crud.svg",
                "alt": "Opérations Create, Read, Update et Delete sur une donnée",
                "state": "to_review",
                "prompt": """\
Diapositive : 'CRUD : les quatre opérations sur les données'.
Intention : Opérations Create, Read, Update et Delete sur une donnée.
Contexte : CREATE : Créer; READ : Lire; UPDATE : Modifier; DELETE : Supprimer.
Libellés du schéma : 'QUATRE OPÉRATIONS SUR UNE DONNÉE' ; 'DONNÉE' ; 'Patient · Demande' ; 'CREATE · Créer' ; 'READ · Lire' ; 'UPDATE · Modifier' ; 'DELETE · Supprimer'.
""",
            },
        },
        {
            "title": "ACID : fiabilité d'une transaction",
            "points": [
                "ATOMICITÉ : Tout ou rien",
                "COHÉRENCE : Règles respectées",
                "ISOLATION : Usages séparés",
                "DURABILITÉ : Donnée conservée",
            ],
            "speaker_notes": """\
Version vulgarisée :
Atomicité : l'opération complète réussit ou rien n'est enregistré.
Cohérence : les règles sont respectées.
Isolation : deux utilisateurs ne perturbent pas mutuellement la même donnée.
Durabilité : une donnée validée reste conservée.
Exemple : une demande et ses analyses sont enregistrées ensemble.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/acid.svg",
                "alt": "Quatre propriétés ACID d’une transaction fiable",
                "state": "to_review",
                "prompt": """\
Diapositive : 'ACID : fiabilité d'une transaction'.
Intention : Quatre propriétés ACID d’une transaction fiable.
Contexte : ATOMICITÉ : Tout ou rien; COHÉRENCE : Règles respectées; ISOLATION : Usages séparés; DURABILITÉ : Donnée conservée.
Libellés du schéma : 'UNE TRANSACTION FIABLE : ACID' ; 'ATOMICITÉ' ; 'tout ou rien' ; 'COHÉRENCE' ; 'règles respectées' ; 'ISOLATION' ; 'usages séparés' ; 'DURABILITÉ' ; 'donnée conservée'.
""",
            },
        },
        {
            "title": "Excel et les bases de données relationnelles",
            "content": """\
Une base de données relationnelle ressemble à plusieurs feuilles Excel reliées entre elles.

Excel :
- Une feuille = une table
- Une ligne = un enregistrement
- Une colonne = ben pareil

La grande différence :
les tables peuvent être reliées entre elles.
""",
            "speaker_notes": """\
Une base de données relationnelle n'est pas un concept totalement nouveau pour quelqu'un qui utilise Excel.
Une table SQL ressemble beaucoup à une feuille Excel : des colonnes, des lignes, des données.
La différence fondamentale est la notion de relation entre les tables, qui permet de naviguer automatiquement d'une information à une autre.
""",
            "minutes": 2,
        },
        {
            "title": "Notre modèle de données",
            "points": [
                "Patient : identité de la personne",
                "PatientOrder : demande liée au patient",
                "Sample : échantillon lié à la demande",
            ],
            "speaker_notes": """\
Dans notre application de laboratoire, les informations sont réparties par domaine métier.

Les patients sont stockés dans la table Patient.
Les demandes sont stockées dans PatientOrder.
Les échantillons sont stockés dans Sample.

Cette organisation évite les répétitions inutiles.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/data-model-tables.svg",
                "alt": "Tables Patient, PatientOrder et Sample avec leurs champs, clés primaires et clés étrangères",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Notre modèle de données'.
Intention : Présenter les tables métier d'un laboratoire, leurs champs et les références entre elles.
Contexte : Patient a pour champs id, LastName et FirstName. PatientOrder a les champs id et patientid. Sample a les champs id, sampleNumber et patientorderid.
Libellés du schéma : 'UN MODÈLE DE DONNÉES RELIE DES TABLES' ; 'PATIENT' ; 'PK' ; 'id' ; 'LastName' ; 'FirstName' ; 'PATIENTORDER' ; 'patientid' ; 'SAMPLE' ; 'sampleNumber' ; 'patientorderid' ; 'PATIENTID' ; 'PATIENTORDERID' ; 'FK' ; 'PK = clé primaire' ; 'FK = clé étrangère vers une autre table'.
""",
            },
        },
        {
            "title": "Les relations et les cardinalités",
            "points": [
                "Un Patient peut avoir plusieurs PatientOrder.",
                "Un PatientOrder peut contenir plusieurs Sample.",
            ],
            "speaker_notes": """\
Une relation relie deux tables de la base de données.
La cardinalité décrit combien d'objets peuvent être associés de chaque côté de la relation.
Dans notre modèle :
- Un patient peut avoir plusieurs demandes au cours du temps.
- Une demande appartient toujours à un seul patient.

On parle d'une relation 1 vers N (un à plusieurs).
De même :
- Une demande peut contenir plusieurs échantillons.
- Un échantillon appartient toujours à une seule demande.

Les cardinalités représentent en réalité les règles métier du système.
En regardant uniquement ce diagramme, on comprend déjà une partie importante du fonctionnement métier d'un laboratoire.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/relationships-cardinalities.svg",
                "alt": "Relations un-à-plusieurs entre Patient, PatientOrder et Sample, avec cardinalités 1 et N",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Les relations et les cardinalités'.
Intention : Montrer deux relations successives un-à-plusieurs dans un modèle de données de laboratoire.
Contexte : Patient possède plusieurs PatientOrder; chaque PatientOrder appartient à un seul Patient. PatientOrder contient plusieurs Sample; chaque Sample appartient à un seul PatientOrder.
Libellés du schéma : 'LES RELATIONS ET LEURS CARDINALITÉS' ; 'PATIENT' ; 'PK id' ; 'PATIENTORDER' ; 'PK id' ; 'FK patientid' ; 'SAMPLE' ; 'PK id' ; 'FK patientorderid' ; 'possède' ; 'contient' ; '1' ; 'N' ; '1 = un seul' ; 'N = plusieurs'.
""",
            },
        },
        {
            "title": "FROM : où chercher les données ?",
            "content": """\
Une requête SQL commence par choisir la source des données.

SELECT *
FROM Sample

FROM indique la table à consulter.

Dans notre modèle :
- Patient
- PatientOrder
- Sample
""",
            "speaker_notes": """\
Avant de récupérer une information, il faut savoir où elle est stockée.
FROM répond à la question : dans quelle table allons-nous chercher ?
C'est l'équivalent de choisir une feuille de calcul dans Excel.
""",
            "minutes": 1,
        },
        {
            "title": "SELECT : quelles informations récupérer ?",
            "content": """\
SELECT permet de choisir les colonnes à afficher.

SELECT id, sampleNumber
FROM Sample

Résultat :
- id
- sampleNumber

SELECT correspond au choix des colonnes à afficher.
""",
            "speaker_notes": """\
Une table peut contenir de nombreuses colonnes.
SELECT permet d'indiquer quelles informations nous intéressent réellement.
On évite ainsi de retourner des données inutiles.
""",
            "minutes": 1,
        },
        {
            "title": "WHERE : filtrer les données",
            "content": """\
WHERE permet de filtrer les lignes.

SELECT sampleNumber
FROM Sample
WHERE id = 1000

Résultat :

S0001

WHERE correspond à un filtre Excel.
""",
            "speaker_notes": """\
Une table peut contenir des milliers ou des millions de lignes.
WHERE permet de ne conserver que celles qui nous intéressent.
C'est souvent l'expression directe d'une règle métier.
""",
            "minutes": 1,
        },
        {
            "title": "JOIN : naviguer entre les tables",
            "content": """\
JOIN permet de relier plusieurs tables.

Sample
↓ patientorderid
PatientOrder
↓ patientid
Patient

Une jointure ressemble à un RECHERCHEV ou XLOOKUP Excel.

Elle permet de retrouver les informations liées.
""",
            "speaker_notes": """\
La jointure est probablement le concept le plus important d'une base relationnelle.
Elle permet de partir d'une table et d'aller récupérer des informations dans une autre table grâce aux relations définies entre elles.
""",
            "minutes": 3,
        },
        {
            "title": "Requête complète",
            "content": """\
SELECT sampleNumber, LastName
FROM Sample
JOIN PatientOrder
  ON Sample.patientorderid = PatientOrder.id
JOIN Patient
  ON PatientOrder.patientid = Patient.id
WHERE sampleNumber = 'S0001'

Lecture :

1. Chercher dans Sample
2. Naviguer vers PatientOrder
3. Naviguer vers Patient
4. Filtrer S0001
5. Afficher sampleNumber et LastName
""",
            "speaker_notes": """\
Cette requête combine les quatre concepts fondamentaux :

FROM : où chercher
JOIN : comment naviguer entre les tables
WHERE : quelles lignes conserver
SELECT : quelles informations afficher

L'objectif n'est pas de savoir écrire du SQL mais de comprendre comment une application retrouve les données qu'elle affiche.
""",
            "minutes": 4,
        },
        {
            "title": "À retenir",
            "content": """\
SQL peut être lu comme une série de questions :

FROM
- Où sont les données ?
JOIN
- Comment atteindre les données liées ?
WHERE
- Quelles données m'intéressent ?
SELECT
- Quelles informations afficher ?
Excel :
- Table SQL ≈ Feuille Excel
- JOIN ≈ RECHERCHEV / XLOOKUP
""",
            "speaker_notes": """\
Les Product Owners n'ont pas besoin de devenir experts SQL.
Retenir simplement que les données sont réparties dans plusieurs tables et que les jointures permettent de reconstruire une vue métier complète.
""",
            "minutes": 1,
        },
        {"type": "interlude", "content": "Démonstration", "minutes": 10},
        {"type": "interlude", "content": "Exercice", "minutes": 10},
        {
            "type": "section_divider",
            "title": "Pourquoi certaines User Stories coûtent cher ?",
        },
        {
            "title": "Changement simple : modifier un texte",
            "points": [
                "ÉCRAN : Libellé changé",
                "API : Inchangée",
                "BDD : Inchangée",
                "TEST : Visuel",
            ],
            "speaker_notes": """\
Exemple : remplacer 'Créer' par 'Enregistrer la demande'.
Une modification de libellé peut être limitée au Front-End.
Il faut tout de même vérifier la localisation, les tests d'écran et le contexte d'accessibilité.
Cet exemple aide à distinguer une modification visible peu risquée d'une évolution métier.
""",
            "minutes": 1,
        },
        {
            "title": "Ajout d'un champ : un impact en chaîne",
            "points": [
                "ANGULAR : Champ Priorité",
                "API : Validation",
                "MARIADB : Nouvelle colonne",
                "TESTS : Affichage + erreur",
            ],
            "speaker_notes": """\
Ajouter le champ 'Priorité clinique' n'est pas uniquement dessiner une liste.
Angular doit afficher la valeur.
L'API doit recevoir, valider et transmettre la donnée.
MariaDB doit stocker la colonne ou la relation.
Les scénarios incluent obligatoire/optionnel, valeurs autorisées, historique et API existantes.
Le coût augmente avec la complexité des données.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/field-impact.svg",
                "alt": "Propagation d’un nouveau champ à travers interface, API et base",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Ajout d'un champ : un impact en chaîne'.
Intention : Propagation d’un nouveau champ à travers interface, API et base.
Contexte : ANGULAR : Champ Priorité; API : Validation; MARIADB : Nouvelle colonne; TESTS : Affichage + erreur.
Libellés du schéma : 'UN CHAMP TRAVERSE PLUSIEURS COUCHES' ; 'ANGULAR' ; 'champ UI' ; 'API' ; 'valide la valeur' ; 'MARIADB' ; 'colonne' ; 'TESTS · données · erreurs · affichage'.
""",
            },
        },
        {
            "title": "Modification de workflow : impacts transverses",
            "points": [
                "FRONT : Nouvel écran",
                "BACK : Règles",
                "BDD : Modèle",
                "TEST : Scénarios",
                "DOC : Manuel",
                "MIGRATION : Données",
            ],
            "speaker_notes": """\
Modifier un workflow peut changer l'ordre des étapes, les validations ou les décisions.
Chaque couche peut être concernée.
Il faut mettre à jour les tests, la documentation et une migration si des données existantes doivent être adaptées.
Exemple : rendre la priorité obligatoire pour certains types de demandes.
Le nombre de cas doit être estimé avec l'équipe.
""",
            "minutes": 3,
            "diagram": {
                "asset": "resources/diagrams/workflow-impact.svg",
                "alt": "Impacts d’un workflow sur le front, back, base, tests et "
                "documentation",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Modification de workflow : impacts transverses'.
Intention : Impacts d’un workflow sur le front, back, base, tests et documentation.
Contexte : FRONT : Nouvel écran; BACK : Règles; BDD : Modèle; TEST : Scénarios; DOC : Manuel; MIGRATION : Données.
Libellés du schéma : 'UN WORKFLOW IMPACTE TOUT LE SYSTÈME' ; 'FRONT' ; 'BACK' ; 'BDD' ; 'NOUVEAU' ; 'workflow métier' ; 'TESTS' ; 'DOC · MIGRATION'.
""",
            },
        },
        {
            "title": "Cas réel middleware : ajouter « Priorité clinique »",
            "points": [
                "ÉCRAN : Liste de priorités",
                "API : Contrôle des valeurs",
                "BDD : Stockage + historique",
                "HL7 : Mapping du champ",
                "ASTM : Compatibilité",
                "IFT : Affichage",
            ],
            "speaker_notes": """\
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
            "minutes": 4,
            "diagram": {
                "asset": "resources/diagrams/middleware-integration.svg",
                "alt": "Échanges du middleware avec Lab Composer, IFT et instruments",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Cas réel middleware : ajouter 'Priorité clinique''.
Intention : Échanges du middleware avec Lab Composer, IFT et instruments.
Contexte : ÉCRAN : Liste de priorités; API : Contrôle des valeurs; BDD : Stockage + historique; HL7 : Mapping du champ; ASTM : Compatibilité; IFT : Affichage.
Libellés du schéma : 'UNE ÉVOLUTION PEUT TRAVERSER LES INTERFACES' ; 'LAB COMPOSER' ; 'IFT' ; 'INSTRUMENT ASTM' ; 'HL7 · API REST' ; 'MIDDLEWARE' ; 'mapping · contrôle' ; 'Contrats, formats et compatibilité comptent aussi.'.
""",
            },
        },
        {"type": "section_divider", "title": "Conclusion"},
        {
            "title": "Synthèse visuelle",
            "points": [
                "ORDINATEUR : CPU • RAM • DISQUE",
                "PROGRAMME : Données • règles",
                "LANGAGES : C# • TS • SQL",
                "GIT : Collaboration",
                "WEB : Angular • API • BDD",
                "PRODUIT : Lab Composer",
            ],
            "speaker_notes": """\
Synthétiser le parcours complet.
Une demande est portée par des données stockées dans une mémoire persistante.
Des programmes exécutent les règles.
Plusieurs langages interviennent.
Git permet de construire et revoir les changements.
L'architecture web relie l'interface, le serveur et la base.
Le produit délivre la fonctionnalité au biologiste.
""",
            "minutes": 2,
            "diagram": {
                "asset": "resources/diagrams/synthesis.svg",
                "alt": "Synthèse allant des composants machine au produit Lab Composer",
                "state": "to_review",
                "prompt": """\
Diapositive : 'Synthèse visuelle'.
Intention : Synthèse allant des composants machine au produit Lab Composer.
Contexte : ORDINATEUR : CPU • RAM • DISQUE; PROGRAMME : Données • règles; LANGAGES : C# • TS • SQL; GIT : Collaboration; WEB : Angular • API • BDD; PRODUIT : Lab Composer.
Libellés du schéma : 'DE LA MACHINE AU PRODUIT' ; 'ORDINATEUR · CPU / RAM' ; 'PROGRAMME · règles' ; 'C# · TypeScript · SQL' ; 'ARCHITECTURE · API / BDD' ; 'PRODUIT · Lab Composer'.
""",
            },
        },
        {
            "title": "6 messages clés à retenir",
            "points": [
                "1 : Un logiciel est une suite d'instructions",
                "2 : Les données sont centrales",
                "3 : Une application moderne a plusieurs couches",
                "4 : Git permet le travail collaboratif",
                "5 : Une US peut toucher plusieurs couches",
                "6 : La complexité n'est pas visible",
            ],
            "speaker_notes": """\
Conclusion :
1. Un logiciel exécute des instructions.
2. Les données sont centrales dans le middleware.
3. Angular, ASP.NET Core et MariaDB ont des rôles distincts.
4. Git organise le travail collaboratif.
5. Une évolution fonctionnelle peut traverser plusieurs couches et protocoles.
6. La complexité visible à l'écran est seulement une petite partie du système.
Question finale : pour votre prochaine User Story Priorité clinique, quelles couches devriez-vous identifier dès le raffinement ?
""",
            "minutes": 2,
        },
    ],
}
