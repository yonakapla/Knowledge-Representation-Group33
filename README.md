# Equal Parts: A Knowledge Base of Equal-Parts Cocktails

[![Python](https://img.shields.io/badge/python-%E2%89%A53.11-blue.svg)](https://www.python.org/)
[![OWL 2](https://img.shields.io/badge/OWL%202-SRQ-8a2be2.svg)](https://www.w3.org/TR/owl2-overview/)
[![HermiT](https://img.shields.io/badge/reasoner-HermiT%201.4.3-orange.svg)](http://www.hermit-reasoner.com/)
[![Nemo](https://img.shields.io/badge/Datalog-Nemo%200.10.1-green.svg)](https://github.com/knowsys/nemo)

A knowledge base of 25 cocktails whose main ingredients are poured in equal amounts, formalized twice: once as an OWL ontology and once as a Datalog program. Both versions answer the same competency questions, so the two formalisms can be compared on what they can express, how they handle missing information, and how fast they reason.

This repository is the project for the Knowledge Representation course at the Vrije Universiteit Amsterdam.

## Overview

Because every recipe uses equal parts, a cocktail can be represented as a set of ingredients, with no quantities or ratios. Each recipe has three kinds of components:

- **Parts**: the main ingredients, poured in equal amounts (gin, Campari, sweet vermouth).
- **Accents**: small additions such as a dash of bitters, a sugar cube or a splash of soda water.
- **Garnishes**: decoration. A cocktail can be made without its garnish, but not without its parts and accents.

Every ingredient and garnish is linked to the raw material it is made from, so properties such as "contains citrus" or "contains dairy" follow from the recipe rather than being stated by hand.

The two formalizations treat missing information in opposite ways:

| | OWL ontology | Datalog program |
|---|---|---|
| Assumption | Open world: what is not entailed is unknown | Closed world: what is not derived is false |
| Recipes | Classes with partial definitions and closure axioms | Facts |
| Reasoning about absence | Closure axioms and disjoint ingredient kinds | Stratified negation |
| Expressivity | Within the description logic SRQ |  stratified negation and inequality |
| Reasoner | HermiT (through owlapy) | Nemo |

## Features

- 🍸 **25 recipes** from the IBA list, the Cocktail Codex, Difford's Guide, the Campari Academy and historical bar books. The sources and every choice between versions are documented in [`docs/cocktails.md`](docs/cocktails.md).
- 🦉 **OWL ontology** with a transitive `madeFrom`, a role hierarchy under `hasIngredient`, role chains into `contains`, functional roles and a qualified number restriction.
- 📜 **Datalog program** of facts, rules and queries, split into hierarchy, materials, preparation, inventory and similarity.
- ❓ **16 competency questions** about ingredients, preparation, what a bar can make, and families of similar cocktails, with expected answers in [`datalog/expected_answers.csv`](datalog/expected_answers.csv).
- 🧾 **Bar inventories** as separate files, so the same knowledge base can be queried for different bars.
- ⏱️ **Timing scripts** that run each reasoner 15 times per inventory and save both the answers and the times.

## Competency Questions

| # | Question | OWL | Datalog |
|---|---|:---:|:---:|
| 1 | Which cocktails contain a given ingredient, e.g. Campari? | ✓ | ✓ |
| 2 | Which cocktails contain no spirit? | ✓ | ✓ |
| 3 | Which cocktails have a part of a given kind, e.g. a spirit? | ✓ | ✓ |
| 4 | Which cocktails contain a given allergen, such as dairy? | ✓ | ✓ |
| 5 | Which cocktails contain citrus juice? | ✓ | ✓ |
| 6 | Which cocktails are prepared by a given method, e.g. shaking? | ✓ | ✓ |
| 7 | Which cocktails are served in a given glass, e.g. a stemmed one? | ✓ | ✓ |
| 8 | Which cocktails need a given tool, such as a shaker? | ✓ | ✓ |
| 9 | I have gin, Campari and sweet vermouth. What can I make? | ✓ | ✓ |
| 10 | I can make a Negroni and an Americano. What else can I make? | | ✓ |
| 11 | With the bar of question 9, what more can I make if I add soda water? | ✓ | ✓ |
| 12 | I have gin and sweet vermouth. What do I need for a Bijou? | | ✓ |
| 13 | I have no shaker. What can I make? | ✓ | ✓ |
| 14 | Which cocktails share two parts with the Negroni? | ✓ | ✓ |
| 15 | Which cocktails have the Milano-Torino's parts, but other accents? | ✓ | ✓ |
| 16 | Which cocktails belong to a given family of the Cocktail Codex? | ✓ | ✓ |

Questions 10 and 12 ask for the parts of a specific cocktail. The ontology models ingredients as classes, not individuals, so it cannot list them.

## Requirements

- **Python** ≥ 3.11
- **Java** 17, for HermiT
- **[Nemo](https://github.com/knowsys/nemo)** 0.10.1, the `nmo` command-line tool
- **[owlapy](https://github.com/dice-group/owlapy)** 1.6.7, listed in [`requirements.txt`](requirements.txt)

To browse or edit the ontology, open it in [Protégé](https://protege.stanford.edu/) or [WebProtégé](https://webprotege.stanford.edu/).

## Installation and Running

1. Clone the repository.

```bash
git clone git@github.com:yonakapla/Knowledge-Representation-Group33.git
cd Knowledge-Representation-Group33
```

2. Create a virtual environment and install the Python dependencies.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

3. Install Nemo by following the instructions on its [GitHub page](https://github.com/knowsys/nemo), and check that `nmo --version` works.

4. Point `JAVA_HOME` at a Java 17 installation. With Homebrew on macOS:
   (Assumes installation via brew)
```bash
export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home
```

### Run the Datalog program

Each file in `datalog/bars/` ending in `_full.rls` is the complete program for one inventory: facts, rules, queries and the bar. `no_bar.rls` is the program without an inventory. To answer the questions for one bar:

```bash
nmo datalog/bars/q9_full.rls --export-dir answers/q9
```

Nemo writes one CSV file per answer table into the export directory. The program can also be pasted into the [Nemo web app](https://tools.iccl.inf.tu-dresden.de/nemo/).

### Run the OWL ontology

Open [`collection/urn_webprotege_ontology_ff9165d0-6fa0-49b2-8ad8-c87786769813.owl`](collection/urn_webprotege_ontology_ff9165d0-6fa0-49b2-8ad8-c87786769813.owl) in Protégé and start HermiT. Each competency question is a defined class, such as `SpiritFreeCocktail` or `Makeable`; its answers appear as its subclasses in the inferred hierarchy. To answer the availability questions, also open a bar from [`collection/bars/`](collection/bars/), which adds the bar's ingredients as `InStock`.

### Reproduce the timings

```bash
.venv/bin/python scripts/run_nemo.py
.venv/bin/python scripts/run_hermit.py
```

Each script runs its reasoner 15 times per inventory and only times the reasoning step: Nemo's own reported reasoning time, and HermiT's classification of the already loaded ontology. The scripts overwrite the answers in `results/` and the times in `results/datalog/times.csv` and `results/hermit/times.csv`. The first run of every inventory includes start-up costs, so we leave it out and report the median of the remaining 14.

### Regenerate the report tables

```bash
.venv/bin/python scripts/make_report_tables.py --recipes data/recipes.csv --extra-terms data/extra_terms.csv --terms data/terms.csv --output-directory report/tables
```

This writes the term list and the LaTeX tables of terms and recipes. [`scripts/make_cards.py`](scripts/make_cards.py) prints the same terms as cards for sorting by hand.

## Repository Structure

```
.
├── collection/                     # OWL ontology, exported from WebProtégé
│   ├── urn_webprotege_ontology_…owl #   The ontology
│   └── bars/                       #   Inventories for questions 9 and 11, as InStock axioms
├── data/                           # Source tables
│   ├── recipes.csv                 #   One recipe per row
│   ├── terms.csv                   #   All terms of the domain, by type
│   └── extra_terms.csv             #   Terms that are not in a recipe
├── datalog/                        # Datalog program for Nemo
│   ├── facts/                      #   Recipes, ingredient kinds, raw materials
│   ├── rules/                      #   Hierarchy, materials, preparation, inventory, similarity
│   ├── queries/                    #   One query per answer table
│   ├── bars/                       #   Inventories, and the full program for each
│   └── expected_answers.csv        #   Expected answer for every question and bar
├── docs/
│   └── cocktails.md                # Recipe rules and the choice of sources
├── results/
│   ├── datalog/                    #   Nemo answers per bar, and times.csv
│   ├── hermit/                     #   Inferred hierarchy per bar, and times.csv
│   └── owl/                        #   Inferred hierarchies exported from Protégé
├── scripts/
│   ├── run_nemo.py                 #   Runs and times Nemo on every bar
│   ├── run_hermit.py               #   Runs and times HermiT on every bar
│   ├── timing.py                   #   Shared timing helpers
│   ├── recipe_table.py             #   Reads the recipe and term tables
│   ├── make_report_tables.py       #   Writes the LaTeX tables of the report
│   └── make_cards.py               #   Writes printable term cards
└── requirements.txt
```

## Inventories

| Bar | Contents | Used by |
|---|---|---|
| `none` | No inventory | Questions 1–8 and 13–16 |
| `q9` | Gin, Campari, sweet vermouth | Question 9 |
| `q10` | Can make a Negroni and an Americano | Question 10 (Datalog only) |
| `q11` | The q9 bar plus soda water | Question 11 |
| `q12` | Gin and sweet vermouth | Question 12 (Datalog only) |

Every question about a bar assumes the inventory is complete: whatever it does not list is out of stock.
