# Agent IA documentaire — réponses sourcées sur vos documents

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com*

---

## Français

### Ce que démontre ce projet

Les champs **AI Agents** et **Prompt & Context Engineering** de la cartographie des compétences Syntropie : construire un agent qui répond à des questions sur un corpus documentaire fermé, **avec des citations vérifiables** pour chaque affirmation.

L'agent est volontairement *extractif* : il ne génère aucun texte de son cru. Il retrouve les passages pertinents (index TF-IDF en bibliothèque standard), sélectionne les phrases qui répondent à la question et les rend avec leur source exacte — fichier et numéro de passage. Chaque réponse peut donc être auditée jusqu'à sa source.

### Architecture

```
agent-ia-documentaire/
├── agent/
│   ├── index.py   # indexation TF-IDF, découpage en passages, recherche cosinus
│   └── qa.py      # composition extractive + gabarit de prompt (context engineering)
├── cli.py         # interface en ligne de commande (ask / search / prompt)
├── api.py         # API HTTP optionnelle (FastAPI)
├── data/exemples/ # corpus de démonstration (3 documents sur Syntropie)
└── tests/         # tests unitaires (unittest, bibliothèque standard)
```

Le **gabarit de prompt** (`agent/qa.py`, commande `prompt`) montre le branchement d'un modèle de langage génératif : le contexte est borné aux passages retrouvés et la citation y est obligatoire. C'est le pattern que Syntropie déploie dans son offre d'automatisation pour structures culturelles.

### Utilisation

Aucune dépendance pour le moteur et le CLI (Python 3.10+) :

```bash
python cli.py --docs data/exemples ask "Quels sont les prix de l'offre automatisation ?"
python cli.py --docs data/exemples search "portage salarial"
python cli.py --docs data/exemples prompt "Comment les missions sont-elles facturées ?"
python cli.py --docs data/exemples ask "Qu'est-ce que Syntropie ?" --json
```

API HTTP optionnelle :

```bash
pip install -r requirements.txt
uvicorn api:app --reload
# http://127.0.0.1:8000/ask?q=Qu'est-ce que Syntropie ?
```

Tests :

```bash
python -m unittest discover -s tests -v
```

Pointez `--docs` sur n'importe quel dossier de fichiers `.txt` ou `.md` pour indexer votre propre corpus : archives d'institution, documentation produit, fonds documentaire d'artiste.

---

## English

### What this project demonstrates

The **AI Agents** and **Prompt & Context Engineering** fields of Syntropie's skills map: an agent that answers questions over a closed document corpus, **with verifiable citations** for every statement.

The agent is deliberately *extractive*: it generates no text of its own. It retrieves the relevant passages (a standard-library TF-IDF index), selects the sentences that answer the question, and returns them with their exact source — file name and passage number. Every answer can be audited back to its source.

### Layout

- `agent/index.py` — TF-IDF indexing, passage splitting, cosine search
- `agent/qa.py` — extractive answer composition + the prompt template (context engineering)
- `cli.py` — command-line interface (`ask` / `search` / `prompt`)
- `api.py` — optional HTTP API (FastAPI)
- `data/exemples/` — demo corpus (3 documents about Syntropie)
- `tests/` — unit tests (standard-library unittest)

### Usage

No dependencies for the engine and CLI (Python 3.10+):

```bash
python cli.py --docs data/exemples ask "What are the automation offer prices?"
python -m unittest discover -s tests -v
```

The prompt template (`prompt` command) shows how a generative LLM plugs in: the context is bounded to the retrieved passages and citation is mandatory — the pattern Syntropie deploys in its automation offer for cultural organisations.

---

*Syntropie — agence de production et d'ingénierie culturelle, Paris. Art, science, technologie, philosophie en transversalité.*
