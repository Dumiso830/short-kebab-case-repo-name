from setuptools import setup

setup(
    name="conventional-commits-linter",
    version="1.0",
    description="Lints commit messages against Conventional Commits",
    py_modules=["conventional_commits_linter"],
    entry_points={"console_scripts": ["commitlint-py=conventional_commits_linter:main"]},
)
