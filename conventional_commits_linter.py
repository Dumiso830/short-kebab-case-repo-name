"""Check a commit message against Conventional Commits, and fix common slips."""
import argparse
import re
import sys

TYPES = ("build", "chore", "ci", "docs", "feat", "fix", "perf", "refactor", "revert", "style", "test")
HEADER = re.compile(r"^(?P<type>\w+)(\((?P<scope>[^()\n]+)\))?(?P<bang>!)?: (?P<subject>\S.*)$")


def lint(message):
    """Return a list of problems; an empty list means the message is fine."""
    lines = message.rstrip().split("\n")
    match = HEADER.match(lines[0])
    if not match:
        return ["first line must look like 'type(scope): subject'"]
    problems = []
    if match["type"] not in TYPES:
        problems.append(f"unknown type '{match['type']}'")
    if len(lines[0]) > 100:
        problems.append("first line is longer than 100 characters")
    if len(lines) > 1 and lines[1].strip():
        problems.append("leave a blank line after the first line")
    return problems


def fix(message):
    """Fix the type's capitals, spacing around the colon, a trailing full stop and the blank line."""
    lines = message.rstrip().split("\n")
    match = re.match(r"^\s*(\w+)\s*(\([^()\n]*\))?\s*(!)?\s*:\s*(.*)$", lines[0])
    if match:
        kind, scope, bang, subject = match.groups()
        lines[0] = f"{kind.lower()}{scope or ''}{bang or ''}: {subject.strip().rstrip('.')}"
    if len(lines) > 1 and lines[1].strip():
        lines.insert(1, "")
    return "\n".join(lines)


def run(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("message")
    parser.add_argument("--fix", action="store_true", help="print the fixed message")
    args = parser.parse_args(argv)
    message = fix(args.message) if args.fix else args.message
    problems = lint(message)
    for problem in problems:
        print(problem, file=sys.stderr)
    if args.fix:
        print(message)
    return 1 if problems else 0


def main():
    sys.exit(run())


if __name__ == "__main__":
    main()
