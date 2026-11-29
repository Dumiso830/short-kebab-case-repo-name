import pytest
from conventional_commits_linter import run
def test_lint():
    assert run() == 0
pytest