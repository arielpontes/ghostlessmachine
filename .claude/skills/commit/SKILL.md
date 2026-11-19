---
name: commit
description: This repo's commit conventions for article prose. Amend the previous commit while editing the same part of an article; start a new commit only for a new part.
---

# Commit conventions for ghostlessmachine

## Prose edits: amend while working on the same part

Article edits come in many small rounds on the same passage. Each
round should not get its own commit.

- If the uncommitted article changes are in the same part of the
  same article as `HEAD` (the same section, or the passage `HEAD`
  reworked), amend `HEAD` with `git commit --amend`. Keep its
  message, or widen it if the scope grew.
- Create a new commit only when the changes are in a different part
  of the article, or in a different article.
- Pushed commits are no exception: the repo has a single author, so
  amending a pushed commit is fine. Remind the user that the next
  push needs `git push --force-with-lease`.
- If the matching commit is not `HEAD` (e.g. a tooling commit came
  after it), fold the changes into it anyway (`<sha>` is the matching
  commit):

  ```bash
  git commit --fixup=<sha>
  git -c sequence.editor=: rebase -i --autosquash <sha>~1
  ```

  The `sequence.editor=:` setting accepts the autosquash plan without
  opening an editor, so the rebase runs non-interactively.

## Keep prose and tooling apart

Changes to skills, scripts, theme, or config never go in the same
commit as article prose. The amend rule applies to them too: a
follow-up to the same skill rule amends that commit.
