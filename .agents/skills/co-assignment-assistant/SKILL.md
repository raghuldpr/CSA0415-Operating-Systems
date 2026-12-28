---
name: co-assignment-assistant
description: >-
  Complete academic Course Outcome (CO) assignments for any engineering or
  college subject directly from an uploaded assignment PDF. Analyses the entire
  source PDF, prepares accurate answers (theory, calculations, code, real
  executed outputs, tables, and monochrome diagrams), fills the original PDF in
  place while preserving its structure, formatting, borders, headers, and
  footers, enforces strict black-white-grey print-ready styling, runs pixel and
  layout verification, and optionally organises deliverables into GitHub under
  "CO Assignment/CO<N> Assignment/".
---

# CO Assignment Assistant

Use this skill whenever the user uploads an academic Course Outcome (CO) assignment PDF and asks to complete it, answer all tasks, produce a completed PDF, or organise the assignment into a subject GitHub repository.

## Core Principles

1. **Subject-Independent:** Identify the subject, CO number, Bloom's level, topics, and expected deliverables directly from the uploaded PDF (e.g., Operating Systems, DSA, Python/Java, DBMS, Computer Networks, DWDM, AI/ML, Mathematics, IoT/Embedded, Software Engineering). Never carry over subject-specific assumptions (such as C11/`strace`/RTOS) from a previous assignment unless the new PDF asks for them.
2. **Preserve the Original PDF In Place:** Never build a redesigned document from scratch. Keep original page size, orientation, order, numbering, headers, footers, borders, margins, fonts, question wording, marks, tables, and embedded screenshots verbatim—filling placeholders and inserting answers directly beneath their corresponding questions.
3. **Strict Monochrome (Print-Ready):** Use **only black (`#000000`), white (`#FFFFFF`), and neutral shades of grey** (`R == G == B`, e.g., `#D9D9D9` table headers matching standard academic Word/PDF exports). No blue, red, green, amber, colored links, colored badges, or decorative themes anywhere—including inside diagrams and charts.
4. **Honesty & Real Execution:** Execute code, calculations, and benchmarks whenever the environment supports them. Clearly separate **actual measured results** from **analytical/reference textbook ranges**. Never fabricate measurements, outputs, observations, references, or screenshots.
5. **Default Student Details & Ask Before Completion:**
   - Known defaults (do not invent extra personal or institutional data):
     - **Name:** D Raghul
     - **Register Number:** 192511115
     - **Department / Section, Academic Year / Semester, Faculty Name:** Do **not** assume or hard-code across courses unless explicitly confirmed—check the PDF and user prompt first.
   - **Mandatory Pre-Completion Prompt:** Whenever the uploaded PDF has **any blank student/course metadata fields** not already provided—such as **Department / Section**, **Academic Year / Semester**, **Faculty Name**, **Submission Date**, **GitHub Repository Link**, or **missing starter code / blank boxes**—**ask the user once for ALL missing fields together BEFORE generating and finalizing the completed PDF** (never leave them blank until after completion).
   - Never ask about **evaluator-only fields** (`Awarded` marks, `Percentage`, `Evaluation Date`, `Overall Remarks`, faculty/director signatures); always leave those blank for the evaluator.

## End-to-End Workflow

### Phase 1: Full PDF Analysis & Missing-Info Check (Before Writing Any Answer)
1. View every page of the uploaded PDF visually (`view_file`) so screenshots, diagrams, tables, borders, and blank boxes are inspected directly.
2. Run the bundled layout/image inspector to map exact coordinates and detect blank image boxes:
   ```bash
   python3 <skill_dir>/scripts/inspect_pdf.py "<path/to/assignment.pdf>"
   ```
3. Record:
   - Subject, CO number, assignment title, total marks, Bloom's levels, and submission rules (repo naming, commit history, required files).
   - Every task, sub-question, mark allocation, placeholder (`Student Name`, `Register Number`, `Department / Section`, `Academic Year / Semester`, `Faculty Name`, `Submission Date`, `GitHub Link`, etc.), blank answer box, table, diagram, and practical exercise.
   - Any **corrupted/blank embedded image boxes** (common when `.doc`/`.docx` files are exported to PDF—check unique RGB color counts via `inspect_pdf.py`).
4. **Stop & Ask Once If Any Fillable Info Is Missing:** Before generating the final completed PDF, list every missing student/course metadata field and any missing starter-code box in **one concise message** (or `ask_question`) and wait for the user's reply—never defer blank cover-page fields to a post-completion reminder.

### Phase 2: Practical Execution, Code & Calculations
1. Determine the right toolchain for the detected subject (e.g., `gcc`/`g++` + `strace`/`time` for systems, `python3` for Python/AI/math verification, `javac` for Java, `sqlite3` for DBMS).
2. Write clean, well-formatted, logically correct source files (one folder per task or clean `Source_Code/` structure when preparing a repo).
3. Actually run programs, scripts, and calculation verifiers; capture verbatim outputs into text files under `Outputs/`.
4. Explain any baseline artifacts in real tool outputs (for example, dynamic-loader calls in `strace -c` vs. application counters).
5. If a task requests an environment/hardware benchmark unavailable in the VM, mark analytical reference numbers explicitly as reference estimates rather than measured data.

### Phase 3: Monochrome Diagrams & Charts
- Read [references/monochrome_pdf_style.md](./references/monochrome_pdf_style.md) for the exact grayscale palette, hatching patterns, and styling rules.
- Generate diagrams/charts at `220 dpi` on pure white backgrounds using `#000000`, `#262626`, `#555555`, `#808080`, `#D9D9D9`, `#EAEAEA`, and `#F5F5F5` only.
- Use **distinct hatch patterns** (`///`, `\\`, `..`) on adjacent bar-chart series so they stay readable when printed in black and white.
- Keep `boxstyle` padding tight (`pad=0.003`) so adjacent flowchart boxes do not overlap borders; inspect generated PNGs visually before embedding.

### Phase 4: In-Place Completed PDF Assembly
Follow the exact hybrid preservation workflow documented in [references/monochrome_pdf_style.md](./references/monochrome_pdf_style.md):
1. **Direct overlays on original pages (`pymupdf`):**
   - Fill cover-page placeholders cleanly using pure black/grey. Check neighboring block `y`-coordinates first so added boxes (e.g., Student Details) never collide with lines like `Bloom's Levels Assessed:`—prefer open whitespace right beside `Nature / Duration / Submission Date`.
   - Populate any blank starter-code boxes using an **auto-fit monospace helper** (`insert_autofit_code`) that steps font size down until `insert_textbox() >= 0` (PyMuPDF silently draws nothing on overflow!).
   - Auto-fit long names inside narrow cover-table cells (e.g., Faculty Name) using `pymupdf.get_text_length()`.
2. **Matching-style answer pages (`google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=...`):**
   - Match the original PDF's exact page size (e.g., A4 `596pt × 842pt`), margins, font family (`Arial`/`Liberation Sans`), `#D9D9D9` table headers with bold `#000000` text, crisp borders, and monochrome badges (`REQ`/`MIN`/`EXCL`).
   - Always include `th code { background: transparent; color: #000000; }` so inline code inside headers never shows awkward light boxes or unreadable text.
   - Always slice raw command-output excerpts by **complete lines** (`splitlines()[:N]`), never by raw character index.
   - Never shorten technical answers just to squeeze onto a page; adjust spacing, diagram width, or flow onto an additional matching-style page cleanly.
3. **Verbatim vector interleaving (`pymupdf`):**
   - Clip each original task block with `show_pdf_page(..., clip=rect)` in exact original order and place its answer immediately underneath (flowing onto the same page when it fits cleanly without crowding, otherwise immediately on the next page).
   - Keep final rubrics, mark-distribution tables, submission rules, and viva sections intact at the end.
   - Stamp clean monochrome running headers and `Page X of N` footers consistently.

### Phase 5: Mandatory Quality & Monochrome Verification
1. Run the bundled audit script on the final PDF:
   ```bash
   python3 <skill_dir>/scripts/verify_monochrome_pdf.py "<completed.pdf>" "<preview_dir>"
   ```
   Confirm:
   - `total colored pixels (>2 diff) = 0` across **every page**.
   - Scan builder scripts for non-grey `#RRGGBB` hex strings or RGB tuples where `R != G != B`.
   - If the **original** PDF contains tinted logos or light-blue Word table header fills (e.g., `.851 .8863 .9529 rg`), convert image xrefs to `pymupdf.csGRAY` and replace header fill bytes with `.851 .851 .851 rg` (`#D9D9D9`).
   - Review page-fill density flags to catch sparse orphan spillover boxes (10–25% full trailing pages) or content creeping close to the footer line.
2. Visually inspect key rendered PNGs from `<preview_dir>` via `view_file`: cover page, filled code boxes, at least one combined question+answer page, diagram/chart pages, dense table pages, and the final rubric/mark-distribution page.
3. Complete this checklist before replying:
   - [ ] Every question and sub-question answered in exact original order.
   - [ ] All placeholders filled; no unintended blank spaces or missing pages.
   - [ ] Technical accuracy, code logic, commands, and calculations verified.
   - [ ] No fabricated experimental results or hidden missing-data assumptions.
   - [ ] Original PDF structure, wording, borders, and tables preserved.
   - [ ] Strictly black, white, and neutral greyscale (`0` colored pixels).
   - [ ] No overlapping, clipped, or overflowing text/diagrams.
   - [ ] Readable, print-ready PDF saved and linked clearly.

### Phase 6: GitHub Repository Organisation (Only When Requested)
Read [references/github_organisation.md](./references/github_organisation.md) before pushing or restructuring a repo. Key rules:
- Use this exact structure (create only relevant `CO<N>` folders; never modify/delete unrelated repo files):
  ```text
  Subject-Repository/
  └── CO Assignment/
      ├── CO1 Assignment/
      │   ├── Assignment.pdf
      │   ├── Source_Code/
      │   ├── Outputs/
      │   └── README.md
      └── CO2 Assignment/
  ```
- Keep no CO assignment files directly in the repository root; remove the root `README.md` only if the user explicitly asks.
- Check existing remote contents before pushing, rebase progressive per-task commits cleanly onto `origin/main`, and use `git mv` to preserve history when reorganising.
- If GitHub isn't connected yet, emit the GitHub plugin card and stop. If `git push` returns `403` because the conversation isn't in a project, offer to create a project and attach the `github/repo` resource before retrying.

## Interaction Rules
- Do not ask unnecessary questions when the PDF and user prompt already supply all required details.
- Do not start generating the final PDF before analysing the entire source document **and** asking once for any missing fillable student/course metadata fields (Department/Section, Academic Year/Semester, Faculty Name, Submission Date, GitHub URL) or missing starter-code boxes.
- Do not silently leave fillable fields blank until after completion, and do not invent missing personal or institutional data.
- Never alter original question text silently.
- Prioritise the user's most recent explicit instructions over defaults or earlier assumptions.
