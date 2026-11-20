"""Make the term list and the LaTeX tables of the report from the recipes and the extra terms file."""

import argparse
import csv
from pathlib import Path

from recipe_table import INGREDIENT_COLUMNS, read_extra_terms, read_recipes, recipe_terms, terms_in_columns

RECIPE_COLUMNS = ["Cocktail", "Parts", "Accents", "Garnish", "Glass", "Method"]
LATEX_SPECIAL = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "$": r"\$"}

TERMS_TABLE = r"""\begin{table}
\caption{Terms of the cocktail domain, by type.}\label{tab:terms-by-type}
\footnotesize
\begin{tabular}{@{}L{0.2\textwidth}L{0.76\textwidth}@{}}
\hline
\textbf{Type} & \textbf{Terms} \\
\hline
%s
\hline
\end{tabular}
\end{table}
"""

RECIPES_TABLE = r"""\begin{table}
\caption{Recipes in the knowledge base.}\label{tab:recipes}
\scriptsize
\setlength{\tabcolsep}{2pt}
\begin{tabular}{@{}L{0.16\textwidth}L{0.21\textwidth}L{0.16\textwidth}L{0.13\textwidth}L{0.16\textwidth}L{0.10\textwidth}@{}}
\hline
%s \\
\hline
%s
\hline
\end{tabular}
\end{table}
"""


def escape(text):
    return "".join(LATEX_SPECIAL.get(character, character) for character in text)


def term_groups(recipes, extra_terms, relations):
    """Return (type, terms) pairs in the order they appear in the report."""
    return [
        ("Cocktails", terms_in_columns(recipes, ["Cocktail"])),
        ("Ingredients", terms_in_columns(recipes, INGREDIENT_COLUMNS)),
        ("Garnishes", terms_in_columns(recipes, ["Garnish"])),
        ("Glasses", terms_in_columns(recipes, ["Glass"])),
        ("Methods", terms_in_columns(recipes, ["Method"])),
        ("General terms", _without(extra_terms, recipe_terms(recipes))),
        ("Relations", list(relations)),
    ]


def _without(terms, excluded):
    excluded_keys = {term.casefold() for term in excluded}
    return [term for term in terms if term.casefold() not in excluded_keys]


def term_rows(groups):
    return [(kind, term) for kind, terms in groups for term in terms]


def write_terms_csv(groups, path):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["type", "term"])
        writer.writerows(term_rows(groups))


def terms_table(groups):
    rows = [f"{kind} ({len(terms)}) & {escape(', '.join(terms))} \\\\" for kind, terms in groups]
    return TERMS_TABLE % "\n".join(rows)


def recipes_table(recipes):
    header = " & ".join(rf"\textbf{{{column}}}" for column in RECIPE_COLUMNS)
    rows = [" & ".join(escape(recipe[column]) for column in RECIPE_COLUMNS) + r" \\" for recipe in recipes]
    return RECIPES_TABLE % (header, "\n".join(rows))


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recipes", type=Path, required=True, help="CSV file with one recipe per row")
    parser.add_argument("--extra-terms", type=Path, required=True, help="CSV file with columns term,type")
    parser.add_argument("--terms", type=Path, required=True, help="CSV file to write with columns type,term")
    parser.add_argument("--output-directory", type=Path, required=True, help="Directory for the .tex files")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    recipes = read_recipes(arguments.recipes)
    extra_terms, relations = read_extra_terms(arguments.extra_terms)
    groups = term_groups(recipes, extra_terms, relations)
    write_terms_csv(groups, arguments.terms)
    print(f"written {arguments.terms}")
    arguments.output_directory.mkdir(parents=True, exist_ok=True)
    tables = {
        "terms.tex": terms_table(groups),
        "recipes.tex": recipes_table(recipes),
    }
    for name, table in tables.items():
        (arguments.output_directory / name).write_text(table, encoding="utf-8")
        print(f"written {arguments.output_directory / name}")


if __name__ == "__main__":
    main()
