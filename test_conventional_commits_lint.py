from conventional_commits_linter import fix, lint, run


def test_accepts_a_good_message():
    assert lint("feat(parser)!: read arrays\n\nDetails.") == []


def test_reports_problems():
    assert lint("added stuff")
    assert lint("feature: x") == ["unknown type 'feature'"]
    assert lint("fix: x\nbody") == ["leave a blank line after the first line"]


def test_fixes_common_slips():
    assert fix("Fix (ui) :  Align button.\nbody") == "fix(ui): Align button\n\nbody"


def test_run_returns_an_exit_code():
    assert run(["docs: update readme"]) == 0
    assert run(["nonsense"]) == 1
    assert run(["--fix", "Docs:update readme"]) == 0
