---
name: my-create-git-worktree
description: Creates a git worktree for a new branch in a folder next to the repo, starting from the latest remote state of a base branch (main by default), with no upstream until the first push. Use when the user invokes /my-create-git-worktree or $my-create-git-worktree.
metadata:
  short-description: "Starting a branch in its own folder next to the repo, from the remote's latest base."
  example: "/my-create-git-worktree ui-updates"
disable-model-invocation: true
---

# Create a git worktree

Create a git worktree for a new branch. After the skill name, the user gives the new branch name, and may also give the base branch and the worktree path.

- **New branch name:** required. Ask if it is missing.
- **Base branch:** `main` when not given.
- **Worktree path:** when not given, derive it in step 3.

## Steps

1. **Check the requested base against the remote.** Fetch the current branches, then check whether the remote advertises the exact branch.

   ```bash
   git fetch origin
   git ls-remote --exit-code --heads origin "refs/heads/<base>"
   ```

   Stop if fetching fails. A failed connection or missing permission does not establish that a branch is local.

2. **Resolve the base ref.** If the lookup succeeds, verify that `refs/remotes/origin/<base>` resolves to the commit the remote reported. If necessary, fetch the exact branch and verify it again. Stop if you cannot confirm the commit.
   - Exit status 2 from `git ls-remote` means there is no matching remote branch. Use `refs/heads/<base>` only if the branch is known to be local and its latest work is committed. If it may have been deleted remotely, ask which base to use.
   - For any other failure, report the error and stop.

3. **Resolve the worktree path.**
   - Use a supplied path exactly if it is outside the repo. If it resolves inside the repo, propose a sibling directory and wait for the user's choice before creating anything.
   - Otherwise use a folder next to the main repo, named `<repo folder>-<new branch>`. For example, a repo at `~/repos/myproj` and branch `ui-updates` give `~/repos/myproj-ui-updates`.
   - Resolve symlinks and check the resulting path against the repo root before creating the worktree.

4. **Create the worktree with a new branch** (`-b`). Never check out the base branch itself into the worktree, which would collide with it being checked out in the main worktree.

   ```
   git worktree add -b <new branch> <worktree path> <base ref>
   ```

5. **Leave the new branch tracking nothing,** so a bare `git push` can't target the base branch. If creating it from `origin/<base>` set an upstream, clear it:

   ```
   git branch --unset-upstream <new branch>
   ```

6. **Verify and report.** Run `git worktree list` and confirm:
   - the new worktree is at the expected path;
   - it has `<new branch>` checked out, not the base branch;
   - the branch has no upstream (`git rev-parse --abbrev-ref <new branch>@{upstream}` fails).

   Tell the user the path, and that the first push should set the upstream:

   ```
   git push -u origin <new branch>
   ```

   This session stays in the original repo. To work in the new worktree, the user opens a new session in that folder.
