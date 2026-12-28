# GitHub Organisation Workflow Reference

Only apply these steps when the user explicitly asks to organise or push an assignment to GitHub.

## 1. Required Folder Structure
```text
Subject-Repository/
└── CO Assignment/
    ├── CO1 Assignment/
    │   ├── Assignment.pdf
    │   ├── Source_Code/
    │   ├── Outputs/
    │   └── README.md
    ├── CO2 Assignment/
    └── CO3 Assignment/
```
- Create **only** the `CO<N> Assignment` folder(s) relevant to the current assignment.
- Never place CO assignment files directly in the repository root.
- Never modify or delete unrelated repository files.
- Remove a root `README.md` **only** if the user explicitly asks to remove it.
- Keep `.gitignore` at the repo root and match paths using `**/Source_Code/...` so compiled binaries and large scratch files stay untracked across all CO folders.

## 2. Checking Connection & Pushing Safely
1. **Check plugin state:** If GitHub is not connected, emit `<plugin-card catalog-id="github"></plugin-card>` on its own line and stop—never run `gh` before connection.
2. **Verify auth & existing remote state:**
   ```bash
   gh auth status
   gh repo view <owner>/<repo> --json name,url,defaultBranchRef,isEmpty,visibility
   gh api repos/<owner>/<repo>/contents --jq '.[] | "\(.type) \(.name)"'
   gh api 'repos/<owner>/<repo>/commits?per_page=10' --jq '.[] | "\(.sha[0:7]) \(.commit.message | split("\n")[0])"'
   ```
3. **Preserve history & progressive commits:**
   - When the assignment rubric checks commit history, create **at least one commit per task**.
   - If the remote repo already has an `Initial commit` (e.g., starter `README.md`), **rebase** local commits cleanly onto `origin/main` rather than force-pushing.
   - When reorganising existing tracked files into `CO Assignment/CO<N> Assignment/`, always use **`git mv`** so rename history is preserved.
4. **If `git push` returns HTTP 403 (`Permission denied`) even though `gh api` shows `"push": true`:**
   - Check whether the conversation is inside a project with the repo attached (`attach_project_resource(type="github/repo", resource="<owner>/<repo>")`).
   - If the conversation is not in a project, ask the user before calling `create_project(..., move_current_conversation=true)`, attach the `github/repo` resource, and retry `git push -u origin main`.
5. **Verify live after pushing:** Confirm root entries, `CO Assignment/CO<N> Assignment/` entries, and commit log via `gh api`.
