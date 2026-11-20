"""Make printable term cards from the recipe table and the extra terms file."""

import argparse
import html
from pathlib import Path

from recipe_table import distinct_sorted, read_extra_terms, read_recipes, recipe_terms

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Term cards</title>
<style>
  @page {{ size: A4; margin: 10mm; }}
  body {{ margin: 0; font-family: Helvetica, Arial, sans-serif; }}
  .sheet {{ display: grid; grid-template-columns: repeat(3, 1fr); }}
  .card {{
    height: 33mm; display: flex; align-items: center; justify-content: center;
    text-align: center; padding: 0 4mm; font-size: 16pt;
    border: 0.3mm dashed #888; break-inside: avoid;
  }}
  .relation {{ font-style: italic; border-style: solid; }}
</style>
</head>
<body>
<div class="sheet">
{cards}
</div>
</body>
</html>
"""


def render_cards(terms, relations):
    cards = [_card("term", term) for term in terms]
    cards += [_card("relation", relation) for relation in relations]
    return PAGE.format(cards="\n".join(cards))


def _card(kind, text):
    return f'<div class="card {kind}">{html.escape(text)}</div>'


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recipes", type=Path, required=True, help="CSV file with one recipe per row")
    parser.add_argument("--extra-terms", type=Path, required=True, help="CSV file with columns term,type")
    parser.add_argument("--output", type=Path, required=True, help="HTML file to write")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    recipes = read_recipes(arguments.recipes)
    extra_terms, relations = read_extra_terms(arguments.extra_terms)
    terms = distinct_sorted(recipe_terms(recipes) + extra_terms)
    arguments.output.parent.mkdir(parents=True, exist_ok=True)
    arguments.output.write_text(render_cards(terms, relations), encoding="utf-8")
    print(f"{len(terms)} terms and {len(relations)} relations written to {arguments.output}")


if __name__ == "__main__":
    main()
