#!/usr/bin/env python3
"""
The PR gate of the draft/ flow (R-RG4-6), run on every pull request to staging.
An author's PR adds or changes only `draft/*.md`; CI writes recipes/ for them. So:

  1. Every recipes/ file the PR changes (its full diff from the merge-base, merge
     commits included) must be exactly what a write-back bot commit left
     (recipe_draft.BOT_EMAIL as author AND committer, and the same blob). Anything else
     fails: recipes/ is generated, and a hand edit would skip the step check and the run.
     A fork PR is never written back, so with --fork any recipes/ change fails.
  2. Anything in draft/ that is not a `.md` draft fails: draft/ holds new recipes only.
  3. A draft in the tree fails. Without the `validate-recipes` label the message says
     a reviewer adds it; with the label the git Validate jobs are running, and their
     write-back deletes the draft and posts this check green on its own commit.

On a fork PR (--fork) each draft must also set author.org_name, and not to `intempt`:
the missing value defaults to `intempt` (recipe_draft.owner_of).

A merge of staging moves the merge-base, so staging's own recipes/ are not in the diff.

Usage:
  recipe_label_gate.py --base origin/staging --labels '["a","b"]' [--fork]
Exit 0 = pass; 1 = a person touched recipes/, draft/ holds a non-draft file, or a draft is waiting.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys

import recipe_draft

LABEL = "validate-recipes"


def _git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


ZERO = "0" * 40


def _bot_blobs(commits: str) -> set[tuple[str, str]]:
    """(path, blob) of every recipes/ file a write-back bot commit left; blob ZERO = deleted."""
    found = set()
    for sha in commits.split():
        out = _git("diff-tree", "-r", "--no-renames", "--no-commit-id", sha, "--", "recipes/")
        for line in out.splitlines():
            meta, _, path = line.partition("\t")
            found.add((path, meta.split()[3]))
    return found


def person_commits(base: str, fork: bool = False) -> list[str]:
    """`<sha> <author email> <path>` for each recipes/ file the PR changes (merge-base
    of base and HEAD → HEAD, merge commits included) that is not exactly as the write-back
    bot wrote it. The committer email is self-asserted, so it only narrows which commits
    may count as the bot's; the content must also match what such a commit left. A fork
    PR is never written back (job 3 skips it), so on a fork every recipes/ change fails."""
    mb = _git("merge-base", base, "HEAD").strip()
    changed = _git("diff", "--name-only", "--no-renames", mb, "HEAD", "--", "recipes/").split("\n")
    changed = [p for p in changed if p]
    if not changed:
        return []
    bot = set()
    if not fork:
        out = _git("log", "--no-merges", "--format=%H%x00%ae%x00%ce", f"{mb}..HEAD", "--", "recipes/")
        shas = [sha for sha, author, committer in ((line.split("\0") + ["", ""])[:3] for line in out.splitlines())
                if author == recipe_draft.BOT_EMAIL and committer == recipe_draft.BOT_EMAIL]
        bot = _bot_blobs(" ".join(shas))
    found = []
    for path in changed:
        head = _git("ls-tree", "HEAD", "--", path).split()
        blob = head[2] if len(head) >= 3 else ZERO
        if (path, blob) in bot:
            continue
        last = _git("log", "-1", "--full-history", "--format=%H%x00%ae", f"{mb}..HEAD", "--", path)
        sha, _, author = last.strip().partition("\0")
        found.append(f"{(sha or 'HEAD')[:10]} {author or '?'} {path}")
    return found


def draft_files() -> list[str]:
    """Every tracked file under draft/."""
    return sorted(p for p in _git("ls-files", "--", recipe_draft.DRAFT_DIR + "/").splitlines() if p)


def fork_owner_problems(drafts: list[str]) -> list[str]:
    """A fork PR's draft must name its own org: author.org_name missing defaults to
    `intempt` (recipe_draft.owner_of, D1), and an outside author cannot publish as it."""
    problems = []
    for path in drafts:
        try:
            with open(path, encoding="utf-8") as fh:
                meta, _ = recipe_draft.split(fh.read())
            author = meta.get("author")
            raw = author.get("org_name") if isinstance(author, dict) else None
            if raw is None or not str(raw).strip():
                problems.append(f"{path}: author.org_name is missing, which means {recipe_draft.DEFAULT_OWNER!r}")
            elif recipe_draft.owner_of(meta) == recipe_draft.DEFAULT_OWNER:
                problems.append(f"{path}: author.org_name is {recipe_draft.DEFAULT_OWNER!r}")
        except (OSError, recipe_draft.DraftError) as e:
            problems.append(f"{path}: {e}")
    return problems


def verdict(people: list[str], files: list[str], labels: list[str],
            owners: list[str] = ()) -> tuple[int, str]:
    drafts = [p for p in files if recipe_draft.is_draft(p)]
    strays = [p for p in files if not recipe_draft.is_draft(p)]
    problems = []
    if owners:
        problems.append(
            f"{len(owners)} draft(s) from a fork do not name the author's own org. Set "
            "author.org_name to your organisation; recipes under "
            f"{recipe_draft.DEFAULT_OWNER!r} come only from Intempt:\n  " + "\n  ".join(owners))
    if people:
        problems.append(
            f"{len(people)} file(s) in recipes/ are not as the write-back bot wrote them; CI writes "
            "recipes/ from draft/, and a fork PR is never written back. "
            "Put the recipe in draft/<name>.md instead (README.md):\n  " + "\n  ".join(people))
    if strays:
        problems.append(
            f"{len(strays)} file(s) in draft/ are not a recipe draft. draft/ holds only "
            "draft/<name>.md files, one per new or edited recipe (README.md):\n  " + "\n  ".join(strays))
    if drafts and LABEL not in labels:
        problems.append(
            f"{len(drafts)} draft(s) wait for git Validate. A reviewer adds the {LABEL!r} label "
            "to run it:\n  " + "\n  ".join(drafts))
    elif drafts:
        problems.append(
            f"{len(drafts)} draft(s) are being validated. The write-back commit deletes each one "
            "that passes and writes recipes/; one that fails stays here until it is fixed or "
            "removed, and this check is green only once none is left:\n  " + "\n  ".join(drafts))
    if problems:
        return 1, "\n".join(problems)
    return 0, "No draft waiting, and only the write-back bot changed recipes/."


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--labels", default="[]", help="JSON list of the PR's label names")
    ap.add_argument("--fork", action="store_true", help="the PR comes from a fork: no write-back, so no bot exception")
    args = ap.parse_args(argv)
    files = draft_files()
    owners = fork_owner_problems([p for p in files if recipe_draft.is_draft(p)]) if args.fork else []
    code, message = verdict(person_commits(args.base, args.fork), files, json.loads(args.labels or "[]"), owners)
    print(message, file=sys.stderr if code else sys.stdout)
    return code


if __name__ == "__main__":
    sys.exit(main())
