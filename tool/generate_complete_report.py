import os

def generate_tex():
    tex_content = r'''\documentclass[12pt,a4paper,oneside]{report}

%% ─────────────────────────────────────────────────────────────
%% PACKAGES ESSENTIELS & ENCODAGE
%% ─────────────────────────────────────────────────────────────
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[french]{babel}
\usepackage{geometry}
\geometry{top=2.5cm, bottom=2.5cm, left=2.5cm, right=2.5cm, headheight=15pt}

\usepackage{graphicx}
\usepackage{xcolor}
\usepackage{mdframed}
\usepackage{amsmath,amssymb}
\usepackage{listings}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{tikz}
\usetikzlibrary{shapes,arrows,positioning,fit,backgrounds,calc}
\usepackage{booktabs}
\usepackage{csquotes}
\usepackage{caption}
\usepackage{subcaption}
\usepackage{hyperref}

%% ─────────────────────────────────────────────────────────────
%% COULEURS CHARTE GRAPHIQUE MOSSY & EIDIA
%% ─────────────────────────────────────────────────────────────
\definecolor{primary}{RGB}{45, 90, 65}       % Vert Forêt Profond Mossy
\definecolor{secondary}{RGB}{24, 48, 35}     % Émeraude Sombre Institutionnel
\definecolor{accent}{RGB}{82, 168, 122}      % Vert Sage Printanier
\definecolor{highlight}{RGB}{232, 245, 238}  % Menthe Douce Fond
\definecolor{lightgray}{RGB}{247, 248, 247}  % Gris Très Clair
\definecolor{darkgray}{RGB}{60, 64, 62}      % Gris Anthracite Texte
\definecolor{codebg}{RGB}{245, 247, 250}     % Fond Blocs de Code
\definecolor{codeborder}{RGB}{218, 224, 233} % Bordure Blocs de Code
\definecolor{dartkeyword}{RGB}{120, 40, 140} % Mots-clés Dart
\definecolor{dartstring}{RGB}{46, 125, 50}   % Chaînes Dart
\definecolor{dartcomment}{RGB}{120, 120, 120}% Commentaires Dart

%% ─────────────────────────────────────────────────────────────
%% CONFIGURATION HYPERREF & LIENS
%% ─────────────────────────────────────────────────────────────
\hypersetup{
    colorlinks=true,
    linkcolor=secondary,
    citecolor=primary,
    urlcolor=primary,
    pdftitle={Rapport de Projet de Fin de Module - Mossy},
    pdfauthor={BENNANI GABSI Zineb},
    pdfsubject={Advanced Mobile Development - EIDIA / UEMF},
    pdfkeywords={Flutter, Dart, Mobile, Botanique, IA, Pl@ntNet, Gemini, Supabase}
}

%% ─────────────────────────────────────────────────────────────
%% CONFIGURATION LISTINGS (CODE SOURCE)
%% ─────────────────────────────────────────────────────────────
\lstdefinelanguage{Dart}{
  morekeywords={class, extends, with, implements, import, final, const, var,
                void, int, double, String, bool, List, Map, Set, Future, Stream,
                async, await, return, if, else, for, in, while, try, catch,
                override, required, true, false, null, enum, switch, case},
  sensitive=true,
  morecomment=[l]{//},
  morecomment=[s]{/*}{*/},
  morestring=[b]",
  morestring=[b]',
}

\lstset{
    language=Dart,
    backgroundcolor=\color{codebg},
    basicstyle=\ttfamily\footnotesize\color{darkgray},
    keywordstyle=\bfseries\color{dartkeyword},
    stringstyle=\color{dartstring},
    commentstyle=\itshape\color{dartcomment},
    frame=single,
    rulecolor=\color{codeborder},
    breaklines=true,
    breakatwhitespace=true,
    numbers=left,
    numberstyle=\tiny\color{gray},
    numbersep=8pt,
    tabsize=2,
    showstringspaces=false,
    captionpos=b,
    xleftmargin=12pt,
    xrightmargin=5pt
}

%% ─────────────────────────────────────────────────────────────
%% STYLE DES EN-TÊTES ET PIEDS DE PAGE
%% ─────────────────────────────────────────────────────────────
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\scshape\color{gray}EIDIA / UEMF -- Advanced Mobile Development}
\fancyhead[R]{\small\bfseries\color{primary}Projet Mossy}
\fancyfoot[C]{\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}

\fancypagestyle{plain}{
  \fancyhf{}
  \fancyfoot[C]{\thepage}
  \renewcommand{\headrulewidth}{0pt}
  \renewcommand{\footrulewidth}{0.4pt}
}

%% ─────────────────────────────────────────────────────────────
%% STYLE DES TITRES DE CHAPITRES
%% ─────────────────────────────────────────────────────────────
\titleformat{\chapter}[display]
  {\normalfont\Large\bfseries\color{secondary}}
  {\filleft\Huge\color{accent}\textbf{CHAPITRE \thechapter}}
  {1ex}
  {\titlerule[1.5pt]\vspace{1ex}\huge\color{primary}}
  [\vspace{1ex}\titlerule]

\titleformat{\section}
  {\normalfont\Large\bfseries\color{secondary}}{\thesection}{1em}{}

\titleformat{\subsection}
  {\normalfont\large\bfseries\color{primary}}{\thesubsection}{1em}{}

\titleformat{\subsubsection}
  {\normalfont\normalsize\bfseries\color{darkgray}}{\thesubsubsection}{1em}{}

%% ─────────────────────────────────────────────────────────────
%% DÉBUT DU DOCUMENT
%% ─────────────────────────────────────────────────────────────
\begin{document}

%% ── PAGE DE GARDE ────────────────────────────────────────────
\begin{titlepage}
\newgeometry{margin=2cm}
\pagenumbering{gobble}

%% Logos (UEMF & EIDIA)
\begin{minipage}{0.45\textwidth}
\begin{flushleft}
  \includegraphics[height=1.8cm]{uemf.png}
\end{flushleft}
\end{minipage}
\hfill
\begin{minipage}{0.45\textwidth}
\begin{flushright}
  \includegraphics[height=2.8cm]{eidia.jpg}
\end{flushright}
\end{minipage}

\vspace{0.4cm}
{\color{gray}\rule{\linewidth}{0.4pt}}
\vspace{0.3cm}

\begin{center}
  {\large\bfseries\color{secondary}
    \'{E}tablissement~: {EIDIA} (École d'Ingénierie Digitale et d'Intelligence Artificielle)}\\[0.2cm]
  
  {\large\bfseries\color{secondary}
    Fili\`ere~: {Full Stack \& Multim\'edia}}\\[0.2cm]
\end{center}

\vspace{0.2cm}
{\color{gray}\rule{\linewidth}{0.4pt}}
\vspace{0.6cm}

\begin{center}
  \begin{mdframed}[
    backgroundcolor=highlight, linecolor=primary,
    linewidth=1.8pt, roundcorner=10pt,
    innertopmargin=18pt, innerbottommargin=18pt
  ]
    \begin{center}
      {\Large\bfseries\color{secondary}
        Rapport de Projet de Fin de Module}\\[0.35cm]
      {\large\bfseries\color{primary}
        Module~: Advanced mobile development}\\[0.6cm]
      {\Huge\bfseries\color{secondary}Mossy}\\[0.35cm]
      {\large\itshape\color{darkgray}
        Compagnon Mobile d'\'Eveil Botanique et d'Exploration Active\\
        pour Enfants de 5 \`a 8 ans}
    \end{center}
  \end{mdframed}
\end{center}

\vspace{0.8cm}

\begin{center}
\begin{minipage}{0.48\textwidth}
  \begin{mdframed}[backgroundcolor=lightgray, linecolor=primary!50,
                   roundcorner=6pt, innertopmargin=10pt, innerbottommargin=10pt,
                   innerleftmargin=8pt, innerrightmargin=8pt]
    \textbf{\color{primary}R\'ealis\'e par~:}\\[0.25cm]
    Nom \& Pr\'enom~:\\[0.15cm]
    {\large\bfseries BENNANI GABSI Zineb}\\[0.15cm]
    Élève Ingénieure en 4\textsuperscript{ème} année
  \end{mdframed}
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
  \begin{mdframed}[backgroundcolor=lightgray, linecolor=secondary!50,
                   roundcorner=6pt, innertopmargin=10pt, innerbottommargin=10pt,
                   innerleftmargin=8pt, innerrightmargin=8pt]
    \textbf{\color{secondary}Encadr\'e par~:}\\[0.25cm]
    Nom \& Pr\'enom~:\\[0.15cm]
    {\large\bfseries Pr. OUANAN Mohammed}\\[0.15cm]
    Professeur à l'EIDIA / UEMF
  \end{mdframed}
\end{minipage}
\end{center}

\vfill
\begin{center}
  {\color{gray}\rule{\linewidth}{0.4pt}}\\[0.25cm]
  {\Large\bfseries\color{primary} Ann\'ee Acad\'emique}\\[0.15cm]
  {\large\bfseries 2026 -- 2027}
\end{center}

\restoregeometry
\end{titlepage}

\pagenumbering{roman}

%% ── REMERCIEMENTS ────────────────────────────────────────────
\chapter*{Remerciements}
\addcontentsline{toc}{chapter}{Remerciements}

Je tiens à exprimer ma plus vive reconnaissance et mes remerciements les plus sincères à mon professeur et encadrant, \textbf{Monsieur le Professeur OUANAN Mohammed}, pour son suivi rigoureux, ses orientations scientifiques et techniques précieuses, et sa bienveillance tout au long de la conduite de ce projet au sein du module \textit{Advanced Mobile Development}.

Mes remerciements s'adressent également à l'ensemble du corps professoral et administratif de l'\textbf{EIDIA} (\'{E}cole d'Ing\'{e}nierie Digitale et d'Intelligence Artificielle) et de l'\textbf{Universit\'{e} Euro-M\'{e}diterran\'{e}enne de F\`{e}s (UEMF)}, pour l'excellence de la formation d'ingénieur dispensée et pour l'infrastructure technologique de pointe mise à notre disposition.

Je tiens par ailleurs à remercier chaleureusement ma famille ainsi que mes camarades de la filière \textbf{Full Stack \& Multimédia} pour leur soutien indéfectible, leur émulation intellectuelle et leurs retours constructifs lors des phases de tests utilisateurs de l'application.

\vspace{1.5cm}
\begin{flushright}
  \textbf{BENNANI GABSI Zineb}\\
  \textit{Fès, Année Académique 2026--2027}
\end{flushright}

\newpage

%% ── RÉSUMÉ EN FRANÇAIS ────────────────────────────────────────
\chapter*{R\'esum\'e}
\addcontentsline{toc}{chapter}{R\'esum\'e}

À l'heure actuelle, les jeunes enfants de 5 à 8 ans passent en moyenne plus de deux heures et demie par jour devant des écrans passifs, amplifiant le phénomène de sédentarité précoce et d'éloignement de la nature. Ce projet de fin de module d'\textit{Advanced Mobile Development} propose une alternative innovante avec \textbf{Mossy}, une application mobile ludo-éducative développée sous le framework \textbf{Flutter} (Dart), conçue pour transformer le smartphone en un puissant outil d'exploration active de la biodiversité végétale locale.

Sur le plan de l'ingénierie mobile, Mossy intègre et coordonne l'ensemble des périphériques matériels et fonctionnalités natives d'un smartphone moderne : acquisition photographique via la caméra embarquée, géolocalisation GPS satellite de haute précision, retours haptiques multimodaux personnalisés, synthèse d'effets sonores dynamiques et notifications réactives. L'application repose sur une architecture logicielle moderne (\textit{Clean Architecture \& Feature-First}) articulée autour de \textbf{Riverpod} pour une gestion d'état réactive, découplée et immuable. Les données sont persistées de manière résiliente et sécurisée via un backend cloud \textbf{Supabase} (base relationnelle PostgreSQL protégée par \textit{Row Level Security}) complété par un cache local garantissant une utilisation fluide hors-ligne (\textit{offline-first}).

L'intelligence du système repose sur une double brique d'IA : l'API de vision par ordinateur \textbf{Pl@ntNet v2} (couvrant plus de 30\,000 taxons botaniques mondiaux) pour la reconnaissance instantanée des espèces, couplée au grand modèle de langage \textbf{Google Gemini 1.5 Flash} pour transformer chaque découverte en un conte féerique interactif et une anecdote scientifique simplifiée. L'engagement de l'enfant est décuplé par une mascotte vectorielle interactive animée à 60 FPS à l'aide des primitives \texttt{CustomPainter} et \texttt{Canvas} de Flutter, et par un jardin virtuel évolutif. Le système intègre un algorithme d'identification prévenant les doublons botaniques par utilisateur, une formule déterministe et idempotente de calcul de niveau/XP, ainsi qu'une internationalisation intégrale (Français et Anglais).

\vspace{0.8cm}
\noindent\textbf{Mots-cl\'es~:} Flutter, Dart, Développement Mobile Avancé, Botanique, Intelligence Artificielle, Pl@ntNet, Google Gemini, Supabase, CustomPainter, Gamification, Riverpod, Ergonomie Infantile.

\newpage

%% ── ENGLISH ABSTRACT ─────────────────────────────────────────
\begin{otherlanguage}{english}
\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract}

In today's digital era, children aged 5 to 8 spend an average of over two and a half hours daily in front of passive screens, contributing to childhood sedentary behavior and a growing disconnection from the natural world. This capstone engineering project for the \textit{Advanced Mobile Development} module addresses this societal and educational challenge through \textbf{Mossy}, an edutainment mobile companion engineered with \textbf{Flutter} (Dart), designed to transform the smartphone into a catalyst for active outdoor botanical exploration.

From an engineering perspective, Mossy coordinates key native smartphone hardware components and system capabilities: camera image capture, high-precision GPS geolocation, multi-tier haptic feedback, dynamic background audio, and reactive local alerts. The application follows a scalable \textit{Clean Architecture (Feature-First)} utilizing \textbf{Riverpod} for reactive, immutable state management. User data and botanical logs are securely persisted using a \textbf{Supabase} cloud backend (PostgreSQL with Row Level Security) paired with local storage caching to provide seamless offline-first capabilities.

The core intelligence combines a dual AI pipeline: the specialized \textbf{Pl@ntNet v2} computer vision API (classifying over 30,000 plant species) for instant botanical identification, coupled with \textbf{Google Gemini 1.5 Flash} LLM to dynamically generate pedagogical fairy tales and bite-sized nature anecdotes suited for young explorers. Emotional engagement is driven by a custom 60 FPS vector mascot rendered with Flutter's \texttt{CustomPainter} and \texttt{Canvas} primitives, and an evolving virtual garden that blossoms as children explore the outdoors. Strict duplicate detection algorithms per user, idempotent level/XP progression formulas, and full bilingual localization (French and English) ensure an engaging, polished experience.

\vspace{0.8cm}
\noindent\textbf{Keywords~:} Flutter, Dart, Advanced Mobile Development, Botany, Artificial Intelligence, Pl@ntNet API, Google Gemini, Supabase, CustomPainter, Gamification, Riverpod, Kid-friendly UX.
\end{otherlanguage}

\newpage

%% ── TABLES DES MATIÈRES, FIGURES & TABLEAUX ──────────────────
\tableofcontents
\newpage

\listoffigures
\addcontentsline{toc}{chapter}{Liste des figures}
\vspace{0.8cm}
\listoftables
\addcontentsline{toc}{chapter}{Liste des tableaux}
\newpage

\pagenumbering{arabic}

%% ═════════════════════════════════════════════════════════════
%% INTRODUCTION GÉNÉRALE
%% ═════════════════════════════════════════════════════════════
\chapter*{Introduction G\'en\'erale}
\addcontentsline{toc}{chapter}{Introduction G\'en\'erale}

Le développement d'applications mobiles a connu une mutation radicale au cours des dernières années. Autrefois cantonnées à l'affichage de flux d'informations statiques ou à des interactions simplistes, les applications modernes exploitent désormais une synergie complexe entre capteurs physiques embarqués, processeurs graphiques vectoriels à haute fréquence et micro-services d'intelligence artificielle distribués dans le cloud.

Dans le cadre du module \textbf{Advanced Mobile Development} enseigné au sein de la filière \textbf{Full Stack \& Multimédia} de l'\textbf{EIDIA} (École d'Ingénierie Digitale et d'Intelligence Artificielle -- UEMF), ce projet de fin de module concrétise la conception, l'implémentation et le déploiement d'une application mobile native de bout en bout. Intitulée \textbf{Mossy}, cette application s'attaque à une problématique sociétale contemporaine : l'usage passif et souvent excessif des écrans chez les jeunes enfants de 5 à 8 ans. 

Plutôt que d'adopter une posture prohibitive stérile, le projet Mossy prend le parti de réenchanter le smartphone en le convertissant en un compagnon d'exploration naturaliste. En pointant la caméra vers une plante lors d'une promenade familiale, l'enfant déclenche une chaîne de traitement logicielle sophistiquée qui identifie l'espèce végétale, géolocalise la trouvaille, enrichit un herbier numérique et donne vie à un conte narratif généré dynamiquement par un modèle de langage (LLM).

Ce rapport technique retrace l'ensemble de la démarche d'ingénierie adoptée. Le chapitre 1 pose le contexte scientifique, l'état de l'art et les objectifs du projet. Le chapitre 2 explicite la méthodologie, de l'analyse des besoins à la conception logicielle et au modèle de domaine. Le chapitre 3 détaille la réalisation concrète, les algorithmes clés, l'architecture du code et la stratégie de déploiement multiplateforme. Enfin, la conclusion ouvre sur les perspectives d'évolution futures, et l'annexe présente la galerie complète des interfaces utilisateur de l'application.

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 1 : PROBLÉMATIQUE ET CONTEXTE
%% ═════════════════════════════════════════════════════════════
\chapter{Probl\'ematique et Contexte}

\section{\'Etat de l'art et Revue de Litt\'erature}

\subsection{Technologies logicielles utilis\'ees}
Le paysage du développement d'applications mobiles se divise historiquement en trois grandes approches : le développement natif dédié (Swift sous iOS, Kotlin sous Android), les solutions hybrides web encapsulées (Apache Cordova, Ionic) et les frameworks multiplateformes modernes à compilation native (Flutter, React Native).

\begin{table}[h!]
\centering
\small
\begin{tabular}{p{3.2cm}p{3.8cm}p{3.8cm}p{3.5cm}}
\toprule
\textbf{Critère} & \textbf{Natif (Swift/Kotlin)} & \textbf{React Native (JS)} & \textbf{Flutter (Dart)} \\
\midrule
\textbf{Base de code} & Deux bases distinctes & Unique (partagée) & Unique (partagée) \\
\textbf{Compilation} & Machine native & Pont JS / runtime & AOT natif ARM64 \\
\textbf{Moteur de rendu} & Composants OEM OS & Composants OEM via pont & Moteur dédié (Impeller) \\
\textbf{FPS vectoriel} & 60--120 FPS & 30--60 FPS (pont lourd) & 60--120 FPS constant \\
\textbf{Productivité} & Moyenne (duplication) & Élevée & Très élevée (Hot Reload) \\
\bottomrule
\end{tabular}
\caption{Comparatif technique des approches de développement mobile}
\label{tab:mobile_tech_comparison}
\end{table}

Pour le projet Mossy, le framework \textbf{Flutter} couplé au langage \textbf{Dart} s'est imposé. Contrairement à React Native dont les communications entre l'interface utilisateur et la logique métier transitent par un pont asynchrone JavaScript (source de micro-saccades ou \textit{jank}), Flutter compile le code Dart directement en instructions machines natives (\textit{Ahead-Of-Time}). Grâce à son moteur graphique propre (\textit{Impeller}), Flutter contrôle chaque pixel de l'écran, autorisant un rendu graphique vectoriel procédural à 60 FPS indispensable pour notre mascotte vivante.

\subsection{Outils et m\'ethodologies}
L'architecture logicielle de Mossy mobilise un écosystème d'outils modernes :
\begin{itemize}
    \item \textbf{Riverpod 2.x :} Gestionnaire d'état réactif et conteneur d'injection de dépendances pour Dart. Il garantit la sûreté du typage dès la compilation, évite les dépendances rigides au \texttt{BuildContext} de l'arborescence des widgets, et propose une manipulation élégante des flux asynchrones via la structure d'état \texttt{AsyncValue}.
    \item \textbf{Supabase (Backend as a Service) :} Alternative open-source robuste à Google Firebase. Supabase fournit un moteur de base de données relationnelle PostgreSQL, une couche d'authentification native et des règles de sécurité au niveau de la ligne (\textit{Row Level Security} - RLS) assurant un partitionnement étanche des données par utilisateur.
    \item \textbf{API Pl@ntNet REST v2 :} Moteur d'inférence de vision par ordinateur développé par le consortium Inria/CIRAD, entraîné sur des réseaux de neurones profonds (ResNet et Vision Transformers) spécialisés dans la flore mondiale.
    \item \textbf{Google Gemini 1.5 Flash :} Modèle de langage génératif multimodal à faible latence, piloté via un \textit{System Prompt} rigoureux pour adapter son registre de langue aux jeunes enfants.
\end{itemize}

\subsection{Travaux similaires}
L'analyse de l'écosystème applicatif existant met en lumière plusieurs solutions notables mais inadaptées au public cible des 5--8 ans :
\begin{enumerate}
    \item \textbf{Seek by iNaturalist :} Référence dans le domaine de la science citoyenne, Seek permet de scanner des organismes vivants. Cependant, son interface est dense, austère, et ses fiches encyclopédiques requièrent un niveau de lecture avancé (cycle 3 / collège).
    \item \textbf{PictureThis :} Application d'identification végétale grand public très performante, mais pénalisée par un modèle économique agressif (abonnements récurrents onéreux, fenêtres contextuelles intempestives) rendant son usage dangereux entre les mains d'un enfant sans surveillance parentale.
    \item \textbf{Pokémon GO :} Précurseur de la gamification en plein air par géolocalisation. Si le jeu incite au déplacement physique, il repose sur un univers entièrement virtuel et favorise une surconsommation d'écran plutôt qu'une observation attentive de la flore réelle.
\end{enumerate}

Le positionnement de \textbf{Mossy} se distingue par son approche « \textit{Cozy Game} » : absence totale de monétisation, interface graphique épurée et bienveillante, contes poétiques oraux ou courts, mascotte interactive peinte sur canvas et valorisation de la nature réelle.

\section{Probl\'ematique et Objectifs du Projet}

\subsection{Probl\'ematique identifi\'ee}
L'omniprésence des plateformes de vidéo à la demande et des réseaux sociaux a engendré chez les 5--8 ans ce que le sociologue Richard Louv a théorisé sous le nom de \textit{« Nature-Deficit Disorder »} (trouble du déficit de nature). L'enfant perd le réflexe de regarder, toucher et comprendre la végétation locale.

Du point de vue de l'ingénierie logicielle mobile, la problématique centrale se formule ainsi :
\begin{quote}
\itshape
« Comment orchestrer l'ensemble des capteurs matériels natifs d'un smartphone (caméra, GPS, audio, moteur haptique) au sein d'une architecture logicielle réactive et résiliente, afin de convertir un écran passif en un instrument ludique et pédagogique d'exploration botanique adapté aux capacités cognitives des jeunes enfants ? »
\end{quote}

\subsection{Objectifs sp\'ecifiques}
Afin de répondre à cette problématique, le projet Mossy s'est assigné quatre objectifs opérationnels majeurs :
\begin{itemize}
    \item \textbf{Objectif 1 (Ergonomie \& Accessibilité) :} Concevoir une interface utilisateur responsive, exempte de surcharge cognitive, dotée d'éléments tactiles généreux ($\ge 56$\,pt) et d'un triple retour sensoriel systématique (visuel, sonore, haptique).
    \item \textbf{Objectif 2 (Chaîne de Traitement IA \& Résilience) :} Implémenter un pipeline asynchrone combinant vision par ordinateur (Pl@ntNet) et génération textuelle (Gemini), avec détection automatique des doublons par profil utilisateur et tolérance aux pannes réseau (mode hors-ligne).
    \item \textbf{Objectif 3 (Rendu Graphique Vectoriel Dédié) :} Développer un moteur procédural propriétaire à 60 FPS basé sur \texttt{CustomPainter} pour animer la mascotte Mossy et son jardin sans surcharger la mémoire vive de l'appareil.
    \item \textbf{Objectif 4 (Déploiement Multiplateforme) :} Configurer et valider la génération des binaires de production pour iOS (archive signée `.ipa`) et Android (paquet `.apk`), intégrant les autorisations matérielles requises.
\end{itemize}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 2 : MÉTHODOLOGIE
%% ═════════════════════════════════════════════════════════════
\chapter{M\'ethodologie}

\section{Analyse des Besoins}

\subsection{Acteurs du syst\`eme}
L'identification rigoureuse des acteurs intervenant dans l'écosystème Mossy permet de circonscrire les responsabilités du système :
\begin{itemize}
    \item \textbf{Le Jeune Explorateur (Acteur Principal) :} Enfant âgé de 5 à 8 ans. Il manipule l'application pour prendre des photos de plantes, caresser sa mascotte, visualiser son jardin et consulter sa carte des trésors.
    \item \textbf{L'Accompagnateur / Parent (Acteur Secondaire) :} Adulte qui supervise l'installation, gère la connexion au compte et accompagne l'enfant lors des sorties en plein air.
    \item \textbf{Le Service Botanique Pl@ntNet (Acteur Système Distant) :} API externe qui reçoit la photographie transmise et renvoie l'analyse taxonomique probabiliste.
    \item \textbf{Le Moteur Narratif Google Gemini (Acteur Système Distant) :} LLM qui synthétise le nom de la plante et sa rareté pour produire un conte adapté.
    \item \textbf{Le Backend Cloud Supabase (Acteur Système Distant) :} Infrastructure gérant l'authentification sécurisée, la persistance PostgreSQL et le stockage d'images.
\end{itemize}

\subsection{Cas d'utilisation principaux}
Les fonctionnalités du système sont découpées en cas d'utilisation élémentaires :
\begin{itemize}
    \item \textbf{UC1 : Identifier une Plante (Photo) :} Prise de vue par l'enfant, analyse Pl@ntNet, vérification de doublon, localisation GPS et génération du conte.
    \item \textbf{UC2 : Cultiver le Jardin \& Mascotte :} Soigner la mascotte par interactions tactiles directes et faire grandir le sanctuaire virtuel grâce aux points d'expérience (XP) acquis.
    \item \textbf{UC3 : Explorer la Carte GPS :} Consulter la carte interactive OpenStreetMap pour visualiser l'historique des découvertes réparties sur le terrain.
    \item \textbf{UC4 : Relever les Quêtes Quotidiennes :} Accomplir des défis botaniques stimulants (ex. : \textit{« Trouve une plante à fleurs jaunes »}) pour remporter des badges d'explorateur.
    \item \textbf{UC5 : S'authentifier \& Changer de Langue :} Gestion de la session utilisateur et sélection de la langue de l'application (Français ou Anglais).
\end{itemize}

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.88, every node/.style={transform shape},
    actor/.style={draw, thick, circle, minimum size=0.8cm, fill=highlight, text width=2.2cm, align=center},
    usecase/.style={draw, thick, ellipse, minimum height=1.1cm, minimum width=3.2cm, fill=lightgray, text width=2.8cm, align=center, font=\small},
    service/.style={draw, thick, rectangle, rounded corners=4pt, fill=primary!15, text width=2.8cm, align=center, font=\small, minimum height=1.2cm},
    system/.style={draw=primary, thick, dashed, rectangle, rounded corners=8pt, inner sep=15pt}
]

\node[actor] (enfant) at (-5.5, 0) {\textbf{Jeune Explorateur}\\\small(Enfant)};

\node[usecase] (uc1) at (0, 2.5) {UC1 : Identifier une plante (Photo)};
\node[usecase] (doublon) at (4.5, 2.5) {Vérifier doublon \& Position GPS};
\node[usecase] (conte) at (4.5, 0.8) {Générer conte \& Rareté (IA)};
\node[usecase] (uc2) at (0, 0.8) {UC2 : Cultiver jardin \& mascotte};
\node[usecase] (uc3) at (0, -1.0) {UC3 : Explorer la carte GPS};
\node[usecase] (uc45) at (0, -2.8) {UC4--5 : Quêtes \& Langue};
\node[usecase, fill=secondary!20] (auth) at (4.5, -1.8) {S'authentifier (Compte)};

\begin{scope}[on background layer]
  \node[system, fit=(uc1) (doublon) (conte) (uc2) (uc3) (uc45) (auth), label={[primary, font=\bfseries]above:SYSTÈME MOSSY (Application Mobile Flutter)}] (sysbox) {};
\end{scope}

\node[service] (plantnet) at (9.5, 2.5) {\textbf{API Pl@ntNet}\\Vision Botanique\\(30\,000 espèces)};
\node[service] (gemini) at (9.5, 0.8) {\textbf{Google Gemini}\\Contes \& anecdotes pour enfants};

\draw[thick] (enfant) -- (uc1);
\draw[thick] (enfant) -- (uc2);
\draw[thick] (enfant) -- (uc3);
\draw[thick] (enfant) -- (uc45);

\draw[dashed, ->, thick] (uc1) -- node[above, font=\scriptsize] {\guillemotleft include\guillemotright} (doublon);
\draw[dashed, ->, thick] (doublon) -- node[right, font=\scriptsize] {\guillemotleft include\guillemotright} (conte);

\draw[dashed, ->, thick] (uc1) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc2) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc3) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc45) -- node[below, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);

\draw[<->, thick, color=primary] (uc1) -- (plantnet);
\draw[<->, thick, color=primary] (conte) -- (gemini);

\end{tikzpicture}
\caption{Diagramme de cas d'utilisation avec dépendances d'inclusion vers l'authentification}
\label{fig:usecase_detail}
\end{figure}

\section{Conception}

\subsection{Architecture en couches}
Pour assurer une stricte séparation des préoccupations et garantir une maintenance aisée, le projet respecte les principes de la \textbf{Clean Architecture} organisée selon une approche modulaire \textbf{Feature-First}.

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    layer/.style={draw=primary, thick, rectangle, rounded corners=6pt, fill=lightgray, text width=11.5cm, inner sep=8pt, font=\small},
    arrow/.style={->, >=stealth, very thick, color=secondary}
]

\node[layer, fill=highlight] (pres) at (0, 4) {
    \textbf{\color{secondary}1. Couche Présentation (UI \& Widgets)} :\\
    Vues Flutter composables, écrans (\texttt{ExploreScreen}, \texttt{GardenScreen}), widgets graphiques peints sur canvas (\texttt{MascotPainter}), contrôleurs d'animation et capture d'événements tactiles.
};

\node[layer, fill=primary!10] (app) at (0, 2) {
    \textbf{\color{secondary}2. Couche Application (Riverpod Providers)} :\\
    Gestionnaires d'état réactifs (\texttt{DiscoveryNotifier}, \texttt{GardenNotifier}), coordination des cas d'utilisation métier, orchestration asynchrone (\texttt{AsyncValue}).
};

\node[layer, fill=accent!15] (domain) at (0, 0) {
    \textbf{\color{secondary}3. Couche Domaine (Modèles Purs \& Logique Métier)} :\\
    Entités immuables (\texttt{Discovery}, \texttt{UserProfile}, \texttt{GardenState}), énumération de rareté, algorithmes déterministes de calcul de niveau et de dédoublonnage.
};

\node[layer, fill=gray!15] (infra) at (0, -2) {
    \textbf{\color{secondary}4. Couche Données \& Infrastructure (Repositories \& Services)} :\\
    Clients HTTP Pl@ntNet et Gemini, SDK Supabase PostgREST, cache persistant local (SharedPreferences / SQLite), capteurs matériels GPS et Caméra.
};

\draw[arrow] (pres) -- (app);
\draw[arrow] (app) -- (domain);
\draw[arrow] (domain) -- (infra);

\end{tikzpicture}
\caption{Architecture logicielle en couches étanches de Mossy}
\label{fig:arch_layers}
\end{figure}

\subsection{Analyse des acteurs et cas d'utilisation}
La traçabilité entre les besoins fonctionnels et les modules d'exécution est matérialisée par des contrats d'interfaces stricts (Repositories). Tout accès aux données utilisateur exige la présence d'un identifiant cryptographique valide issu du service \texttt{AuthService}.

\subsection{Mod\`ele de domaine}
Le cœur métier de Mossy s'exprime à travers des entités immuables fortement typées, assurant l'intégrité des calculs d'expérience et des attributs botaniques :

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.9, every node/.style={transform shape},
    classbox/.style={draw=secondary, thick, rectangle, rounded corners=3pt, fill=white, text width=5.2cm, font=\small, inner sep=6pt}
]

\node[classbox] (user) at (0, 0) {
  \textbf{\color{secondary}UserProfile}\\[2pt]
  \hrule\vspace{3pt}
  + String id\\
  + String displayName\\
  + String email\\
  + int level\\
  + int points\\
  + int totalDiscoveries\\[2pt]
  \hrule\vspace{3pt}
  + addPoints(int pts) : void\\
  + recalculateLevel() : int
};

\node[classbox] (discovery) at (7.5, 0) {
  \textbf{\color{secondary}Discovery}\\[2pt]
  \hrule\vspace{3pt}
  + String id\\
  + String plantName\\
  + String scientificName\\
  + DiscoveryRarity rarity\\
  + String story\\
  + double latitude\\
  + double longitude\\[2pt]
  \hrule\vspace{3pt}
  + isDuplicateOf(String scName) : bool
};

\node[classbox] (garden) at (0, -4.5) {
  \textbf{\color{secondary}GardenState}\\[2pt]
  \hrule\vspace{3pt}
  + String userId\\
  + int gardenLevel\\
  + double happiness\\
  + List$<$String$>$ unlockedItemIds\\[2pt]
  \hrule\vspace{3pt}
  + petMascot() : void\\
  + unlockItem(String id) : void
};

\node[classbox, text width=4.2cm] (rarity) at (7.5, -4.5) {
  \textbf{\color{secondary}\guillemotleft enumeration\guillemotright~DiscoveryRarity}\\[2pt]
  \hrule\vspace{3pt}
  COMMON \quad (\textit{Multiplicateur x1.0})\\
  RARE \quad\quad (\textit{Multiplicateur x1.5})\\
  LEGENDARY (\textit{Multiplicateur x2.0})
};

\draw[thick] (user) -- node[above, font=\small] {1} node[below, font=\scriptsize] {enregistre $>$} (discovery) node[above, font=\small] {0..*};
\draw[thick] (user) -- node[right, font=\small] {1} node[left, font=\scriptsize] {entretient $v$} (garden) node[right, font=\small] {1};
\draw[thick] (discovery) -- node[right, font=\small] {0..*} node[left, font=\scriptsize] {possède $v$} (rarity) node[right, font=\small] {1};

\end{tikzpicture}
\caption{Diagramme de classes du domaine fonctionnel de Mossy}
\label{fig:domain_class_model}
\end{figure}

\subsection{Flux complet d'explorer une plante}
Le processus d'exploration botanique mobilise l'ensemble de la pile technologique dans un flux asynchrone rigoureusement orchestré (figure~\ref{fig:seq_flow_full}) :

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.82, every node/.style={transform shape},
    lifeline/.style={dashed, draw=gray},
    actorbox/.style={draw=secondary, thick, fill=highlight, minimum height=0.7cm, minimum width=1.8cm, font=\footnotesize\bfseries, align=center},
    msg/.style={->, >=stealth, thick},
    reply/.style={<-, >=stealth, dashed, thick}
]

\node[actorbox] (A) at (0,0) {Enfant};
\node[actorbox] (B) at (2.4,0) {ExploreScreen};
\node[actorbox] (C) at (5.2,0) {DiscoveryService};
\node[actorbox] (D) at (8.0,0) {Pl@ntNet API};
\node[actorbox] (E) at (10.8,0) {Gemini AI};
\node[actorbox] (F) at (13.6,0) {Supabase/DB};

\draw[lifeline] (A) -- (0,-9.5);
\draw[lifeline] (B) -- (2.4,-9.5);
\draw[lifeline] (C) -- (5.2,-9.5);
\draw[lifeline] (D) -- (8.0,-9.5);
\draw[lifeline] (E) -- (10.8,-9.5);
\draw[lifeline] (F) -- (13.6,-9.5);

\draw[msg] (0,-1.0) -- node[above, font=\scriptsize] {1. Photo de plante} (2.4,-1.0);
\draw[msg] (2.4,-1.6) -- node[above, font=\scriptsize] {2. identifierPlante(image)} (5.2,-1.6);

\draw[msg] (5.2,-2.3) -- node[above, font=\scriptsize] {3. POST /identify (image)} (8.0,-2.3);
\draw[reply] (5.2,-3.0) -- node[above, font=\scriptsize] {4. Espèce identifiée (94\%)} (8.0,-3.0);

\draw[msg] (5.2,-3.7) -- node[above, font=\scriptsize] {5. verifierDoublon(userId, nom)} (13.6,-3.7);
\draw[reply] (5.2,-4.4) -- node[above, font=\scriptsize] {6. Aucun doublon trouvé} (13.6,-4.4);

\draw[msg] (5.2,-5.1) -- node[above, font=\scriptsize] {7. generateStory(espèce, rareté)} (10.8,-5.1);
\draw[reply] (5.2,-5.8) -- node[above, font=\scriptsize] {8. Conte poétique \& anecdote} (10.8,-5.8);

\draw[msg] (5.2,-6.5) -- node[above, font=\scriptsize] {9. saveDiscovery(photo, GPS, conte)} (13.6,-6.5);
\draw[reply] (5.2,-7.2) -- node[above, font=\scriptsize] {10. Confirmation + points XP} (13.6,-7.2);

\draw[reply] (2.4,-7.9) -- node[above, font=\scriptsize] {11. decouverteValidee(XP, fiche)} (5.2,-7.9);
\draw[reply] (0,-8.6) -- node[above, font=\scriptsize] {12. Fiche plante, Son fanfare \& Feux d'artifice !} (2.4,-8.6);

\end{tikzpicture}
\caption{Diagramme de séquence complet du flux d'exploration et d'identification}
\label{fig:seq_flow_full}
\end{figure}

\section{D\'eveloppement}

\subsection{Gestion du versionnement}
Le cycle de développement a suivi les règles d'or du travail d'équipe et de la traçabilité logicielle avec l'outil \textbf{Git} :
\begin{itemize}
    \item \textbf{Modèle de branches structuré :} La branche principale \texttt{main} conserve le code prêt pour la production ; des branches de fonctionnalités isolées (\texttt{feature/duplicate-detection}, \texttt{feature/mascot-canvas}) ont accueilli les développements spécifiques avant fusion.
    \item \textbf{Convention de commits (\textit{Conventional Commits}) :} Adoption de préfixes sémantiques normalisés (\texttt{feat:}, \texttt{fix:}, \texttt{refactor:}, \texttt{test:}) facilitant l'historique et la maintenance.
\end{itemize}

\subsection{Patrons de conception appliqu\'es}
Pour résoudre avec élégance les défis d'ingénierie logicielle rencontrés, plusieurs patrons de conception (\textit{Design Patterns}) reconnus ont été appliqués :
\begin{enumerate}
    \item \textbf{Repository Pattern :} Les interfaces \texttt{DiscoveryRepository} et \texttt{UserRepository} masquent la provenance effective des données (requête réseau Supabase vs lecture du cache SQLite local), permettant de substituer aisément des mocks lors des tests automatisés.
    \item \textbf{StateNotifier / Observer Pattern :} Grâce à Riverpod, les vues Flutter s'abonnent aux flux d'états immuables. Tout changement de valeur notifie sélectivement les seuls widgets impactés, minimisant les reconstructions d'arborescence (\textit{rebuilds}).
    \item \textbf{Factory Pattern :} Chaque modèle de données intègre un constructeur factory nommé (\texttt{Discovery.fromJson}), garantissant une désérialisation sécurisée et immunisée contre les valeurs nulles imprévues des payloads JSON.
\end{enumerate}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 3 : RÉALISATION DU PROJET
%% ═════════════════════════════════════════════════════════════
\chapter{R\'ealisation du Projet}

\section{Structure du Projet}
L'organisation de l'arborescence du code source traduit fidèlement l'approche modulaire \textit{Feature-First} préconisée dans l'écosystème professionnel Flutter :

\begin{lstlisting}[language=bash, caption={Arborescence modulaire du code source de Mossy}]
lib/
|-- core/
|   |-- constants/          # Constantes globales, dimensions et timings
|   |-- network/            # Gestionnaire HTTP avec intercepteur de tokens
|   \-- theme/              # Palette 'Cozy Nature' (app_theme.dart)
|-- features/
|   |-- adventures/         # Quetes quotidiennes et defis (AdventuresScreen)
|   |-- collection/         # Herbier numerique des decouvertes de l'enfant
|   |-- explore/            # Moteur de prise de vue et identification IA
|   |-- garden/             # Sanctuaire virtuel et jardin interactif
|   |-- home/               # Tableau de bord principal et statut de la mascotte
|   |-- map/                # Carte interactive geolocalisee (flutter_map)
|   |-- onboarding/         # Parcours d'accueil et tutoriel initial
|   |-- profile/            # Profil de l'enfant, calcul d'XP et badges
|   \-- settings/           # Parametres de langue, haptique et audio
|-- l10n/                   # Fichiers de localisation ARB (app_fr.arb, app_en.arb)
|-- services/               # Services tiers (Supabase, PlantNet, Gemini, Audio, GPS)
\-- shared/
    |-- models/             # Entites pures immuables (Discovery, UserProfile)
    |-- providers/          # Notifiers et etats globaux Riverpod
    \-- widgets/mascot/     # Moteur de rendu vectoriel (MascotPainter)
\end{lstlisting}

\section{Fonctionnalit\'es Impl\'ement\'ees}

\subsection{Identification Botanique et Contr\^ole des Doublons}
Lorsqu'une plante est photographiée, l'API Pl@ntNet renvoie la classification botanique. L'application exécute alors un contrôle préventif afin de garantir l'unicité des entrées dans l'herbier personnel de l'enfant.

\begin{lstlisting}[caption={Algorithme de normalisation et détection des doublons}]
bool isPlantAlreadyDiscovered(String scientificName, List<Discovery> userDiscoveries) {
  final normalizedTarget = scientificName.trim().toLowerCase();
  return userDiscoveries.any((discovery) =>
      discovery.scientificName.trim().toLowerCase() == normalizedTarget);
}
\end{lstlisting}

Si un doublon est détecté, l'enfant n'est pas sanctionné mais gratifié d'un message bienveillant (\textit{« Oh ! Tu as déjà découvert cette plante ! Veux-tu revoir sa fiche ? »}) sans déclencher le calcul indu de nouveaux points d'expérience.

\subsection{Contes Po\'etiques et Vulgarisation IA (Gemini)}
L'intégration de Google Gemini 1.5 Flash s'appuie sur un gabarit d'instructions strict contraignant le modèle à renvoyer un format JSON propre :
\begin{itemize}
    \item Une histoire féerique de 3 à 4 phrases rythmées.
    \item Une anecdote scientifique amusante (\textit{Fun Fact}) vulgarisée.
    \item L'assignation d'une catégorie de rareté cohérente (\textit{Commune}, \textit{Rare}, \textit{Légendaire}).
\end{itemize}

\subsection{Mascotte Vectorielle Vivante sur \texttt{CustomPainter}}
Pour insuffler la vie à Mossy sans consommer de textures mémoire disproportionnées, l'application exploite directement l'API de dessin vectoriel bas niveau de Flutter :

\begin{lstlisting}[caption={Extrait de l'implémentation de la mascotte vectorielle (\texttt{MascotPainter})}]
class MascotPainter extends CustomPainter {
  final double breathOffset;
  final double blinkRatio;
  final MascotMood mood;

  MascotPainter({
    required this.breathOffset,
    required this.blinkRatio,
    required this.mood,
  });

  @override
  void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2 + breathOffset);
    final bodyPaint = Paint()
      ..color = const Color(0xFF4A7C59)
      ..style = PaintingStyle.fill;

    // Corps mousseux de la mascotte
    canvas.drawCircle(center, size.width * 0.42, bodyPaint);

    // Yeux expressifs avec gestion organique du clignement
    final eyePaint = Paint()..color = const Color(0xFF1B3022);
    final eyeHeight = 12.0 * (1.0 - blinkRatio);
    canvas.drawOval(
      Rect.fromCenter(center: center.translate(-18, -6), width: 10, height: eyeHeight),
      eyePaint,
    );
    canvas.drawOval(
      Rect.fromCenter(center: center.translate(18, -6), width: 10, height: eyeHeight),
      eyePaint,
    );
  }

  @override
  bool shouldRepaint(covariant MascotPainter oldDelegate) =>
      oldDelegate.breathOffset != breathOffset ||
      oldDelegate.blinkRatio != blinkRatio ||
      oldDelegate.mood != mood;
}
\end{lstlisting}

\subsection{Recalcul Idempotent des Niveaux et R\'esilience}
Pour éliminer les anomalies de régression de niveau constatées lors des déconnexions ou des changements de fuseau horaire, la formule de niveau est désormais strictement idempotente et déterministe :
\begin{equation}
  \text{Niveau}(XP) = 1 + \left\lfloor \frac{XP}{100} \right\rfloor
\end{equation}
Tout profil recalculé garantit que l'enfant conserve l'intégralité de ses décorations de jardin et badges acquis.

\section{D\'eploiement}
Le déploiement multiplateforme de Mossy a nécessité la configuration rigoureuse des deux écosystèmes mobiles majeurs :

\subsection{Configuration et Packaging iOS (Xcode / IPA)}
\begin{itemize}
    \item Configuration de l'identifiant d'application (\textit{Bundle Identifier}) et du profil de signature de code dans Xcode.
    \item Déclaration explicite et motivée des clés de confidentialité dans le fichier \texttt{Info.plist} :
      \begin{itemize}
        \item \texttt{NSCameraUsageDescription} : \textit{« Mossy utilise ton appareil photo pour que tu puisses photographier les feuilles et fleurs de la nature. »}
        \item \texttt{NSLocationWhenInUseUsageDescription} : \textit{« Mossy a besoin de savoir où tu es pour placer tes trouvailles sur ta carte des explorateurs. »}
      \end{itemize}
    \item Compilation de l'archive de release non signée transformée en paquet installable \texttt{mossy-release.ipa}.
\end{itemize}

\subsection{Configuration et Compilation Android (Gradle / APK)}
\begin{itemize}
    \item Déclaration des permissions \texttt{CAMERA}, \texttt{ACCESS\_FINE\_LOCATION} et \texttt{VIBRATE} dans \texttt{AndroidManifest.xml}.
    \item Remplacement complet des icônes par défaut par les déclinaisons vectorielles adaptatives de la mascotte Mossy dans l'ensemble des répertoires de densité (\texttt{mipmap-mdpi} à \texttt{mipmap-xxxhdpi}).
    \item Génération du paquetage exécutable \texttt{app-release.apk} via la commande \texttt{flutter build apk --release}.
\end{itemize}

\begin{figure}[h!]
\centering
\includegraphics[width=0.32\textwidth]{app_icon.png}
\caption{Icône officielle de l'application Mossy déployée sur iOS et Android}
\label{fig:app_icon_release}
\end{figure}

\subsection{Int\'egration Continue (CI/CD)}
Un pipeline automatisé sous \textbf{GitHub Actions} (\texttt{build\_artifacts.yml}) orchestre l'analyse statique (\texttt{flutter analyze}), l'exécution de la suite de tests unitaires (\texttt{flutter test}) et la compilation concurrente des artefacts de release sur des exécuteurs distants Ubuntu et macOS.

\newpage

%% ═════════════════════════════════════════════════════════════
%% CONCLUSION ET PERSPECTIVES
%% ═════════════════════════════════════════════════════════════
\chapter*{Conclusion et Perspectives}
\addcontentsline{toc}{chapter}{Conclusion et Perspectives}

Le projet de fin de module \textbf{Mossy} a permis de concevoir, développer et valider une application mobile complète, performante et adaptée à la psychologie des jeunes enfants de 5 à 8 ans. En associant la puissance de calcul graphique vectoriel du framework Flutter à une double couche d'intelligence artificielle et à un backend cloud sécurisé, le projet démontre qu'un smartphone peut cesser d'être un vecteur d'isolement passif pour devenir un formidable instrument d'éveil au vivant.

Sur le plan académique et technique, ce projet a été l'occasion d'éprouver en profondeur les compétences acquises dans le module \textit{Advanced Mobile Development} :
\begin{itemize}
    \item La maîtrise du paradigme réactif et immuable de Dart avec Riverpod.
    \item L'orchestration synchrone de capteurs matériels natifs (caméra, puce GPS, puces haptiques et sous-systèmes audio).
    \item L'optimisation des performances graphiques bas niveau à 60 images par seconde via \texttt{CustomPainter}.
    \item La mise en œuvre de politiques de sécurité d'accès au niveau des données avec Supabase RLS.
\end{itemize}

Plusieurs perspectives d'évolution s'ouvrent pour les versions futures de Mossy :
\begin{enumerate}
    \item \textbf{Inférence d'IA On-Device avec TensorFlow Lite :} Embarquer un modèle de vision par ordinateur compressé directement dans l'application mobile pour permettre l'identification instantanée des plantes en forêt dense en l'absence totale de réseau cellulaire.
    \item \textbf{Réalité Augmentée (ARCore \& ARKit) :} Matérialiser la mascotte Mossy au sol, à côté de la plante scannée par l'enfant, pour renforcer l'immersion narrative et l'interaction ludique.
    \item \textbf{Mode Coopératif Scolaire :} Offrir aux enseignants des écoles primaires un tableau de bord leur permettant de créer des herbiers collectifs pour leurs classes lors de sorties éducatives de terrain.
\end{enumerate}

\newpage

%% ═════════════════════════════════════════════════════════════
%% ANNEXE : INTERFACES DE L'APPLICATION
%% ═════════════════════════════════════════════════════════════
\chapter*{Annexe : Interfaces de l'Application}
\addcontentsline{toc}{chapter}{Annexe : Interfaces de l'Application}

Cette annexe présente la galerie complète des 10 écrans réels de l'application mobile \textbf{Mossy}, illustrant le respect de la charte graphique « Cozy Nature » et les principes d'ergonomie enfantine mis en œuvre.

\vspace{0.5cm}

\begin{figure}[h!]
\centering
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/splash.jpeg}
  \caption{Écran Splash de démarrage avec logo et chargement cosy}
  \label{fig:ui_splash}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/onboarding.jpeg}
  \caption{Parcours d'accueil et introduction bienveillante}
  \label{fig:ui_onboarding}
\end{subfigure}
\caption{Interfaces d'initialisation et d'accueil de Mossy}
\end{figure}

\newpage

\begin{figure}[h!]
\centering
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/home_page.jpeg}
  \caption{Accueil principal : mascotte vivante et accès rapides}
  \label{fig:ui_home}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/explore_page.jpeg}
  \caption{Écran d'exploration et de scan botanique}
  \label{fig:ui_explore}
\end{subfigure}
\caption{Interfaces principales d'exploration et de suivi de la mascotte}
\end{figure}

\newpage

\begin{figure}[h!]
\centering
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/collection_page.jpeg}
  \caption{Herbier numérique des plantes scannées}
  \label{fig:ui_collection}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/garden_page.jpeg}
  \caption{Jardin virtuel interactif et sanctuaire de Mossy}
  \label{fig:ui_garden}
\end{subfigure}
\caption{Interfaces de collection botanique et du jardin virtuel}
\end{figure}

\newpage

\begin{figure}[h!]
\centering
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/map.jpeg}
  \caption{Carte interactive GPS des découvertes locales}
  \label{fig:ui_map}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/aventures.jpeg}
  \caption{Quêtes quotidiennes et défis d'observation}
  \label{fig:ui_aventures}
\end{subfigure}
\caption{Interfaces de cartographie géolocalisée et des aventures}
\end{figure}

\newpage

\begin{figure}[h!]
\centering
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/profile_page.jpeg}
  \caption{Profil du jeune explorateur, statistiques et badges}
  \label{fig:ui_profile}
\end{subfigure}
\hfill
\begin{subfigure}[b]{0.46\textwidth}
  \centering
  \includegraphics[width=\textwidth]{interfaces/settings_page.jpeg}
  \caption{Paramètres (langue FR/EN, haptique, audio)}
  \label{fig:ui_settings}
\end{subfigure}
\caption{Interfaces de profil utilisateur et de configuration}
\end{figure}

\end{document}
'''
    with open('latex_report/main.tex', 'w', encoding='utf-8') as f:
        f.write(tex_content)
    print("main.tex successfully generated with the user requested plan and all 10 interfaces!")

if __name__ == '__main__':
    generate_tex()
