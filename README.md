# Conventional Commits linter

Checks a commit message against Conventional Commits and can fix common slips. No dependencies.

```sh
pip install .
commitlint-py "feat(parser): read arrays"
commitlint-py --fix "Fix:  align button."
```

## Test

```sh
pip install pytest
pytest -q
```
