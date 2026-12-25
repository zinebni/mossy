import os

def create_report():
    os.makedirs('latex_report', exist_ok=True)
    
    main_tex_path = os.path.join('latex_report', 'main.tex')
    
    with open(main_tex_path, 'w', encoding='utf-8') as f:
        f.write(r'''\documentclass[12pt,a4paper,oneside]{report}

%% ─────────────────────────────────────────────────────────────
%% PACKAGES ESSENTIELS & ENCODAGE
%% ─────────────────────────────────────────────────────────────
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern} % Polices vectorielles Type 1 pour microtype et rendu parfait
\usepackage[french]{babel}
\usepackage{geometry}
\geometry{top=2.5cm, bottom=2.5cm, left=2.5cm, right=2.5cm}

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

Je tiens à exprimer ma profonde gratitude et mes sincères remerciements à mon professeur et encadrant, \textbf{Monsieur le Professeur OUANAN Mohammed}, pour son précieux encadrement, ses orientations éclairées, son exigence méthodologique et sa disponibilité constante tout au long de ce module d'\textit{Advanced Mobile Development}.

Mes remerciements s'adressent également à l'ensemble du corps professoral et administratif de l'\textbf{EIDIA} (\'{E}cole d'Ing\'{e}nierie Digitale et d'Intelligence Artificielle) et de l'\textbf{Universit\'{e} Euro-M\'{e}diterran\'{e}enne de F\`{e}s (UEMF)}, pour la qualit\'{e} de la formation d'ing\'{e}nieur dispens\'{e}e et pour l'environnement technologique stimulant mis à notre disposition.

Enfin, je remercie chaleureusement ma famille et mes camarades de promotion de la filière \textbf{Full Stack \& Multimédia} pour leurs encouragements indéfectibles, leur esprit d'entraide et leurs précieux retours d'expérience lors des phases de test de l'application.

\vspace{1.5cm}
\begin{flushright}
  \textbf{BENNANI GABSI Zineb}\\
  \textit{Fès, Année Académique 2026--2027}
\end{flushright}

\newpage

%% ── RÉSUMÉ EN FRANÇAIS ────────────────────────────────────────
\chapter*{R\'esum\'e}
\addcontentsline{toc}{chapter}{R\'esum\'e}

À l'ère où les enfants de 5 à 8 ans passent en moyenne plus de deux heures et demie par jour devant des écrans passifs, le phénomène de « sédentarité numérique » et le déficit de contact avec la nature représentent un enjeu d'éducation et de santé publique majeur. Ce projet de fin de module d'\textit{Advanced Mobile Development} propose une réponse concrète à travers \textbf{Mossy}, une application mobile ludo-éducative développée avec le framework \textbf{Flutter} (Dart), conçue pour transformer le smartphone en un outil d'exploration active de la biodiversité locale.

Au plan technique, ce premier projet mobile et iOS a été conçu pour mobiliser et orchestrer l'ensemble des capacités natives et matérielles d'un smartphone moderne : prise de vue photographique via la caméra embarquée, géolocalisation GPS native de haute précision, rétroactions haptiques multimodales, synthèse et effets audio dynamiques, et notifications réactives. L'application s'articule autour d'une architecture logicielle moderne (\textit{Clean Architecture \& Feature-First}) s'appuyant sur \textbf{Riverpod} pour la gestion d'état réactive, et synchronise les découvertes de manière résiliente avec un backend en temps réel \textbf{Supabase} (PostgreSQL avec sécurité \textit{Row Level Security}) tout en garantissant un fonctionnement \textit{offline-first}.

Mossy intègre une double couche d'intelligence artificielle : l'API de vision par ordinateur \textbf{Pl@ntNet v2} (entraînée sur plus de 30\,000 taxons botaniques) pour l'identification instantanée des végétaux, et le modèle de langage \textbf{Google Gemini 1.5 Flash} pour métamorphoser chaque espèce reconnue en un conte poétique et une anecdote amusante adaptés aux jeunes enfants. L'attachement émotionnel est renforcé par une mascotte virtuelle animée à 60 images par seconde via le moteur vectoriel \texttt{CustomPainter} de Flutter, et par un jardin interactif qui fleurit au rythme des sorties en plein air. Une attention rigoureuse a été portée à la prévention des doublons botaniques par utilisateur, au recalcul idempotent de la progression (XP et niveaux), et à l'internationalisation complète (Français et Anglais).

\vspace{0.8cm}
\noindent\textbf{Mots-cl\'es~:} Flutter, Dart, Développement Mobile Avancé, Botanique, Intelligence Artificielle, Pl@ntNet, Google Gemini, Supabase, CustomPainter, Gamification, Riverpod, Ergonomie Infantile.

\newpage

%% ── ENGLISH ABSTRACT ─────────────────────────────────────────
\begin{otherlanguage}{english}
\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract}

In an era where children aged 5 to 8 spend an average of over two and a half hours daily in front of passive digital screens, nature-deficit disorder and sedentary habits have become critical developmental concerns. This end-of-module capstone project for the \textit{Advanced Mobile Development} course addresses this challenge with \textbf{Mossy}, an edutainment mobile application engineered with the \textbf{Flutter} framework (Dart), purposefully designed to turn children's smartphones into real-world biodiversity discovery tools.

From an engineering perspective, this initial mobile and iOS development endeavor was designed to master and coordinate key physical and native smartphone sensors: high-resolution camera capture, real-time GPS geolocation, multimodal haptic feedback, immersive spatial audio triggers, and responsive notifications. The application implements an enterprise-grade Clean Architecture (Feature-First) powered by \textbf{Riverpod} for reactive, immutable state management, backed by a persistent \textbf{Supabase} cloud infrastructure (PostgreSQL with Row Level Security) combined with robust offline-first caching.

Mossy incorporates a hybrid artificial intelligence pipeline: the specialized \textbf{Pl@ntNet v2} computer vision API (covering more than 30,000 plant species) for real-time botanical classification, coupled with \textbf{Google Gemini 1.5 Flash} LLM to dynamically generate pedagogical fairy tales and bite-sized nature anecdotes suited for young explorers. Emotional engagement is driven by a custom 60 FPS vector mascot rendered with Flutter's \texttt{CustomPainter} and \texttt{Canvas} primitives, and an evolving virtual garden that blossoms as children explore the outdoors. Strict duplicate detection algorithms per user, idempotent level/XP progression formulas, and full bilingual localization (French and English) ensure an engaging, polished experience.

\vspace{0.8cm}
\noindent\textbf{Keywords~:} Flutter, Dart, Advanced Mobile Development, Botany, Artificial Intelligence, Pl@ntNet API, Google Gemini, Supabase, CustomPainter, Gamification, Riverpod, Kid-friendly UX.
\end{otherlanguage}

\newpage

%% ── TABLES DES MATIÈRES, FIGURES & TABLEAUX ──────────────────
\tableofcontents
\newpage

\listoffigures
\addcontentsline{toc}{chapter}{Table des figures}
\vspace{0.8cm}
\listoftables
\addcontentsline{toc}{chapter}{Liste des tableaux}
\newpage

%% ── LISTE DES ABRÉVIATIONS ───────────────────────────────────
\chapter*{Liste des Abr\'eviations}
\addcontentsline{toc}{chapter}{Liste des Abr\'eviations}

\begin{table}[h]
\centering
\begin{tabular}{ll}
\toprule
\textbf{Abréviation} & \textbf{Signification} \\
\midrule
\textbf{AOT} & \textit{Ahead-Of-Time} (Compilation native anticipée) \\
\textbf{API} & \textit{Application Programming Interface} \\
\textbf{ARB} & \textit{Application Resource Bundle} (Format de localisation Flutter) \\
\textbf{BaaS} & \textit{Backend as a Service} \\
\textbf{COPPA} & \textit{Children's Online Privacy Protection Act} \\
\textbf{FPS} & \textit{Frames Per Second} (Images par seconde) \\
\textbf{GPS} & \textit{Global Positioning System} \\
\textbf{HTTP} & \textit{Hypertext Transfer Protocol} \\
\textbf{IA} & Intelligence Artificielle \\
\textbf{JSON} & \textit{JavaScript Object Notation} \\
\textbf{LLM} & \textit{Large Language Model} (Modèle de Langage Massif) \\
\textbf{OS} & \textit{Operating System} (Système d'Exploitation) \\
\textbf{REST} & \textit{Representational State Transfer} \\
\textbf{RGPD} & Règlement Général sur la Protection des Données \\
\textbf{RLS} & \textit{Row Level Security} (Sécurité au niveau de la ligne de données) \\
\textbf{SDK} & \textit{Software Development Kit} \\
\textbf{SQL} & \textit{Structured Query Language} \\
\textbf{UI / UX} & \textit{User Interface} / \textit{User Experience} \\
\textbf{UML} & \textit{Unified Modeling Language} \\
\textbf{XP} & \textit{Experience Points} (Points d'expérience de jeu) \\
\bottomrule
\end{tabular}
\end{table}

\newpage

\pagenumbering{arabic}

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 1 : INTRODUCTION & CONTEXTE DU PROJET
%% ═════════════════════════════════════════════════════════════
\chapter{Introduction \& Contexte du Projet}

\section{Contexte G\'en\'eral et Gen\`ese de Mossy}
Depuis une décennie, la prolifération des smartphones et des tablettes tactiles au sein des foyers a profondément transformé les habitudes récréatives des jeunes enfants. Les données statistiques récentes en santé publique indiquent que les enfants âgés de 5 à 8 ans passent en moyenne plus de 2 heures et demie par jour devant des flux vidéo passifs ou des jeux de divertissement répétitifs. Cette tendance accélère ce que les psychopédagogues qualifient de \textit{« trouble du déficit de nature »} : un éloignement progressif des parcs, des forêts et de la biodiversité immédiate, corrélé à une sédentarité croissante et à un manque de curiosité pour le monde vivant.

Face à ce constat, le projet \textbf{Mossy} refuse l'approche punitive consistant à interdire purement et simplement le smartphone. Il s'appuie sur une philosophie inverse : \textbf{faire du smartphone un tremplin vers l'extérieur}. En transformant la caméra du téléphone en une « loupe magique » et la géolocalisation en un carnet d'aventures, Mossy incite l'enfant à enfiler ses chaussures, à sortir dans son jardin ou dans un square urbain, et à observer attentivement les feuilles, écorces et fleurs sauvages qui l'entourent.

\begin{figure}[h!]
\centering
\includegraphics[width=0.45\textwidth]{mascot.png}
\caption{La mascotte interactive Mossy, guide bienveillant de l'enfant dans ses explorations}
\label{fig:mascot_intro}
\end{figure}

\section{Probl\'ematique et D\'efis du Projet}
La conception d'une telle solution soulève une double problématique, à la fois ergonomique et technologique :

\begin{itemize}
    \item \textbf{Côté Utilisateur (Enfants de 5 à 8 ans) :} Comment vulgariser la classification taxonomique de milliers de plantes sans rebuter un enfant qui apprend à peine à lire ? Comment susciter un attachement émotionnel durable sans créer d'addiction toxique à l'écran ?
    \item \textbf{Côté Technique (Premier projet d'envergure mobile \& iOS) :} Comment orchestrer de façon synchrone et fluide les composants matériels natifs (capteur photo haute résolution, récepteur satellite GPS, vibreur haptique linéaire, processeur graphique 2D pour un rendu vectoriel à 60 FPS) tout en conservant une autonomie de batterie optimale et une résilience totale aux zones blanches (mode hors-ligne) ?
\end{itemize}

\section{Objectifs P\'edagogiques et Techniques}
Dans le cadre du module \textbf{Advanced Mobile Development} au sein de la filière \textbf{Full Stack \& Multimédia} de l'\textbf{EIDIA}, ce projet visait l'acquisition et la mise en œuvre rigoureuse des compétences d'ingénierie mobile suivantes :
\begin{enumerate}
    \item \textbf{Maîtrise approfondie de Flutter et Dart :} Exploitation des paradigmes réactifs modernes, cycle de vie des widgets, immutabilité des états, gestion d'erreurs asynchrones et compilation AOT multi-cibles (iOS / Android).
    \item \textbf{Manipulation des API matérielles et périphériques natifs :} Intégration de la caméra (\texttt{image\_picker}), du module GPS (\texttt{geolocator}), des moteurs haptiques natifs (\texttt{HapticFeedback}), du sous-système audio (\texttt{audioplayers}) et des interfaces tactiles.
    \item \textbf{Intégration d'Architectures IA Hybrides :} Couplage en temps réel d'un modèle de vision par ordinateur spécialisé (API REST Pl@ntNet) et d'un grand modèle de langage génératif (Google Gemini 1.5 Flash) piloté par un \textit{Prompt Engineering} strict.
    \item \textbf{Architecture Logicielle Pérenne :} Mise en place d'une \textit{Clean Architecture} découplée avec \textbf{Riverpod}, garantissant testabilité unitaire et séparation stricte entre couches de présentation, de domaine et de données.
    \item \textbf{Persistance \& Sécurité Cloud :} Conception d'une base relationnelle PostgreSQL sur \textbf{Supabase}, avec règles de sécurité d'accès RLS (\textit{Row Level Security}) garantissant l'isolation des données par enfant.
\end{enumerate}

\section{Organisation du Rapport}
Le présent rapport est structuré en sept chapitres : le chapitre 2 détaille l'analyse des besoins et les spécifications ergonomiques ; le chapitre 3 présente la modélisation UML du système (cas d'utilisation, classes et séquences) ; le chapitre 4 expose l'architecture globale et les technologies retenues ; le chapitre 5 détaille les implémentations et spécialités Flutter ; le chapitre 6 présente la démarche de validation, de test et de déploiement ; enfin, le chapitre 7 dresse le bilan et ouvre sur les perspectives futures.

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 2 : ANALYSE DES BESOINS ET SPÉCIFICATIONS
%% ═════════════════════════════════════════════════════════════
\chapter{Analyse des Besoins et Sp\'ecifications}

\section{Public Cible et Ergonomie Adapt\'ee \`a l'Enfance}
Les enfants de 5 à 8 ans présentent des caractéristiques cognitives et motrices bien distinctes des utilisateurs adultes :
\begin{itemize}
    \item \textbf{Capacité de lecture émergente :} L'interface doit privilégier les icônes claires, les contrastes doux (palette inspirée de la nature : vert sauge, forêt, terre d'argile), et minimiser les pavés textuels au profit de messages courts et de contes narrés.
    \item \textbf{Motricité fine en développement :} Les boutons et zones cliquables doivent mesurer au moins $56 \times 56$ points logiques, avec des espacements généreux pour éviter les erreurs d'appui.
    \item \textbf{Besoin de gratification immédiate :} Toute action (prendre une photo, caresser la mascotte) doit déclencher un triple retour sensoriel : visuel (particules, pop-up animée), sonore (carillon de joie, son de cloche) et tactile (vibration haptique douce).
\end{itemize}

\section{Sp\'ecifications Fonctionnelles}
Le système Mossy répond aux spécifications fonctionnelles majeures suivantes :

\subsection{SF1 : Prise de Vue et Reconnaissance Botanique par IA}
L'enfant active la caméra ou sélectionne une photo d'un végétal. L'image est transmise de manière asynchrone au moteur d'identification Pl@ntNet qui renvoie le nom vernaculaire, le nom scientifique et le score de confiance.

\subsection{SF2 : D\'etection Intelligente des Doublons Botaniques}
Afin de valoriser la curiosité et d'éviter la frustration, le système vérifie si l'espèce identifiée est déjà présente dans l'herbier de l'utilisateur. 
\begin{itemize}
    \item Si l'espèce est nouvelle : enregistrement complet, calcul du gain d'expérience (XP), déblocage éventuel de niveau et célébration festive.
    \item Si l'espèce existe déjà : affichage d'un message bienveillant adapté aux enfants (\textit{« Oh ! Tu as déjà découvert cette plante ! »}), accès direct à la fiche existante sans octroyer de points de découverte usurpés.
\end{itemize}

\subsection{SF3 : G\'en\'eration Dynamique de Contes et Anecdotes (LLM)}
Dès qu'une nouvelle espèce est validée, le modèle Google Gemini génère un conte féerique personnalisé de 3 à 4 phrases et une anecdote scientifique vulgarisée (ex. : \textit{« Savais-tu que l'ortie produit de petites piqûres pour se protéger des limaces gourmandes ? »}).

\subsection{SF4 : Carte Interactive des D\'ecouvertes (GPS)}
Chaque trouvaille est géolocalisée (coordonnées latitude/longitude acquises via le module GPS natif). L'enfant peut visualiser sur une carte interactive le chemin parcouru et les « trésors verts » découverts autour de son école ou de sa maison.

\subsection{SF5 : Jardin Virtuel et Mascotte Vivante}
L'application propose un sanctuaire virtuel abritant la mascotte \textit{Mossy}. Ce compagnon réagit aux caresses tactiles (clignement des yeux, sourires, sauts de joie) et grandit à mesure que l'enfant progresse dans ses découvertes.

\subsection{SF6 : Progression, Niveaux et Qu\^etes Quotidiennes}
Un algorithme calcule les points d'XP en fonction de la rareté des plantes (\textit{Commune}, \textit{Rare}, \textit{Légendaire}). Des défis quotidiens simples (\textit{« Découvre une fleur jaune aujourd'hui »}) stimulent l'assiduité de l'enfant sans introduire de pression négative.

\subsection{SF7 : Internationalisation Multilingue (FR / EN)}
L'ensemble de l'interface, des dialogues de la mascotte, des contes et des messages d'erreur est entièrement bilingue grâce au système standardisé Flutter ARB.

\section{Sp\'ecifications Non-Fonctionnelles}
\begin{itemize}
    \item \textbf{Fluidité et Fréquence d'Affichage :} L'application doit maintenir une fréquence constante de 60 images par seconde (FPS) lors des animations vectorielles de la mascotte et des transitions d'écrans.
    \item \textbf{Résilience et Mode Hors-Ligne :} Si le réseau cellulaire ou Wi-Fi est indisponible, l'application doit continuer à fonctionner en mode dégradé (mise en cache locale des découvertes via SQLite / SharedPreferences avec synchronisation automatique au retour du réseau).
    \item \textbf{Sécurité et Confidentialité (Protection des Mineurs) :} Strict respect des normes RGPD et COPPA : aucune donnée personnelle d'identification d'enfant n'est revendue ni partagée ; les coordonnées GPS ne sont stockées qu'au sein du profil privé de l'utilisateur grâce aux politiques Supabase RLS.
\end{itemize}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 3 : MODÉLISATION ET CONCEPTION UML
%% ═════════════════════════════════════════════════════════════
\chapter{Mod\'elisation et Conception du Syst\`eme (UML)}

\section{Diagramme des Cas d'Utilisation}
Le diagramme de cas d'utilisation ci-après modélise les interactions entre l'acteur principal (\textit{Jeune Explorateur / Enfant}), le système mobile Mossy et les services tiers d'intelligence artificielle.

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.88, every node/.style={transform shape},
    actor/.style={draw, thick, circle, minimum size=0.8cm, fill=highlight, text width=2.2cm, align=center},
    usecase/.style={draw, thick, ellipse, minimum height=1.1cm, minimum width=3.2cm, fill=lightgray, text width=2.8cm, align=center, font=\small},
    service/.style={draw, thick, rectangle, rounded corners=4pt, fill=primary!15, text width=2.8cm, align=center, font=\small, minimum height=1.2cm},
    system/.style={draw=primary, thick, dashed, rectangle, rounded corners=8pt, inner sep=15pt}
]

%% Acteur
\node[actor] (enfant) at (-5.5, 0) {\textbf{Jeune Explorateur}\\\small(Enfant)};

%% Cas d'utilisation
\node[usecase] (uc1) at (0, 2.5) {UC1 : Identifier une plante (Photo)};
\node[usecase] (doublon) at (4.5, 2.5) {Vérifier doublon \& Position GPS};
\node[usecase] (conte) at (4.5, 0.8) {Générer conte \& Rareté (IA)};
\node[usecase] (uc2) at (0, 0.8) {UC2 : Cultiver jardin \& mascotte};
\node[usecase] (uc3) at (0, -1.0) {UC3 : Explorer la carte GPS};
\node[usecase] (uc45) at (0, -2.8) {UC4--5 : Quêtes \& Langue};
\node[usecase, fill=secondary!20] (auth) at (4.5, -1.8) {S'authentifier (Compte)};

%% Boîte Système
\begin{scope}[on background layer]
  \node[system, fit=(uc1) (doublon) (conte) (uc2) (uc3) (uc45) (auth), label={[primary, font=\bfseries]above:SYSTÈME MOSSY (Application Mobile Flutter)}] (sysbox) {};
\end{scope}

%% Services Externes
\node[service] (plantnet) at (9.5, 2.5) {\textbf{API Pl@ntNet}\\Vision Botanique\\(30\,000 espèces)};
\node[service] (gemini) at (9.5, 0.8) {\textbf{Google Gemini}\\Contes \& anecdotes pour enfants};

%% Liaisons Acteur -> UC
\draw[thick] (enfant) -- (uc1);
\draw[thick] (enfant) -- (uc2);
\draw[thick] (enfant) -- (uc3);
\draw[thick] (enfant) -- (uc45);

%% Includes internes
\draw[dashed, ->, thick] (uc1) -- node[above, font=\scriptsize] {\guillemotleft include\guillemotright} (doublon);
\draw[dashed, ->, thick] (doublon) -- node[right, font=\scriptsize] {\guillemotleft include\guillemotright} (conte);

\draw[dashed, ->, thick] (uc1) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc2) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc3) -- node[above, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);
\draw[dashed, ->, thick] (uc45) -- node[below, sloped, font=\scriptsize] {\guillemotleft include\guillemotright} (auth);

%% Liaisons Services
\draw[<->, thick, color=primary] (uc1) -- (plantnet);
\draw[<->, thick, color=primary] (conte) -- (gemini);

\end{tikzpicture}
\caption{Diagramme des cas d'utilisation du système Mossy avec inclusions d'authentification}
\label{fig:usecase_diagram}
\end{figure}

\section{Diagramme de Classes du Domaine}
Le domaine applicatif s'articule autour des entités immuables clés décrites dans le diagramme de classes de la figure~\ref{fig:class_diagram} :

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.9, every node/.style={transform shape},
    classbox/.style={draw=secondary, thick, rectangle, rounded corners=3pt, fill=white, text width=5.2cm, font=\small, inner sep=6pt},
    header/.style={fill=primary!15, text width=5.2cm, font=\bfseries\small, align=center, inner sep=4pt}
]

%% Classe UserProfile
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

%% Classe Discovery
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

%% Classe GardenState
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

%% Enum DiscoveryRarity
\node[classbox, text width=4.2cm] (rarity) at (7.5, -4.5) {
  \textbf{\color{secondary}\guillemotleft enumeration\guillemotright~DiscoveryRarity}\\[2pt]
  \hrule\vspace{3pt}
  COMMON \quad (\textit{Multiplicateur x1.0})\\
  RARE \quad\quad (\textit{Multiplicateur x1.5})\\
  LEGENDARY (\textit{Multiplicateur x2.0})
};

%% Relations
\draw[thick] (user) -- node[above, font=\small] {1} node[below, font=\scriptsize] {enregistre $>$} (discovery) node[above, font=\small] {0..*};
\draw[thick] (user) -- node[right, font=\small] {1} node[left, font=\scriptsize] {entretient $v$} (garden) node[right, font=\small] {1};
\draw[thick] (discovery) -- node[right, font=\small] {0..*} node[left, font=\scriptsize] {possède $v$} (rarity) node[right, font=\small] {1};

\end{tikzpicture}
\caption{Diagramme de classes du domaine fonctionnel de Mossy}
\label{fig:class_diagram}
\end{figure}

\section{Diagramme de S\'equence : Exploration et D\'ecouverte Botanique}
Le scénario d'exploration constitue le cœur interactif de l'application. La figure~\ref{fig:seq_diagram} retrace les échanges asynchrones entre l'enfant, l'interface Flutter, les services Dart, et les infrastructures distantes.

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    scale=0.82, every node/.style={transform shape},
    lifeline/.style={dashed, draw=gray},
    actorbox/.style={draw=secondary, thick, fill=highlight, minimum height=0.7cm, minimum width=1.8cm, font=\footnotesize\bfseries, align=center},
    msg/.style={->, >=stealth, thick},
    reply/.style={<-, >=stealth, dashed, thick}
]

%% Poteaux / Lignes de vie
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

%% Messages
\draw[msg] (0,-1.0) -- node[above, font=\scriptsize] {1. Photo plante} (2.4,-1.0);
\draw[msg] (2.4,-1.6) -- node[above, font=\scriptsize] {2. identifierPlante(image)} (5.2,-1.6);

\draw[msg] (5.2,-2.3) -- node[above, font=\scriptsize] {3. POST /identify} (8.0,-2.3);
\draw[reply] (5.2,-3.0) -- node[above, font=\scriptsize] {4. Espèce identifiée (94\%)} (8.0,-3.0);

\draw[msg] (5.2,-3.7) -- node[above, font=\scriptsize] {5. verifierDoublon(userId, nom)} (13.6,-3.7);
\draw[reply] (5.2,-4.4) -- node[above, font=\scriptsize] {6. Aucun doublon} (13.6,-4.4);

\draw[msg] (5.2,-5.1) -- node[above, font=\scriptsize] {7. generateStory(espèce, rareté)} (10.8,-5.1);
\draw[reply] (5.2,-5.8) -- node[above, font=\scriptsize] {8. Conte poétique \& anecdote} (10.8,-5.8);

\draw[msg] (5.2,-6.5) -- node[above, font=\scriptsize] {9. saveDiscovery(photo, GPS, conte)} (13.6,-6.5);
\draw[reply] (5.2,-7.2) -- node[above, font=\scriptsize] {10. Confirmation + points XP} (13.6,-7.2);

\draw[reply] (2.4,-7.9) -- node[above, font=\scriptsize] {11. decouverteValidee(XP, fiche)} (5.2,-7.9);
\draw[reply] (0,-8.6) -- node[above, font=\scriptsize] {12. Fiche plante, Son fanfare \& Feux d'artifice !} (2.4,-8.6);

\end{tikzpicture}
\caption{Diagramme de séquence complet du processus d'identification d'une plante}
\label{fig:seq_diagram}
\end{figure}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 4 : ARCHITECTURE LOGICIELLE ET CHOIX TECHNIQUES
%% ═════════════════════════════════════════════════════════════
\chapter{Architecture Logicielle et Choix Techniques}

\section{Architecture Globale : Clean Architecture \& Feature-First}
Afin de garantir la scalabilité, l'indépendance vis-à-vis des frameworks d'interface et une testabilité intégrale, le projet adopte une \textbf{Clean Architecture découpée par fonctionnalités} (\textit{Feature-First}). Chaque module fonctionnel (\texttt{explore}, \texttt{garden}, \texttt{collection}, \texttt{map}, \texttt{profile}) respecte strictement le découpage en couches étanches :

\begin{figure}[h!]
\centering
\begin{tikzpicture}[
    layer/.style={draw=primary, thick, rectangle, rounded corners=6pt, fill=lightgray, text width=11.5cm, inner sep=8pt, font=\small},
    arrow/.style={->, >=stealth, very thick, color=secondary}
]

\node[layer, fill=highlight] (pres) at (0, 4) {
    \textbf{\color{secondary}1. Couche Présentation (Widgets \& UI)} :
    Vues Flutter, Écrans (\texttt{ExploreScreen}, \texttt{GardenScreen}), Composants graphiques vectoriels (\texttt{MascotPainter}), Animations et gestion des retours tactiles.
};

\node[layer, fill=primary!10] (app) at (0, 2) {
    \textbf{\color{secondary}2. Couche Application (Riverpod Providers)} :
    Contrôleurs d'état (\texttt{DiscoveryNotifier}, \texttt{GardenNotifier}), gestion des cycles de vie des requêtes, immutabilité des états (\texttt{AsyncValue}).
};

\node[layer, fill=accent!15] (domain) at (0, 0) {
    \textbf{\color{secondary}3. Couche Domaine (Entités \& Règles Métier)} :
    Modèles purs Dart (\texttt{Discovery}, \texttt{UserProfile}, \texttt{GardenState}), calcul d'XP par rareté, logique d'équivalence et de déduplication des espèces.
};

\node[layer, fill=gray!15] (infra) at (0, -2) {
    \textbf{\color{secondary}4. Couche Infrastructure \& Données (Services \& Repositories)} :
    Client HTTP Pl@ntNet API v2, Connecteur Google Gemini API, Base Supabase PostgREST, Stockage local SQLite / SharedPreferences, GPS et Caméra native.
};

\draw[arrow] (pres) -- (app);
\draw[arrow] (app) -- (domain);
\draw[arrow] (domain) -- (infra);

\end{tikzpicture}
\caption{Architecture en couches concentriques (\textit{Clean Architecture}) de Mossy}
\label{fig:clean_arch}
\end{figure}

\section{Le Framework Flutter \& le Langage Dart}
Le choix de \textbf{Flutter} s'est imposé comme une évidence pour ce projet mobile :
\begin{itemize}
    \item \textbf{Compilation AOT (Ahead-Of-Time) :} Contrairement aux technologies interprétées (React Native, Cordova), Flutter compile le code Dart directement en instructions machines natives ARM64 pour iOS et Android, garantissant des temps de calcul minimaux et l'absence de saccades (\textit{jank}).
    \item \textbf{Moteur Graphique Bas Niveau (Impeller / Skia) :} Flutter contrôle chaque pixel de l'écran sans passer par les ponts OEM natifs, ce qui permet un rendu vectoriel extrêmement rapide indispensable pour la mascotte animée.
\end{itemize}

\section{Gestion d'\'Etat R\'eactive avec Riverpod}
Pour orchestrer l'état global de l'application sans couplage rigide au \texttt{BuildContext}, le gestionnaire \textbf{Riverpod} (évolution moderne du pattern Provider) a été retenu :
\begin{itemize}
    \item \textbf{Sûreté à la compilation :} Détection immédiate des dépendances manquantes dès la phase d'analyse statique.
    \item \textbf{Gestion native de l'asynchronisme :} Grâce aux structures \texttt{AsyncValue.loading()}, \texttt{AsyncValue.data()} et \texttt{AsyncValue.error()}, les écrans gèrent nativement les états transitoires lors des appels réseau.
\end{itemize}

\section{Backend \& Persistance Cloud avec Supabase}
Pour la persistance des profils et des collections botaniques, \textbf{Supabase} a été sélectionné :
\begin{itemize}
    \item \textbf{Base Relationnelle PostgreSQL :} Modélisation robuste des tables \texttt{profiles}, \texttt{discoveries} et \texttt{garden\_states} avec contraintes d'intégrité référentielle.
    \item \textbf{Row Level Security (RLS) :} Les politiques de sécurité garantissent qu'un enfant connecté ne peut ni lire ni modifier les découvertes d'un autre utilisateur.
\end{itemize}

\section{Services d'Intelligence Artificielle}
\begin{table}[h!]
\centering
\small
\begin{tabular}{p{3.5cm}p{4cm}p{5.5cm}}
\toprule
\textbf{Service IA} & \textbf{Technologie} & \textbf{Rôle dans Mossy} \\
\midrule
\textbf{Vision Botanique} & Pl@ntNet API v2 (Modèle ResNet / Vision Transformer) & Identification de l'organe végétal (feuille, fleur, fruit) et classification parmi 30\,000 espèces avec indice de fiabilité. \\
\addlinespace
\textbf{Génération Narrative} & Google Gemini 1.5 Flash (LLM multimodal à faible latence) & Génération de contes féeriques personnalisés et d'anecdotes scientifiques adaptées aux enfants de 5 à 8 ans. \\
\bottomrule
\end{tabular}
\caption{Comparatif des briques d'Intelligence Artificielle intégrées dans Mossy}
\label{tab:ai_services}
\end{table}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 5 : IMPLÉMENTATION ET SPÉCIALITÉS FLUTTER
%% ═════════════════════════════════════════════════════════════
\chapter{Impl\'ementation et Sp\'ecialit\'es Techniques Flutter}

Ce chapitre présente la mise en œuvre concrète des quatre spécialités techniques majeures développées dans Mossy.

\section{Mascotte \& Jardin Vectoriels : \texttt{CustomPainter} et \texttt{Canvas}}
Au lieu de charger de lourdes séquences d'images PNG ou des fichiers GIF consommateurs de mémoire vive, la mascotte Mossy et son environnement sont dessinés de façon purement procédurale à chaque trame grâce aux primitives \texttt{CustomPainter} et \texttt{Canvas}.

\begin{lstlisting}[caption={Extrait du moteur de rendu vectoriel de la mascotte Mossy (\texttt{mascot\_painter.dart})}]
class MascotPainter extends CustomPainter {
  final double breathOffset; // Oscillation continue de respiration
  final double blinkRatio;   // Fermeture des paupieres (0.0 a 1.0)
  final MascotMood mood;     // Humeur (curieuse, joyeuse, endormie)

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

    // Rendu du corps mousseux
    canvas.drawCircle(center, size.width * 0.42, bodyPaint);

    // Dessin des yeux avec gestion organique du clignement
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

\section{Moteur d'Animation Fluide : \texttt{AnimationController}}
Pour insuffler la vie à la mascotte, deux contrôleurs synchronisés sont cadencés par le rafraîchissement d'écran via le mixin \texttt{SingleTickerProviderStateMixin} :
\begin{enumerate}
    \item \textbf{Contrôleur de Respiration (\textit{Breathing Loop}) :} Oscillation sinusoïdale continue sur un cycle de 2,4 secondes, créant un mouvement apaisant pour l'enfant.
    \item \textbf{Contrôleur de Clignement (\textit{Blink Trigger}) :} Déclenchement périodique pseudo-aléatoire simulant le battement naturel des cils.
\end{enumerate}

\section{P\'eriph\'eriques Mat\'eriels et Retours Multimodaux}
\begin{itemize}
    \item \textbf{Caméra et Vision :} La librairie \texttt{image\_picker} permet d'interfacer directement le capteur caméra avec compression JPEG à la volée pour réduire la bande passante réseau.
    \item \textbf{Positionnement GPS Natif :} Le module \texttt{geolocator} interroge le récepteur GPS matériel avec une précision configurée à \texttt{LocationAccuracy.medium} (suffisante pour situer la trouvaille sans drainer excessivement la batterie).
    \item \textbf{Rétroaction Haptique :} Les appels à \texttt{HapticFeedback.mediumImpact()} et \texttt{HapticFeedback.vibrate()} procurent une confirmation sensorielle physique instantanée à chaque tapotement d'enfant.
    \item \textbf{Effets Sonores :} Le package \texttt{audioplayers} joue en parallèle des carillons de fête (\texttt{badge\_fanfare.wav}) sans bloquer le fil d'exécution de l'interface graphique.
\end{itemize}

\section{R\'esolution des D\'efis Techniques : Doublons \& Niveaux}
Au cours du cycle de test, deux défis majeurs ont été résolus :

\begin{enumerate}
    \item \textbf{Normalisation des Doublons Botaniques :} Pour éviter qu'un enfant n'accumule indûment des points en photographiant plusieurs fois le même rosier, une fonction de hachage normalisée compare les taxons :
    \begin{equation}
      \text{ID}_{\text{norm}} = \text{Trim}(\text{LowerCase}(\text{scientificName}))
    \end{equation}
    Si la base locale ou Supabase contient déjà cet identifiant pour le même \texttt{user\_id}, l'application affiche un dialogue bienveillant et redirige vers la découverte originale sans doublon.
    \item \textbf{Calcul Idempotent du Niveau :} Afin de prévenir toute régression accidentelle du profil utilisateur au niveau 1, la formule de niveau est désormais strictement déterministe et recalculée automatiquement à partir de la somme totale d'XP :
    \begin{equation}
      \text{Niveau}(XP) = 1 + \left\lfloor \frac{XP}{100} \right\rfloor
    \end{equation}
\end{enumerate}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 6 : TESTS, ASSURANCE QUALITÉ ET DÉPLOIEMENT
%% ═════════════════════════════════════════════════════════════
\chapter{Tests, Assurance Qualit\'e et D\'eploiement}

\section{Strat\'egie de Tests}
Le respect des standards académiques et industriels a conduit à la mise en place d'une pyramide de tests :
\begin{itemize}
    \item \textbf{Tests Unitaires (Dart Test) :} Validation des algorithmes de calcul d'XP, des fonctions de normalisation de noms botaniques, et des transitions d'état du \texttt{DiscoveryNotifier}.
    \item \textbf{Tests de Widgets (Flutter Test) :} Simulation de l'interaction tactile sur la mascotte et vérification de la présence des boutons à large cible tactile.
    \item \textbf{Tests d'Intégration Réseau :} Mocking des réponses JSON Pl@ntNet et Gemini pour éprouver la résistance de l'application en cas de coupure inopinée de connexion.
\end{itemize}

\section{D\'eploiement Multiplateforme (iOS \& Android)}
L'application a été configurée pour un déploiement bivalent :
\begin{itemize}
    \item \textbf{Environnement iOS :} Configuration de la signature de code sous Xcode, déclaration des autorisations de confidentialité dans \texttt{Info.plist} (\texttt{NSCameraUsageDescription}, \texttt{NSLocationWhenInUseUsageDescription}) rédigées avec une bienveillance adaptée aux parents, et génération de l'archive \texttt{.ipa}.
    \item \textbf{Environnement Android :} Paramétrage des permissions dans \texttt{AndroidManifest.xml}, génération des icônes adaptatives vectorielles (\texttt{mipmap}) et compilation du bundle \texttt{.apk}.
\end{itemize}

\begin{figure}[h!]
\centering
\includegraphics[width=0.35\textwidth]{app_icon.png}
\caption{Icône officielle de l'application Mossy déployée sur iOS et Android}
\label{fig:app_icon}
\end{figure}

\newpage

%% ═════════════════════════════════════════════════════════════
%% CHAPITRE 7 : BILAN, CONCLUSION ET PERSPECTIVES
%% ═════════════════════════════════════════════════════════════
\chapter{Bilan, Conclusion et Perspectives}

\section{Bilan des R\'ealisations}
Ce projet de fin de module a permis de concevoir, développer et déployer une application mobile complète, fonctionnelle et esthétiquement aboutie. Les objectifs initiaux ont tous été atteints :
\begin{itemize}
    \item L'orchestration fluide des fonctionnalités natives du smartphone (caméra, GPS, audio, haptique).
    \item L'intégration réussie d'une double brique d'IA (vision Pl@ntNet et génération textuelle Gemini).
    \item Le développement d'un moteur vectoriel propriétaire 60 FPS avec \texttt{CustomPainter}.
    \item Une expérience utilisateur joyeuse, sécurisée et valorisante pour les jeunes explorateurs.
\end{itemize}

\section{Comp\'etences Acquises dans le Module}
La réalisation de Mossy a constitué une opportunité exceptionnelle de consolider les acquis du module \textit{Advanced Mobile Development} :
\begin{itemize}
    \item Compréhension intime du pipeline de rendu de Flutter et optimisation du budget de frame (16\,ms par image).
    \item Conception d'architectures asynchrones robustes sous Riverpod avec gestion rigoureuse des erreurs.
    \item Déploiement et sécurisation d'un backend serverless PostgreSQL avec Row Level Security.
\end{itemize}

\section{Perspectives d'\'Evolution}
Plusieurs axes de développement prometteurs sont envisagés pour les futures itérations de Mossy :
\begin{enumerate}
    \item \textbf{Inférence IA On-Device (TensorFlow Lite) :} Embarquer un modèle de vision par ordinateur compressé directement sur le téléphone pour permettre l'identification instantanée au cœur de forêts denses sans aucune couverture 4G/5G.
    \item \textbf{R\'ealit\'e Augment\'ee (ARCore / ARKit) :} Projeter la mascotte Mossy dans l'herbe à côté de la plante trouvée pour transformer la séance d'exploration en jeu immersif.
    \item \textbf{Mode Coop\'eratif Scolaire :} Permettre à une classe de maternelle ou de primaire de partager un herbier collectif sous la supervision d'un enseignant.
\end{enumerate}

\newpage

%% ── BIBLIOGRAPHIE & WEBOGRAPHIE ──────────────────────────────
\chapter*{Bibliographie \& Webographie}
\addcontentsline{toc}{chapter}{Bibliographie \& Webographie}

\begin{enumerate}
    \item \textbf{Flutter Documentation Officielle}, \textit{Building User Interfaces with Flutter}, Google Developer Library, 2026. \url{https://docs.flutter.dev/}
    \item \textbf{Pl@ntNet Consortium}, \textit{Pl@ntNet REST API v2 Developer Guide for Botanical Identification}, Inria / CIRAD, 2025. \url{https://my.plantnet.org/}
    \item \textbf{Google DeepMind}, \textit{Gemini 1.5 Flash Technical Documentation and Prompt Engineering Patterns}, Google Cloud, 2025. \url{https://ai.google.dev/}
    \item \textbf{Supabase Documentation}, \textit{Row Level Security and PostgREST Real-time Architecture}, Supabase Inc., 2026. \url{https://supabase.com/docs}
    \item \textbf{Remi Rousselet}, \textit{Riverpod 2.0: Reactive State Management for Flutter}, 2025. \url{https://riverpod.dev/}
    \item \textbf{Richard Louv}, \textit{Last Child in the Woods: Saving Our Children From Nature-Deficit Disorder}, Algonquin Books, 2008.
\end{enumerate}

\newpage

%% ── ANNEXES TECHNIQUES ───────────────────────────────────────
\chapter*{Annexes Techniques}
\addcontentsline{toc}{chapter}{Annexes Techniques}

\section*{Annexe 1 : Requ\^etes SQL Supabase (RLS \& Tables)}
\begin{lstlisting}[language=SQL, caption={Structure relationnelle de la table \texttt{discoveries} avec RLS}]
-- Creation de la table des decouvertes botaniques
CREATE TABLE public.discoveries (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE NOT NULL,
    plant_name TEXT NOT NULL,
    scientific_name TEXT NOT NULL,
    rarity TEXT NOT NULL CHECK (rarity IN ('common', 'rare', 'legendary')),
    story TEXT,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    image_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL
);

-- Activation de la securite Row Level Security (RLS)
ALTER TABLE public.discoveries ENABLE ROW LEVEL SECURITY;

-- Politique de confidentialite : seul le proprietaire peut lire et ecrire
CREATE POLICY "Utilisateurs proprietaires de leurs decouvertes"
ON public.discoveries
FOR ALL
USING (auth.uid() = user_id)
WITH CHECK (auth.uid() = user_id);
\end{lstlisting}

\end{document}
''')

if __name__ == '__main__':
    create_report()
    print("Updated main.tex generated successfully.")
