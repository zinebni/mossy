# Mossy 🌿 — L'Éveil Botanique par l'Exploration Active

> *"Regarde de plus près. Découvre la nature qui t'entoure."*

[![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)](https://flutter.dev)
[![Dart](https://img.shields.io/badge/Dart-3.5+-0175C2?logo=dart&logoColor=white)](https://dart.dev)
[![Supabase](https://img.shields.io/badge/Supabase-Backend%20Cloud-3ECF8E?logo=supabase&logoColor=white)](https://supabase.com)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-IA%20Générative-8E75C2?logo=google&logoColor=white)](https://ai.google.dev)
[![Pl@ntNet](https://img.shields.io/badge/Pl%40ntNet-Vision%20Botanique-5E7556)](https://plantnet.org)
[![Licence](https://img.shields.io/badge/Licence-MIT-green.svg)](LICENSE)

**Mossy** est une application mobile d'exploration botanique conçue avec **Flutter**, spécialement pensée pour les enfants de **5 à 8 ans** et leurs familles. En combinant la reconnaissance visuelle de plantes réelles, une mascotte interactive peinte sur canvas, des contes poétiques générés par l'IA et une cartographie d'exploration, Mossy transforme les balades quotidiennes dans les parcs et forêts en une aventure d'apprentissage bienveillante.

---

## 📑 Table des Matières

1. [Genèse du Projet & Objectifs Pédagogiques](#-genèse-du-projet--objectifs-pédagogiques)
2. [Fonctionnalités Principales](#-fonctionnalités-principales)
3. [Identité Visuelle & Design System](#-identité-visuelle--design-system)
4. [Architecture du Code Source](#-architecture-du-code-source)
5. [Modélisation & Diagrammes UML](#-modélisation--diagrammes-uml)
   - [Cas d'Utilisation (Use Case)](#1-diagramme-de-cas-dutilisation)
   - [Diagramme de Classes](#2-diagramme-de-classes-du-domaine)
   - [Diagramme de Séquence](#3-diagramme-de-séquence-exploration-dune-plante)
6. [Services & Spécialités Flutter](#-services--spécialités-flutter)
7. [Installation & Lancement Local](#-installation--lancement-local)
8. [Configuration Backend & Supabase](#-configuration-backend--supabase)
9. [Tests & Intégration Continue (CI/CD)](#-tests--intégration-continue-cicd)
10. [Présentation Universitaire (PowerPoint)](#-présentation-universitaire-powerpoint)
11. [Rapport Académique LaTeX (Overleaf)](#-rapport-académique-latex-overleaf)
12. [Licence](#-licence)

---

## 🎯 Genèse du Projet & Objectifs Pédagogiques

### 1. Le Défi Technique (Premier Projet Mobile Natif)
Conçu dans le cadre d'un module universitaire d'ingénierie logicielle mobile, Mossy avait pour objectif d'exploiter en profondeur les fonctionnalités physiques d'un smartphone moderne :
- **Caméra & Photos (`image_picker`)** : Capture instantanée et compression dynamique.
- **Puce GPS & Cartographie (`geolocator`, `flutter_map`, `latlong2`)** : Acquisition satellite et affichage OpenStreetMap.
- **Audio & Haptique (`audioplayers`, `HapticFeedback`)** : Boucle musicale cosy en continu et micro-vibrations synchronisées.
- **Rendu graphique vectoriel (`CustomPainter`)** : Dessin sur canvas en temps réel sans images bitmap lourdes.
- **Gestion d'état asynchrone (`Riverpod`)** : Séparation stricte de l'UI et auto-réconciliation des données (points/niveaux).

### 2. La Cause Utilisateur (Lutter contre les Écrans Passifs)
Aujourd'hui, les jeunes enfants passent en moyenne 2 à 3 heures par jour devant des contenus passifs (vidéos, réseaux). Mossy prend le contre-pied :
- L'écran devient un **catalyseur d'action réelle** : l'enfant doit sortir, chercher, toucher l'écorce et observer les feuilles.
- **Éveil à la lecture** : Des contes botaniques courts générés par IA, rythmés et adaptés au niveau CP-CE1.
- **Philosophie « Cozy »** : Zéro publicité, zéro achat intégré, aucune frustration ni défaite punitive.

---

## ✨ Fonctionnalités Principales

| Fonctionnalité | Description & Rôle |
|---|---|
| 🔍 **Scan & Reconnaissance Botanique** | Prise de photo ou sélection galerie analysée par l'API **Pl@ntNet** parmi 30 000 espèces avec indice de certitude. |
| 🛡️ **Dédoublonnage Intelligent** | Détection automatique si l'espèce est déjà présente dans l'herbier personnel de l'enfant pour féliciter la trouvaille sans polluer la collection. |
| 📖 **Contes & Anecdotes IA** | Récits personnalisés et anecdotes amusantes (*fun facts*) rédigés par **Google Gemini** avec un ton adapté aux enfants. |
| 🐾 **Mascotte Vivante « Mossy »** | Petite créature végétale animée sur Canvas qui cligne des yeux, respire, réagit aux caresses et communique ses émotions. |
| 🌺 **Sanctuaire Végétal Évolutif** | Jardin virtuel interactif dont la flore et les ornements se débloquent progressivement au fil des niveaux d'exploration. |
| 🗺️ **Carte Interactive des Trouvailles** | Visualisation géographique sur OpenStreetMap avec un algorithme de dispersion radiale pour éviter le chevauchement des pins au même endroit. |
| 🎒 **Quêtes Quotidiennes** | Défi renouvelé chaque matin (ex: *« Trouve une feuille dentelée »*) basé sur un calcul déterministe par date calendaire. |
| 🎵 **Ambiance Sonore & Haptique** | Boucle musicale relaxante continue avec contrôle silencieux (mute persisté), effets SFX de fête et retours vibratoires. |
| 🌐 **Bilinguisme Intégral (FR / EN)** | Bascule instantanée de la langue dans les paramètres sans redémarrer l'application via les fichiers ARB officiels. |
| 📴 **Résilience Hors-Ligne** | Mode démo et cache local automatique permettant de continuer à explorer même en forêt sans couverture 4G. |

---

## 🎨 Identité Visuelle & Design System

L'interface de Mossy repose sur des teintes végétales chaleureuses favorisant le calme et la concentration :

| Jeton de Couleur | Code Hex | Utilisation dans l'App |
|---|---|---|
| **Sage Green** | `#829B79` | Couleur primaire de la marque, boutons d'action, bordures |
| **Cream** | `#F7F3E9` | Fond principal chaleureux « cozy » |
| **Mint Green** | `#D9E8CF` | Badges de succès, cartes d'accentuation, puces |
| **Butter Yellow** | `#EFCF79` | Étoiles de rareté, points d'expérience (XP), défis |
| **Peach** | `#F5D6C5` | Accents émotionnels, niveau de bonheur de la mascotte |
| **Dark Green** | `#2D3B2D` | Typographie principale à haut contraste et lisibilité |

- **Typographie** : Combinaison de `Fraunces` (serif organique pour les titres) et `Nunito` (sans-serif arrondi pour le corps de texte).
- **Rendu Canvas** : Les graphismes de la mascotte et du jardin sont tracés mathématiquement via `CustomPainter`, garantissant un affichage 60 FPS ultra-net sur toutes les résolutions d'écran sans dépendre de fichiers PNG volumineux.

---

## 🏗️ Architecture du Code Source

Le projet respecte une architecture en couches modulaires et découplées :

```
lib/
├── core/
│   ├── constants/       # Valeurs par défaut, configurations globales
│   ├── router/          # Routage GoRouter avec navigation à 5 onglets persistants
│   ├── theme/           # AppColors, AppTheme, typographies et styles
│   └── widgets/         # Composants d'interface réutilisables (boutons, cartes, dialogue)
├── features/
│   ├── adventures/      # Défis botaniques et quêtes journalières
│   ├── collection/      # Herbier numérique, filtres, recherche et fiches détaillées
│   ├── discovery_map/   # Cartographie interactive OpenStreetMap (flutter_map)
│   ├── explore/         # Scanner caméra, animations de recherche, flux de découverte
│   ├── garden/          # Sanctuaire virtuel vectoriel et état d'évolution
│   ├── home/            # Tableau de bord principal, quête du jour et raccourcis
│   ├── onboarding/      # Visite guidée interactive lors du premier lancement
│   ├── profile/         # Progression en niveaux, statistiques et trophées
│   ├── settings/        # Langue (FR/EN), volume sonore, synchronisation Cloud
│   └── splash/          # Écran d'accueil animé avec la mascotte Mossy
├── l10n/                # Fichiers de localisation ARB (app_fr.arb, app_en.arb)
├── services/            # Couche de services (Supabase, Pl@ntNet, Gemini, Audio, GPS)
└── shared/
    ├── models/          # Entités du domaine immuables (Discovery, UserProfile, etc.)
    ├── providers/       # État applicatif réactif avec Riverpod (StateNotifier)
    └── widgets/mascot/  # Moteur d'animation et de rendu de la mascotte
```

---

## 📐 Modélisation & Diagrammes UML

### 1. Diagramme de Cas d'Utilisation
```mermaid
flowchart LR
    Enfant(("Jeune Explorateur<br/>(Enfant)"))

    subgraph Mossy["SYSTÈME MOSSY (App Mobile)"]
        UC1(["UC1 : Identifier une plante (Photo)"])
        Doublon(["Vérifier doublon & Position GPS"])
        Conte(["Générer conte & Rareté (IA)"])
        UC2(["UC2 : Cultiver jardin & mascotte"])
        UC3(["UC3 : Explorer la carte GPS"])
        UC45(["UC4–5 : Quêtes & Langue"])
        Auth(["S'authentifier (Compte)"])

        UC1 -. "«include»" .-> Doublon
        Doublon -. "«include»" .-> Conte

        UC1 -. "«include»" .-> Auth
        UC2 -. "«include»" .-> Auth
        UC3 -. "«include»" .-> Auth
        UC45 -. "«include»" .-> Auth
    end

    PlantNet["API Pl@ntNet<br/>Vision botanique (30 000 espèces)"]
    Gemini["Google Gemini<br/>Contes & anecdotes enfants"]

    Enfant --- UC1
    Enfant --- UC2
    Enfant --- UC3
    Enfant --- UC45

    UC1 <--> PlantNet
    Conte <--> Gemini
```

### 2. Diagramme de Classes du Domaine
```mermaid
classDiagram
    class UserProfile {
        +String id
        +String displayName
        +String email
        +int level
        +int points
        +int totalDiscoveries
        +addPoints(int pts) void
        +recalculateLevel() int
    }

    class Discovery {
        +String id
        +String plantName
        +String scientificName
        +DiscoveryRarity rarity
        +String story
        +double latitude
        +double longitude
        +isDuplicateOf(String scName) bool
    }

    class GardenState {
        +String userId
        +int gardenLevel
        +double happiness
        +List~String~ unlockedItemIds
        +petMascot() void
        +unlockItem(String id) void
    }

    class DiscoveryRarity {
        <<enumeration>>
        COMMON
        RARE
        LEGENDARY
    }

    UserProfile "1" -- "0..*" Discovery : enregistre >
    UserProfile "1" -- "1" GardenState : entretient >
    Discovery "0..*" -- "1" DiscoveryRarity : possède >
```

### 3. Diagramme de Séquence (Exploration & Découverte d'une plante)
```mermaid
sequenceDiagram
    autonumber
    actor Enfant as Jeune Explorateur
    participant ES as ExploreScreen
    participant DS as DiscoveryService
    participant PN as API Pl@ntNet
    participant GM as Google Gemini AI
    participant DB as Supabase / SQLite

    Enfant->>ES: Prendre une photo de plante
    activate ES
    ES->>DS: identifierPlante(image)
    activate DS
    
    DS->>PN: POST /identify (image)
    activate PN
    PN-->>DS: Résultat botanique (Espèce, Fiabilité > 90%)
    deactivate PN

    DS->>DB: verifierDoublon(userId, scientificName)
    activate DB
    DB-->>DS: Aucun doublon trouvé
    deactivate DB

    DS->>GM: generatePlantStory(nom, rareté)
    activate GM
    GM-->>DS: Conte magique & anecdote enfant
    deactivate GM

    DS->>DB: saveDiscovery(photo, GPS, conte, rareté)
    activate DB
    DB-->>DS: Confirmation enregistrement + XP
    deactivate DB

    DS-->>ES: decouverteValidee(XP, fichePlante)
    deactivate DS

    ES-->>Enfant: Affichage fiche, Animation & Son de fête !
    deactivate ES
```

---

## 🧩 Services & Spécialités Flutter

Pour chaque fonctionnalité clé du projet, l'implémentation répond aux 4 critères techniques :

### 1. Mascotte & Jardin Interactif (`CustomPainter` & `Canvas`)
- **Ce que c'est** : Un mécanisme Flutter de rendu graphique vectoriel temps réel.
- **À quoi ça sert** : Dessiner les expressions faciales de Mossy et la pousse du jardin sans charger des dizaines d'images bitmap.
- **Comment utilisé** : Classes `MascotPainter` et `GardenPainter` qui redessinent les éléments dynamiquement à chaque frame.
- **Ce dont il a besoin** : D'un objet `Canvas`, d'une taille relative (`Size`) et de peintures (`Paint`).

### 2. Animations Organiques (`AnimationController` & `TickerProviderStateMixin`)
- **Ce que c'est** : Un contrôleur de valeurs continues cadencé sur la fréquence physique de l'écran.
- **À quoi ça sert** : Simuler la respiration douce, le clignement des cils et les sauts de Mossy.
- **Comment utilisé** : Courbes non-linéaires (`CurvedAnimation`) pour générer un mouvement naturel qui rassure l'enfant.
- **Ce dont il a besoin** : Du ticker `vsync` pour éviter toute consommation d'énergie quand l'écran est inactif.

### 3. Caméra & Acquisition Photo (`image_picker`)
- **Ce que c'est** : Le plugin d'accès matériel au sous-système de capture photo de l'appareil.
- **À quoi ça sert** : Permettre à l'enfant de photographier les fleurs en balade ou de choisir un cliché existant.
- **Comment utilisé** : Capture déclenchée par un bouton tactile, redimensionnement et compression immédiate pour économiser le réseau mobile.
- **Ce dont il a besoin** : Des permissions `NSCameraUsageDescription` (iOS) et `CAMERA` (Android).

### 4. Carte OpenStreetMap & Anti-Collision (`geolocator`, `flutter_map`, `latlong2`)
- **Ce que c'est** : L'association de la puce GPS native et d'un moteur cartographique OpenStreetMap.
- **À quoi ça sert** : Épingler précisément chaque trouvaille sur une carte interactive.
- **Comment utilisé** : Algorithme de dispersion radiale évitant que plusieurs plantes récoltées au même endroit ne se superposent et deviennent incliquables.
- **Ce dont il a besoin** : De la permission de localisation précise (`ACCESS_FINE_LOCATION`) et d'un accès aux tuiles cartographiques OSM.

### 5. Ambiance Audio & Retour Sensoriel (`audioplayers`, `HapticFeedback`)
- **Ce que c'est** : Le lecteur audio multicanal natif couplé au vibreur physique du téléphone.
- **À quoi ça sert** : Créer une atmosphère apaisante et faire ressentir physiquement le frisson de la découverte.
- **Comment utilisé** : Boucle musicale continue avec mode silencieux (mute persisté localement en `SharedPreferences`), sons SFX de victoire et impulsions haptiques au moment de la reconnaissance.
- **Ce dont il a besoin** : Des décodeurs audio de l'OS (`AVAudioPlayer` sous iOS / `MediaPlayer` sous Android).

---

## 🚀 Installation & Lancement Local

### 1. Prérequis
- [Flutter SDK](https://docs.flutter.dev/get-started/install) (`>= 3.5.0`)
- [Dart SDK](https://dart.dev) (`>= 3.5.0`)
- Xcode (pour macOS / build iOS) ou Android Studio (pour build Android)
- Git

### 2. Cloner le Projet
```bash
git clone https://github.com/your-username/mossy.git
cd mossy
flutter pub get
```

### 3. Configuration de l'Environnement (`.env`)
Créez un fichier `.env` à la racine du projet (ou copiez `.env.example`) :
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_ANON_KEY=your-anon-key
PLANTNET_API_KEY=your-plantnet-api-key
GEMINI_API_KEY=your-gemini-api-key
```
> **Note** : Si aucune clé n'est renseignée, Mossy s'exécute automatiquement en **Mode Démo Résilient** : toutes les vues, découvertes et quêtes fonctionnent avec des données locales simulées.

### 4. Lancer l'Application
```bash
# Sur simulateur ou appareil physique iOS
flutter run -d ios

# Sur émulateur ou smartphone Android
flutter run -d android

# Sur navigateur Web (Chrome)
flutter run -d chrome
```

---

## ☁️ Configuration Backend & Supabase

Le dossier `supabase/` contient toutes les migrations SQL et fonctions serveur nécessaires :

1. **Migrations PostgreSQL** :
   ```bash
   supabase db push
   ```
2. **Tables principales** :
   - `profiles` : Données utilisateurs, niveau, XP, date de création.
   - `discoveries` : Liste des plantes scannées, géolocalisation, URL photo, récit Gemini.
   - `garden_states` : Niveau du jardin, bonheur de la mascotte, éléments débloqués.
   - `achievements` / `quests` : Progression des défis quotidiens et badges.
3. **Sécurité Row Level Security (RLS)** :
   Chaque utilisateur n'a accès en lecture et écriture qu'à ses propres découvertes et son profil.
4. **Buckets Storage** :
   - `discovery-photos` : Stockage public / authentifié pour les clichés de terrain.

---

## 🧪 Tests & Intégration Continue (CI/CD)

### Analyse Statique & Tests Unitaires
```bash
# Vérifier l'absence d'erreurs ou d'avertissements de syntaxe
flutter analyze

# Exécuter l'ensemble de la suite de tests automatisés
flutter test
```

### Pipeline GitHub Actions (`build_artifacts.yml`)
À chaque push sur la branche `main` :
1. Les vérifications statiques et tests unitaires sont validés sur Ubuntu.
2. Un binaire **Android APK Release** (`app-release.apk`) est compilé.
3. Un paquet **iOS IPA Release** (`mossy-release.ipa`) est généré sur machine macOS et rendu disponible en téléchargement.

Pour tester l'IPA directement sur un iPhone physique :
- Installation via [Sideloadly](https://sideloadly.io/), [AltStore](https://altstore.io/) ou [TrollStore](https://github.com/opa334/TrollStore).

---

## 📊 Présentation Universitaire (PowerPoint)

Une présentation PowerPoint officielle de soutenance universitaire a été générée au format 16:9 dans le projet :
- Fichier de présentation : [`Mossy_Presentation_FR.pptx`](Mossy_Presentation_FR.pptx)
- Script d'automatisation : [`tool/generate_presentation.py`](tool/generate_presentation.py)
- **Thème visuel** : *Cyber-Nature Dark Studio 2026* avec cartes en verre fumé (*glassmorphism*), bordures néon émeraude, cyan, ambre et violet, animations d'entrée et transitions cinématiques natives PowerPoint.

---

## 📑 Rapport Académique LaTeX (Overleaf)

Un rapport technique complet de 26 pages conforme aux normes académiques de l'**EIDIA** et de l'**UEMF** a été rédigé et validé par compilation locale :
- **Fichier source LaTeX** : [`latex_report/main.tex`](latex_report/main.tex)
- **Document compilé (PDF)** : [`latex_report/main.pdf`](latex_report/main.pdf)
- **Archive prête pour Overleaf** : [`Mossy_Rapport_LaTeX_Overleaf.zip`](Mossy_Rapport_LaTeX_Overleaf.zip) *(importation 1-clic avec logos officiels UEMF/EIDIA et illustrations)*
- **Structure** :
  - Page de garde institutionnelle EIDIA / UEMF (Filière Full Stack & Multimédia, Module Advanced Mobile Development)
  - Remerciements à l'encadrant (Pr. OUANAN Mohammed)
  - Résumé en français et Abstract en anglais
  - Modélisation UML vectorielle (TikZ) : Cas d'utilisation, Classes, Séquences
  - Architecture détaillée, implémentation Flutter (CustomPainter, animations, capteurs natifs), tests et perspectives.

---

## 📄 Licence

Ce projet est distribué sous licence **MIT**. Voir le fichier [LICENSE](LICENSE) pour plus d'informations.

Explorez, apprenez et prenez soin de la nature ! 🌿🐾