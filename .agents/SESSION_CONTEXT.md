# Antigravity Session Context & Handoff Guide (College Assignments)

Use this file (together with `.agents/skills/co-assignment-assistant/`) when setting up the new **`college-work`** repository or any new subject repository.

## 1. Student Profile (Confirmed)
- **Name:** D Raghul
- **Register Number:** `192511115`
- **Institution (from Cloud Computing CO1 PDF):** Saveetha Institute of Medical and Technical Sciences
- **Known for Cloud Computing CO1 (`CSA1504`):** Department = `CSE`, Academic Year = `Year 2`, Faculty = `Chenni Kumaran J`
- **Important rule:** Do **not** assume Department/Section, Academic Year/Semester, or Faculty Name for future courses without checking the PDF or asking once **before** generating the final PDF.

## 2. Completed Assignments in This Session
1. **CSA04 / CSA0415 – Operating Systems (CO1, 50 Marks, 12 Tasks)**
   - **Repo:** https://github.com/raghuldpr/CSA0415-Operating-Systems
   - **Structure:** `CO Assignment/CO1 Assignment/{Assignment.pdf, Source_Code/, Outputs/, README.md}` (root `README.md` removed per request)
   - **Key execution evidence:** Compiled & ran C11 programs on Ubuntu 24.04.5 LTS (`gcc 13.3.0`, `strace 6.8`, GNU `/usr/bin/time 1.9`); reconstructed Tasks 6 & 7 blank starter-code boxes honestly and matched expected outputs (`10001/21/4` `read()` calls; exit statuses `0`/`3` + duplicate `stdout` buffering proof); measured `fork()` (132.1 ms) vs `pthread` (40.8 ms) and `posix_spawn()` (983.3 ms vs 1274.1 ms).
   - **PDF:** 32 pages, in-place preservation, pure B&W/greyscale (`0` colored pixels).
2. **CSA15 / CSA1504 – Cloud Computing and Big Data Analytics (CO1, 50 Marks, 11 Tasks)**
   - **Repo:** https://github.com/raghuldpr/CSA1504-Cloud-Computing-and-Big-Data-Analytics
   - **Structure:** `CO Assignment/CO1 Assignment/{Assignment.pdf, Source_Code/, Outputs/, README.md}` (original root `README.md` kept untouched)
   - **Key execution evidence:** Built & ran real Flask + SQLite + gunicorn Docker container (`smart-campus-api:co1`, `200MB`, `45.84MiB` RAM) via Docker `29.10.0` + `curl 8.5.0`, verifying HTTP `200 OK` on `/health`, `/api/v1/results/192511115`, `/api/v1/fees/192511115`, `/api/v1/library/search?q=cloud`, and HTTP `404 NOT FOUND` on `/api/v1/results/999999999`. Verified calculations in `calc_verify.py`.
   - **PDF:** 26 pages, in-place preservation, pure B&W/greyscale (`0` colored pixels, `max RGB diff = 0`), converted original Saveetha logo tint & Word light-blue Mark Distribution headers (`.851 .8863 .9529 rg`) to neutral `#D9D9D9`.

## 3. Non-Negotiable Preferences & Rules Captured
- **Strict Monochrome PDF:** Black (`#000000`), white (`#FFFFFF`), and neutral shades of grey (`R == G == B`, `#D9D9D9` table headers) **only**. No blue, red, green, amber, or tinted elements anywhere—including diagrams/charts (use diagonal hatch patterns on B&W bar charts).
- **Preserve Original PDF In Place:** Never redesign from scratch. Keep original page size, headers, footers, borders, wording, marks, checklists, rubrics, and signature blocks verbatim.
- **Ask Before Completion:** Always ask once for **all missing fillable student/course metadata** (`Department / Section`, `Academic Year / Semester`, `Faculty Name`, `Submission Date`, `GitHub Repo URL`) and any blank/corrupted starter-code boxes **before** generating the final PDF. Leave evaluator-only cells (`Awarded`, `Percentage`, `Evaluation Date`, signatures) blank.
- **Real Execution & Honesty:** Run code/commands/calculations when supported; never fabricate outputs, vendor quotes, or cloud deployments. Label analytical estimates clearly.
- **GitHub Organisation:** `Subject-Repo/CO Assignment/CO<N> Assignment/{Assignment.pdf, Source_Code/, Outputs/, README.md}` — create only relevant CO folders; preserve history with `git mv`; check remote contents before pushing (rebase instead of force-push).

## 4. Technical Pitfalls Already Solved (Reusable)
- Check embedded PDF image color histograms (`scripts/inspect_pdf.py`) to catch blank grey starter-code boxes caused by `.doc`/`.docx` → PDF exports.
- Use `insert_autofit_code()` in PyMuPDF because `insert_textbox()` silently draws nothing when returning `< 0`.
- Auto-fit long names inside narrow cover-table cells via `pymupdf.get_text_length()`.
- Set `th code { background: transparent; color: #000000; }` in headless-Chrome answer HTML so inline code in `#D9D9D9` headers renders cleanly.
- Truncate raw terminal excerpts by complete lines (`splitlines()[:N]`), never character index.
- Run `scripts/verify_monochrome_pdf.py` to confirm `total colored pixels = 0` and catch sparse orphan pages or near-footer crowding.
- If `git push` returns HTTP `403` in Antigravity Remote Agents even though `gh api` shows push access, create/move the chat into a **Project** and attach the `github/repo` resource, then retry `git push`.

## 5. How to Reuse This in Your New `college-work` Repository
1. Copy the entire `.agents/` folder from this repo into your new `college-work` repo root:
   ```bash
   cp -r CSA0415-Operating-Systems/.agents college-work/
   cd college-work && git add .agents && git commit -m "chore: add co-assignment-assistant skill and context" && git push
   ```
2. Open `antigravity.google.com` (or Antigravity App / Mobile / CLI) → create a **Remote** project → attach your `college-work` GitHub repo.
3. Antigravity automatically discovers `.agents/skills/co-assignment-assistant/SKILL.md` across your **desktop PC, laptop, and mobile phone** via GitHub.
4. For any new assignment, upload the PDF inside a fresh chat and say: *"Complete this assignment using `co-assignment-assistant`."*

## 6. Contents Added Under `.agents/`
- `.agents/skills/co-assignment-assistant/SKILL.md` — full reusable skill instructions (updated with pre-completion missing-info check)
- `.agents/skills/co-assignment-assistant/references/monochrome_pdf_style.md` — CSS, Matplotlib greyscale palette, PyMuPDF helpers
- `.agents/skills/co-assignment-assistant/references/github_organisation.md` — repo layout & Git push/403 workflow
- `.agents/skills/co-assignment-assistant/scripts/inspect_pdf.py` — PDF layout & blank-box detector
- `.agents/skills/co-assignment-assistant/scripts/verify_monochrome_pdf.py` — pixel chroma & page-density auditor
- `.agents/examples/os_co1_build_pdf.py`, `os_co1_generate_bw_diagrams.py`, `cloud_co1_build_pdf.py` — working reference builders
- `.agents/SESSION_CONTEXT.md` — this handoff summary
