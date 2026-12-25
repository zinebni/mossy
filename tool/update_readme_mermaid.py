import os

readme_path = 'README.md'

with open(readme_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = '## 📐 Modélisation & Diagrammes UML'
end_marker = '## 🧩 Services & Spécialités Flutter'

new_uml = """## 📐 Modélisation & Diagrammes UML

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

"""

part1 = content.split(start_marker)[0]
part2 = content.split(end_marker)[1]
new_content = part1 + new_uml + end_marker + part2

with open(readme_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("README updated successfully with valid Mermaid diagrams.")
