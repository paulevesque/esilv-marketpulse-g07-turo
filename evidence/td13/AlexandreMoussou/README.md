# TD13 - AlexandreMoussou

La CI (`ci.yml` : lint puis test) et le tag automatique (`release.yml` + `scripts/next_version.sh`)
sont ceux mergés dans #27 à #29. J'ai rejoué le scénario de validation avec mes propres PR.

## Scénario de validation

| # | PR | Titre | Résultat |
|---|----|-------|----------|
| 1 | #37 | `feat: add daily returns function` | tag `v1.1.0` (MINOR) |
| 2 | #38 | `fix: raise ValueError on empty period return` | tag `v1.1.1` (PATCH) |
| 3 | cette PR | `docs: add TD13 evidence for AlexandreMoussou` | pas de tag, le job `tag` est ignoré |
| 4 | #39 | `fix: wrong result in a function` | `lint` vert, `test` rouge, merge bloqué, fermée sans tag |

- #37 ajoute `calculate_daily_returns` dans `src/analytics.py` et 2 tests (valeurs connues, un seul prix).
- #38 fait lever un `ValueError` à `calculate_period_return([])` au lieu d'un `IndexError`, et ajoute 1 test.
- #39 remplace `- 1` par `+ 1` dans `calculate_daily_returns`. Le log du job `test` donne
  `FAILED tests/test_analytics.py::test_calculate_daily_returns_valeurs_connues` :
  valeur attendue `[5.0, 4.76]`, valeur obtenue `[205.0, 204.76]`.
- Pour chaque merge, l'onglet Actions montre `ci / lint` → `ci / test` → `version` → `tag`.

Tags créés par `github-actions[bot]` : `v0.1.0`, `v0.2.0`, `v0.2.1`, `v1.0.0`, `v1.1.0`, `v1.1.1`.

## Réponses aux questions

**Question 1.** `ruff format .` réécrit les fichiers. En CI, ces modifications seraient perdues
avec la machine virtuelle et le job resterait vert. `ruff format --check .` ne modifie rien : il
échoue si un fichier n'est pas formaté, ce qui oblige à formater en local et à commiter le résultat.
(Un `import os` inutilisé fait échouer `ruff check` avec la règle `F401`.)

**Question 2.** pytest ne collecte que les fonctions dont le nom commence par `test_`.
`check_result()` n'est donc jamais exécutée : la CI est verte alors que rien n'est vérifié.

**Question 3.** `actions/checkout` ne récupère par défaut que le dernier commit, sans tags. Le job
`version` doit lire le dernier tag (`git describe`) et les messages de commit depuis ce tag ; il lui
faut tout l'historique. Lint et tests n'ont besoin que des fichiers du commit courant.

**Question 4.** `uses:` rejoue exactement la même CI (une seule définition à maintenir) et permet
d'écrire `needs: ci` : le tag n'est créé que si lint et tests sont verts sur `main`. Si `ci.yml`
tournait séparément sur `main`, ce serait un autre workflow : `release.yml` ne pourrait pas attendre
son résultat, et la CI tournerait deux fois.

## Captures d'écran

- `01_tags.png` : Code → Tags, tous les tags créés par le pipeline (`1.1.2` est le premier sans `v`).
- `02_release_run_pr37.png` : run Release du merge de #37, `ci / lint` → `ci / test` → `version` → `tag`.
- `03_ci_failed_pr39.png` : CI de #39, `lint` vert et `test` rouge.
- `04_pr39_closed.png` : #39 fermée sans merge, aucun tag créé.
