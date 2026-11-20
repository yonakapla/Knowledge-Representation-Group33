# Cocktail recipes we follow

The rules for which cocktails and recipes the knowledge base uses, and why a recipe follows one source over another.

## Rules

- A cocktail has one or more equal parts. A single-part cocktail counts.
- An accent is a dash, teaspoon, cube, rinse or top, never a measured fraction of a part.
- A cocktail qualifies if at least one named source gives it in this form. That source is the one recorded here.
- Garnishes are harmonized: orange slice, peel, twist and zest are all "orange garnish"; the same for lemon. Every garnish name ends in "garnish" (olive garnish, cherry garnish), as in the ontology.

## Recipes

The recipes are in [`data/recipes.csv`](../data/recipes.csv), one row per cocktail.
Parts, accents and garnishes are comma-separated inside a cell; an accent keeps its amount in brackets, such as `soda water (splash)`. An empty cell means none, except in the source column, where it means not yet found. 
The full term list, [`data/terms.csv`](../data/terms.csv).

## Notes on individual recipes

- **Hanky Panky:** IBA gives 45 ml gin, 45 ml sweet vermouth and 7.5 ml Fernet. The measured Fernet does not fit the accent rule, so the Savoy version is followed: two dashes of Fernet, half Italian vermouth, half dry gin. The Savoy shakes it; IBA and Difford's Guide stir it. Read through the transcription in Difford's Guide.
- **50/50 Martini:** Difford's Guide has no bitters and garnishes with an olive. Other versions add a dash of orange bitters and a lemon garnish.
- **Milano-Torino:** Campari Academy says "rocks glass", which we record as old fashioned glass.
- **Negroni Sbagliato:** Difford's Guide measures the prosecco at 2 oz. Campari Academy gives it as a top, which is the version followed.
- **Bijou:** Difford's Guide today is about 45 ml gin, 30 ml vermouth and 22.5 ml Chartreuse. The 1900 recipe is equal thirds.
- **Blood and Sand:** Difford's own version changes the ratios. The 1930 recipe is equal quarters.
- **Contessa:** Difford's Guide names a "bittersweet orange-red aperitivo" and does not say Aperol.
- **Alexander and Grasshopper:** IBA uses brown crème de cacao in the first and white in the second. We treat crème de cacao as one term.
- **Old Pal:** the Cocktail Codex (p. 90) gives 1½ oz rye, ¾ oz dry vermouth and ¾ oz Campari, which is not equal parts. The 1930 recipe is equal thirds and names Canadian whisky, not rye.
- **Old-Fashioned:** the Cocktail Codex classic recipe is followed: a sugar cube, two dashes of Angostura bitters and 2 oz bourbon. IBA allows bourbon or rye, adds dashes of water and garnishes with orange and a cherry. The Codex's own improved version uses a teaspoon of Demerara syrup and two bitters.
- **Sazerac:** the Cocktail Codex (p. 33) splits the base into 1½ oz rye and ½ oz cognac, which is two unequal parts. IBA uses cognac alone. In both, the lemon garnish is expressed over the drink and discarded.
- **Carajillo:** shaken and served in an old fashioned glass, as in the ontology. No source is recorded yet.
- **Negroni:** the Cocktail Codex (p. 89) describes it as an equal-parts combination and serves it over one large ice cube.

## Sources

- IBA official cocktails: https://iba-world.com/cocktails/all-cocktails/
- Difford's Guide: https://www.diffordsguide.com/cocktails
- Campari Academy, Negroni Sbagliato: https://campariacademy.com/en-us/training/recipes/negroni-sbagliato
- Death & Co, Kingston Negroni: https://www.deathandcompanymarket.com/blogs/recipes/kingston-negroni-cocktail-recipe
- Bar Vademecum, Final Ward: https://bar-vademecum.eu/final-ward/
- Day, A., Fauchald, N., Kaplan, D.: Cocktail Codex. Ten Speed Press (2018)
