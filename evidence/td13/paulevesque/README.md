# TD13 - paulevesque

La CI (`ci.yml` : lint puis test) et le tag automatique (`release.yml` + `scripts/next_version.sh`)
sont ceux mergés dans #27 à #29. J'ai protégé la branche `main` (pull request obligatoire,
checks `lint` et `test` exigés), puis j'ai rejoué le scénario de validation avec mes propres PR.

## 01_merge_blocked_pr44.png

Pull Request #44 `fix: wrong result in max close` (scénario de validation, PR 4).

- `lint` est vert, `test` est rouge (`calculate_max_close` cassé volontairement).
- `lint` et `test` sont marqués **Required** par la protection de la branche `main`.
- Aucun bouton de merge n'est proposé : le merge est bloqué et aucun tag n'est créé.

## Scénario de validation

| # | PR | Titre | Résultat |
|---|----|-------|----------|
| 1 | #42 | `feat: add max close function` | tag `1.2.0` (MINOR) |
| 2 | #43 | `fix: raise ValueError on empty max close` | tag `1.2.1` (PATCH) |
| 3 | cette PR | `docs: add TD13 evidence for paulevesque` | pas de tag, le job `tag` est ignoré |
| 4 | #44 | `fix: wrong result in max close` | `lint` vert, `test` rouge, merge bloqué, aucun tag |

- #42 ajoute `calculate_max_close` dans `src/analytics.py` (une boucle `for` qui garde le plus
  grand cours de clôture) et un test sur le cas nominal.
- #43 fait lever une `ValueError` à `calculate_max_close([])` au lieu d'une `IndexError`,
  et ajoute un test avec `pytest.raises(ValueError)`.
- #44 remplace `>` par `<` dans `calculate_max_close` : la fonction renvoie le minimum.
  Le log du job `test` donne
  `FAILED tests/test_analytics.py::test_calculate_max_close_nominal - assert 100.0 == 110.0` :
  valeur attendue `110.0`, valeur obtenue `100.0`.
- Pour chaque merge, l'onglet Actions montre `ci / lint` → `ci / test` → `version` → `tag`.

## Mes autres PR du TD13

| PR | Titre | Résultat |
|----|-------|----------|
| #34 | `test: simplify unit tests` | tests réécrits avec une fixture (`prix_aapl`) et un `parametrize`, pas de tag |
| #35 | `feat!: change a function signature` | bonus : `calculate_average_close(prices)` devient `calculate_average(prices, field)`, tag `v1.0.0` (MAJOR) |

## Réponses aux questions

**Question 1.** La CI doit seulement vérifier le code, pas le modifier. `ruff format .` réécrirait
les fichiers sur la machine de GitHub, ces changements seraient perdus et le job serait toujours
vert. `ruff format --check .` échoue si un fichier est mal formaté : on doit donc lancer
`ruff format .` en local et commiter.

**Question 2.** pytest lance seulement les fonctions dont le nom commence par `test_`.
`check_result()` n'est jamais exécutée : la CI est verte mais ce test ne vérifie rien.

**Question 3.** Par défaut, `actions/checkout` ne télécharge que le dernier commit, sans les tags.
Le script a besoin du dernier tag et des messages de commit depuis ce tag pour calculer la
version suivante : il faut tout l'historique (`fetch-depth: 0`). Le lint et les tests n'ont
besoin que du code du dernier commit.

**Question 4.** Avec `uses:`, la CI fait partie du workflow de release, et `needs: ci` oblige
`version` et `tag` à attendre que le lint et les tests soient verts. Si `ci.yml` tournait seul sur
`main`, la release ne pourrait pas attendre son résultat (on pourrait taguer du code cassé) et la
CI tournerait deux fois.
