"""Read the recipe table and the extra terms file."""

import csv
import re

INGREDIENT_COLUMNS = ["Parts", "Accents"]
TERM_COLUMNS = ["Cocktail", "Parts", "Accents", "Garnish", "Glass", "Method"]
AMOUNT = re.compile(r"\s*\([^)]*\)")


def read_recipes(path):
    """Return one dict per row of the recipe CSV file."""
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def terms_in_columns(recipes, columns):
    """Return every distinct term in the given columns of the recipes, in alphabetical order."""
    terms = []
    for recipe in recipes:
        for column in columns:
            terms += _terms_in(recipe[column])
    return distinct_sorted(terms)


def recipe_terms(recipes):
    return terms_in_columns(recipes, TERM_COLUMNS)


def _terms_in(cell):
    names = (AMOUNT.sub("", item).strip() for item in cell.split(","))
    return [name for name in names if name]


def distinct_sorted(terms):
    distinct = {}
    for term in terms:
        distinct.setdefault(term.casefold(), term)
    return sorted(distinct.values(), key=str.casefold)


def read_extra_terms(path):
    """Return the terms and the relations listed in the extra terms file."""
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    terms = [row["term"] for row in rows if row["type"] == "term"]
    relations = [row["term"] for row in rows if row["type"] == "relation"]
    return terms, relations
