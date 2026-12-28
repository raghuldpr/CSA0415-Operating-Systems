#!/usr/bin/env python3
"""
Builds the completed Operating Systems CO1 Assignment PDF strictly in place:
- Preserves original PDF pages, headings, borders, bullets, tables, expected-output screenshots, and exact task order.
- Fills Page 1 placeholders (Submission Date, Student Details, GitHub link) directly on Page 1.
- Fills Page 5 and Page 6 blank grey 'Complete the Code' boxes with reconstructed, executed C11 code (clearly noted).
- Inserts matching A4 Arial academic answers immediately after each task question using actual Linux measurements.
- Ends with the intact original Mark Distribution table, Submission Requirements, and Assessment Verification.
"""
import html
import os
import subprocess
import pymupdf

ORIG_PDF = "/home/antigravity/upload/e81952a9-40ba-4082-bdde-c06ba3c47156/CO1-_Assignment.doc-fk7rpb.pdf"
REPO = "/home/antigravity/CSA0415-Operating-Systems"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b39ca042-0bc6-48c1-9a14-a8b59e3d2e25/scratch"
DIAG = f"{SCRATCH}/diagrams_bw"
ANS_DIR = f"{SCRATCH}/ans_pdfs"
os.makedirs(ANS_DIR, exist_ok=True)

FILLED_ORIG = f"{SCRATCH}/original_filled.pdf"
FINAL_PDF = "/home/antigravity/CSA04_CO1_Assignment_192511115_D_Raghul_Completed.pdf"
FINAL_PDF_ART = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b39ca042-0bc6-48c1-9a14-a8b59e3d2e25/CSA04_CO1_Assignment_192511115_D_Raghul_Completed.pdf"

GITHUB_URL = "https://github.com/raghuldpr/CSA0415-Operating-Systems"
SUB_DATE = "28 December 2026"
STUDENT_NAME = "D Raghul"
REG_NO = "192511115"
SUBJECT = "Operating Systems"

def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()

def esc(s):
    return html.escape(s)

# ---------------------------------------------------------------------------
# 1. Fill placeholders on original PDF (Pages 1, 5, 6)
# ---------------------------------------------------------------------------
def build_filled_original():
    doc = pymupdf.open(ORIG_PDF)

    # Page 1: Submission Date, Student Details, GitHub Repo Link
    p1 = doc[0]
    # Find Submission Date line & insert date nicely
    sd_hits = p1.search_for("Submission Date:")
    if sd_hits:
        r = sd_hits[0]
        p1.draw_rect(pymupdf.Rect(r.x1 + 2, r.y0 - 1, r.x1 + 190, r.y1 + 2), color=None, fill=(1, 1, 1))
        p1.insert_text(pymupdf.Point(r.x1 + 5, r.y1 - 1.8), SUB_DATE,
                       fontname="hebo", fontsize=10.0, color=(0, 0, 0))
        # Clean right-column Student Details box (pure B&W/grey matching original PDF)
        p1.draw_rect(pymupdf.Rect(322, 237, 524, 281), color=(0.25, 0.25, 0.25),
                     fill=(0.95, 0.95, 0.95), width=0.7)
        p1.insert_text(pymupdf.Point(329, 249.5), f"Name: {STUDENT_NAME}",
                       fontname="hebo", fontsize=8.8, color=(0, 0, 0))
        p1.insert_text(pymupdf.Point(329, 261.8), f"Register No.: {REG_NO}",
                       fontname="hebo", fontsize=8.8, color=(0, 0, 0))
        p1.insert_text(pymupdf.Point(329, 274.1), f"Subject: {SUBJECT}",
                       fontname="helv", fontsize=8.6, color=(0.2, 0.2, 0.2))

    gh_hits = p1.search_for("GitHub Repository Link:")
    if gh_hits:
        r = gh_hits[0]
        p1.draw_rect(pymupdf.Rect(r.x1 + 2, r.y0 - 1, 525, r.y1 + 2), color=None, fill=(1, 1, 1))
        p1.insert_text(pymupdf.Point(r.x1 + 5, r.y1 - 1.8), GITHUB_URL,
                       fontname="hebo", fontsize=9.5, color=(0, 0, 0))

    def insert_autofit_code(page, rect, text, start_fs=6.5, min_fs=4.0, lh=1.05):
        fs = start_fs
        while fs >= min_fs:
            # Measure via a dry check using line count + PyMuPDF shape
            lines = text.splitlines()
            est_h = len(lines) * fs * lh * 1.15
            if est_h <= rect.height - 2:
                rc = page.insert_textbox(rect, text, fontname="cour", fontsize=fs,
                                         color=(0.07, 0.07, 0.07), lineheight=lh)
                if rc >= 0:
                    return fs, rc
            fs -= 0.15
        raise RuntimeError(f"Code did not fit even at {min_fs}pt!")

    # Page 5: Fill blank grey box [72.4, 168.2, 524.6, 543.2] with Task 6 completed C code
    p5 = doc[4]
    code6 = read_text(f"{REPO}/Task06/copy_buf_count.c")
    box5 = pymupdf.Rect(73.5, 169.5, 523.5, 542.0)
    p5.draw_rect(box5, color=(0.50, 0.50, 0.50), fill=(0.96, 0.96, 0.965), width=0.6)
    fs5, rc5 = insert_autofit_code(p5, pymupdf.Rect(80, 173, 519, 526), code6, start_fs=5.8, lh=1.04)
    print(f"  Task 6 code box fitted at {fs5:.2f}pt (spare={rc5:.1f}pt)")
    p5.insert_text(pymupdf.Point(80, 536),
                   "Note: Original PDF box was blank grey; reconstructed C11 starter + completed TODO 1 executed on Ubuntu 24.04 (gcc 13.3.0).",
                   fontname="heit", fontsize=6.2, color=(0.35, 0.35, 0.35))

    # Page 6: Fill blank grey box [72.4, 335.0, 524.6, 571.3] with Task 7 completed C code
    p6 = doc[5]
    code7_compact = """#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    /* Job 1: run /bin/echo 42 */
    printf("shell: running job 1\\n");
    fflush(stdout);
    /* TODO 1 (Job 1): fork, execlp, waitpid */
    pid_t p1 = fork();
    if (p1 < 0) { perror("fork job 1"); return 1; }
    if (p1 == 0) {
        execlp("echo", "echo", "42", (char *)NULL);
        perror("execlp"); _exit(127);
    }
    int status1 = 0;
    waitpid(p1, &status1, 0);
    if (WIFEXITED(status1))
        printf("job 1 exit status %d\\n", WEXITSTATUS(status1));

    /* Job 2: child exits with status 3 */
    printf("shell: running job 2\\n");
    fflush(stdout);
    /* TODO 1 (Job 2): fork, _exit(3), waitpid */
    pid_t p2 = fork();
    if (p2 < 0) { perror("fork job 2"); return 1; }
    if (p2 == 0) { _exit(3); }
    int status2 = 0;
    waitpid(p2, &status2, 0);
    if (WIFEXITED(status2))
        printf("job 2 exit status %d\\n", WEXITSTATUS(status2));
    return 0;
}"""
    box6 = pymupdf.Rect(73.5, 336.5, 523.5, 570.0)
    p6.draw_rect(box6, color=(0.50, 0.50, 0.50), fill=(0.96, 0.96, 0.965), width=0.6)
    fs6, rc6 = insert_autofit_code(p6, pymupdf.Rect(80, 340, 519, 558), code7_compact, start_fs=5.6, lh=1.04)
    print(f"  Task 7 code box fitted at {fs6:.2f}pt (spare={rc6:.1f}pt)")
    p6.insert_text(pymupdf.Point(80, 566.5),
                   "Note: Original PDF box was blank grey; reconstructed C11 starter + completed TODO 1 executed on Ubuntu 24.04 (gcc 13.3.0).",
                   fontname="heit", fontsize=6.1, color=(0.35, 0.35, 0.35))

    doc.save(FILLED_ORIG)
    doc.close()
    print("Saved filled original PDF:", FILLED_ORIG)

# ---------------------------------------------------------------------------
# 2. Shared HTML/CSS template matching original A4 Arial aesthetic
# ---------------------------------------------------------------------------
CSS = """
@page {
  size: 596pt 842pt;
  margin: 40pt 66pt 48pt 66pt;
}
* { box-sizing: border-box; }
body {
  font-family: Arial, "Liberation Sans", sans-serif;
  font-size: 7.9pt;
  line-height: 1.28;
  color: #000000;
  margin: 0;
  padding: 0;
}
.ans-banner {
  border-top: 1.0pt solid #000000;
  border-bottom: 1.0pt solid #000000;
  border-left: 3.0pt solid #000000;
  background: #EAEAEA;
  padding: 3.5pt 8pt;
  margin: 0 0 5.5pt 0;
  font-size: 8.8pt;
  font-weight: bold;
  color: #000000;
}
h3 {
  font-size: 8.2pt;
  color: #000000;
  margin: 5.5pt 0 2.5pt 0;
  padding-bottom: 1pt;
  border-bottom: 0.6pt solid #808080;
}
p { margin: 0 0 3.2pt 0; text-align: justify; color: #000000; }
ul, ol { margin: 1.5pt 0 3.5pt 14pt; padding: 0; }
li { margin-bottom: 1.5pt; color: #000000; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 3pt 0 4.5pt 0;
  font-size: 7.1pt;
  line-height: 1.22;
  page-break-inside: avoid;
}
th {
  background: #D9D9D9;
  color: #000000;
  font-weight: bold;
  text-align: left;
  padding: 2.5pt 3.8pt;
  border: 0.6pt solid #404040;
}
th code {
  background: transparent;
  color: #000000;
  font-size: 6.7pt;
  padding: 0;
}
td {
  padding: 2.3pt 3.8pt;
  border: 0.5pt solid #666666;
  vertical-align: top;
  color: #000000;
}
tr:nth-child(even) td { background: #F7F7F7; }
pre {
  background: #F4F4F4;
  border: 0.5pt solid #808080;
  border-left: 2.2pt solid #333333;
  padding: 3.5pt 5.5pt;
  margin: 2pt 0 4pt 0;
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 6.1pt;
  line-height: 1.19;
  color: #000000;
  white-space: pre-wrap;
  word-break: break-word;
  page-break-inside: avoid;
}
code {
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 7.0pt;
  background: #EEEEEE;
  color: #000000;
  padding: 0 1.5pt;
  border-radius: 1pt;
}
.callout {
  background: #F2F2F2;
  border: 0.6pt solid #404040;
  border-left: 2.8pt solid #000000;
  padding: 3.5pt 6pt;
  margin: 3pt 0 4pt 0;
  font-size: 7.4pt;
  color: #000000;
  page-break-inside: avoid;
}
.alt-box {
  background: #F5F5F5;
  border: 0.6pt solid #555555;
  border-left: 2.8pt solid #000000;
  padding: 3.8pt 6.5pt;
  margin: 4pt 0 2.5pt 0;
  font-size: 7.5pt;
  color: #000000;
  page-break-inside: avoid;
}
.alt-title {
  font-weight: bold;
  color: #000000;
  margin-bottom: 1.8pt;
}
.fig-wrap {
  text-align: center;
  margin: 3.5pt 0 4pt 0;
  page-break-inside: avoid;
}
.fig-wrap img {
  max-width: 97%;
  border: 0.5pt solid #808080;
  background: #FFFFFF;
}
.fig-cap {
  font-size: 6.8pt;
  color: #444444;
  font-style: italic;
  margin-top: 1.5pt;
}
.badge {
  display: inline-block;
  font-size: 6.4pt;
  font-weight: bold;
  padding: 0.5pt 3.2pt;
  border-radius: 1.5pt;
  background: #E6E6E6;
  color: #000000;
  border: 0.5pt solid #404040;
}
.badge-no {
  background: #FFFFFF;
  color: #000000;
  border: 0.7pt dashed #000000;
}
"""

def render_html_pdf(html_body, out_pdf):
    hpath = out_pdf.replace(".pdf", ".html")
    full = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html_body}</body></html>"
    with open(hpath, "w", encoding="utf-8") as f:
        f.write(full)
    subprocess.run([
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", f"file://{hpath}"
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Load REAL captured outputs
t5_strace_detail = esc(read_text(f"{REPO}/Task05/strace_detail.txt"))
t5_strace_sum = esc(read_text(f"{REPO}/Task05/strace_summary.txt"))
t5_stdio_vs_raw = esc(read_text(f"{REPO}/Task05/stdio_vs_raw_strace.txt"))
t5_demo_code = esc(read_text(f"{REPO}/Task05/syscall_demo.c"))

t6_out = esc(read_text(f"{REPO}/Task06/copy_buf_count_out.txt"))
t6_strace = esc(read_text(f"{REPO}/Task06/strace_copy_buf_count.txt"))

t7_out = esc(read_text(f"{REPO}/Task07/mini_shell_out.txt"))
t7_buggy_out = esc(read_text(f"{REPO}/Task07/mini_shell_redirect_buggy.txt"))
t7_good_out = esc(read_text(f"{REPO}/Task07/mini_shell_redirect_good.txt"))
t7_spawn = esc(read_text(f"{REPO}/Task07/spawn_vs_fork_out.txt"))

t9_calc = esc(read_text(f"{REPO}/Task09/mri_io_calc_out.txt"))
t10_raw = esc(read_text(f"{REPO}/Task10/task10_results.txt"))

# ---------------------------------------------------------------------------
# 3. Task 1–12 Answer HTML Content
# ---------------------------------------------------------------------------
ANSWERS = {}

ANSWERS[1] = """
<div class="ans-banner">ANSWER — TASK 1: Ranked Requirements &amp; Evaluation of Hospital Environments</div>
<p>Each hospital subsystem places sharply different demands on the operating system. Ranking uses <b>1 = highest priority</b> to <b>5 = lowest priority</b>:</p>
<table>
  <tr>
    <th style="width:17%;">Environment (Scale)</th>
    <th style="width:9%;">Resp. Time</th>
    <th style="width:9%;">Reliab.</th>
    <th style="width:9%;">Thruput</th>
    <th style="width:8%;">Battery</th>
    <th style="width:9%;">Security</th>
    <th style="width:39%;">Justification &amp; Patient-Safety Criticality</th>
  </tr>
  <tr>
    <td><b>Bedside Monitors</b><br>(40 → 500 → 1,500)</td>
    <td><b>1</b> (≤10 ms)</td><td><b>2</b></td><td>4</td><td>5 (AC+UPS)</td><td>3</td>
    <td><b>Life-critical:</b> missed or delayed arrhythmia/SpO2 alarm risks cardiac arrest. Deterministic worst-case execution time (WCET) outranks throughput.</td>
  </tr>
  <tr>
    <td><b>Nurses’ Tablets</b><br>(10 → 120 → 360)</td>
    <td>3</td><td>4</td><td>5</td><td><b>1</b> (12h shift)</td><td><b>2</b></td>
    <td>Dead tablets break bedside medication checks; mobile Wi-Fi devices risk theft/loss, so encryption, lock-screen, and low-power scheduling dominate.</td>
  </tr>
  <tr>
    <td><b>Doctors’ Workst.</b><br>(→ 80 → 240)</td>
    <td><b>2</b></td><td>3</td><td>4</td><td>5 (AC)</td><td><b>1</b></td>
    <td>Access full EHRs, imaging, and prescribing orders. RBAC, MFA, and process isolation protect patient confidentiality and prevent tampering.</td>
  </tr>
  <tr>
    <td><b>Central DB Server</b><br>(Must never stop)</td>
    <td>4</td><td><b>1</b> (HA)</td><td>3</td><td>5 (UPS)</td><td><b>2</b></td>
    <td><b>Hospital-wide safety critical:</b> downtime halts meds, surgery records, and alerts across 500 beds. Zero-downtime updates and ACID integrity lead.</td>
  </tr>
  <tr>
    <td><b>MRI Imaging Srv.</b><br>(Multi-CPU)</td>
    <td>4</td><td><b>2</b></td><td><b>1</b> (GPU/SMP)</td><td>5 (AC)</td><td>3</td>
    <td>High-volume 3D reconstruction (500 MB+ scans) demands parallel CPU throughput and DMA bandwidth; reliability prevents corrupted diagnostic scans.</td>
  </tr>
  <tr>
    <td><b>Partner Hosp. Link</b><br>(3-hospital group)</td>
    <td>4</td><td><b>2</b></td><td>3</td><td>5 (AC)</td><td><b>1</b></td>
    <td>Cross-network transfer exposes PHI over external links; end-to-end encryption, mutual authentication, and fault-tolerant sync are paramount.</td>
  </tr>
</table>

<h3>Key Requirement Conflicts</h3>
<ul>
  <li><b>Fast deterministic response vs. many concurrent users/processes:</b> Time-sharing schedulers maximize fairness and average throughput, creating tail-latency spikes incompatible with a 10 ms alarm deadline.</li>
  <li><b>Security overhead vs. low latency / battery life:</b> Continuous TLS encryption, auditing, and memory sandboxing consume CPU cycles and battery power on tablets and add minor jitter on embedded devices.</li>
  <li><b>High reliability (fail-over &amp; redundancy) vs. cost and simplicity:</b> Active-active clustering and RAID storage raise hardware/admin complexity compared with a single workstation.</li>
</ul>

<h3>Lessons Applied from the History of Operating Systems</h3>
<ul>
  <li><b>Batch systems (1950s–60s):</b> High-throughput non-interactive job queues inform how the <b>MRI server</b> schedules offline scan reconstruction and overnight <b>database backups</b>.</li>
  <li><b>Time-sharing systems (1960s–70s):</b> Fair CPU slicing and multi-user memory protection apply to <b>doctors’ workstations</b> and concurrent <b>database queries</b>, not hard real-time alarms.</li>
  <li><b>Personal computing (1980s–90s):</b> Responsive GUIs, plug-and-play peripherals, and local caching guide <b>doctors’ desktop workstations</b>.</li>
  <li><b>Mobile/handheld systems (2000s–present):</b> Aggressive power gating (big.LITTLE, Doze), app sandboxing, and touch-first UX directly solve the <b>nurses’ tablet</b> shift-length battery concern.</li>
</ul>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Single General-Purpose OS Everywhere</div>
  <p>Running one desktop/server OS (e.g., standard Linux or Windows) across all devices simplifies image management conceptually, but fails safety and efficiency goals:</p>
  <pre>Pseudocode (General-Purpose OS scheduling a bedside alarm):
while (true) {
    run_next_fair_slice(CFS_queue);   // O(log N) tasks: background updates, UI, GC pauses
    if (sensor_alarm_ready) alert();  // Unbounded wait: worst-case delay = sum(other slices + IRQ locks)
}</pre>
  <ul>
    <li><b>Time / Response Complexity:</b> Scheduling queue lookup is <code>O(log N)</code>, but <i>worst-case alarm latency</i> is unbounded under non-preemptive kernel paths, paging, or updates (≫10 ms). By contrast, a fixed-priority hard RTOS guarantees <b><code>O(1)</code> priority dispatch</b> with bounded deadline ≤10 ms.</li>
    <li><b>Space (Memory) Complexity:</b> A general-purpose OS needs ~<b>2–4 GB RAM</b> and 20–40 GB storage per device (<code>O(M_full)</code>), whereas a minimal RTOS needs <b>tens of KB to a few MB</b>—an unnecessary 100×–1,000× memory waste on 500–1,500 monitors.</li>
    <li><b>Administration Effort:</b> Paradoxically <i>higher</i> safety risk: frequent OS patches trigger mandatory reboots (stopping the DB and monitors), bloat the attack surface, and require constant driver tuning for tablet battery life.</li>
  </ul>
</div>
"""

ANSWERS[2] = """
<div class="ans-banner">ANSWER — TASK 2: Judging the Operating-System Type for Each Environment</div>
<p>OS categories evaluated: <b>Mainframe</b> (huge I/O &amp; batch reliability), <b>Desktop</b> (interactive GUI), <b>Multiprocessor (SMP/AMP)</b> (parallel compute), <b>Distributed</b> (federated nodes across networks), <b>Clustered</b> (tightly coupled HA fail-over), <b>Hard Real-Time</b> (missed deadline = failure), <b>Soft Real-Time</b> (rare delay degrades quality), and <b>Handheld</b> (battery-constrained mobile).</p>

<table>
  <tr>
    <th style="width:18%;">Environment</th>
    <th style="width:22%;">Chosen OS Type</th>
    <th style="width:27%;">Why It Best Fits</th>
    <th style="width:33%;">Rejected Alternatives &amp; Reasons</th>
  </tr>
  <tr>
    <td><b>Bedside Monitors</b></td>
    <td><b>Hard Real-Time OS</b><br>(e.g., QNX Neutrino / FreeRTOS)</td>
    <td>Deterministic preemption, bounded interrupt latency, strict ≤10 ms alarm deadline, minimal footprint.</td>
    <td><i>Desktop/Soft RTOS:</i> unbounded GC/paging delays risk missed alarms. <i>Mainframe/Cluster:</i> excessive size and cost per bed.</td>
  </tr>
  <tr>
    <td><b>Nurses’ Tablets</b></td>
    <td><b>Handheld / Mobile OS</b><br>(Android Ent. / iPadOS)</td>
    <td>Touch UI, aggressive power management for 12 h shifts, sandboxed apps, MDM remote wipe.</td>
    <td><i>Desktop OS:</i> heavy background daemons drain batteries fast. <i>Hard RTOS:</i> lacks rich EHR ecosystem and Wi-Fi/UX apps.</td>
  </tr>
  <tr>
    <td><b>Doctors’ Workst.</b></td>
    <td><b>Desktop OS</b><br>(Linux / Windows 11)</td>
    <td>Multi-monitor clinical apps, DICOM viewers, keyboard/mouse productivity, enterprise AD/RBAC.</td>
    <td><i>Handheld OS:</i> weaker multi-window diagnostic workflow. <i>RTOS:</i> incompatible with commercial EHR/browser software.</td>
  </tr>
  <tr>
    <td><b>Central DB Server</b></td>
    <td><b>Clustered OS w/ Fail-over</b><br>(Linux + Pacemaker / Patroni)</td>
    <td>Zero-stop active-passive/active-active fail-over in seconds; rolling kernel/DB updates without halting service.</td>
    <td><i>Single Desktop/SMP:</i> single point of failure (SPOF). <i>Mainframe:</i> very high CapEx/licensing lock-in vs commodity HA clusters.</td>
  </tr>
  <tr>
    <td><b>MRI Imaging Srv.</b></td>
    <td><b>SMP Multiprocessor OS</b><br>(Linux x86_64)</td>
    <td>All CPUs share RAM &amp; run the same OS kernel, balancing MRI reconstruction threads evenly across cores.</td>
    <td><i>AMP (Asymmetric):</i> master-slave bottleneck; idle cores while one core is overloaded. <i>Handheld:</i> inadequate compute/DMA.</td>
  </tr>
  <tr>
    <td><b>Partner Hosp. Link</b></td>
    <td><b>Distributed OS Layer</b><br>(Linux + HL7 FHIR / mTLS)</td>
    <td>Transparent, fault-tolerant record sharing across 3 autonomous hospitals without single-site outage propagation.</td>
    <td><i>Single Centralized DB:</i> WAN latency &amp; cross-hospital SPOF. <i>Tight Cluster:</i> impractical over wide-area hospital links.</td>
  </tr>
</table>

<h3>Symmetric (SMP) vs. Asymmetric (AMP) Multiprocessing for the MRI Server</h3>
<p><b>SMP is selected</b> for the MRI imaging server because every processor runs an equal copy of the OS and shares physical memory, allowing the scheduler to dynamically spread parallel FFT/reconstruction threads across all idle cores with near-linear speedup. In contrast, <b>AMP</b> designates one master CPU to run the OS and assign fixed tasks to worker CPUs, creating a master-CPU scheduling bottleneck and imbalanced core utilization under variable scan sizes.</p>

<h3>Clustered System with Fail-over for the Database Server</h3>
<p>An asymmetric <b>active-passive HA cluster</b> (with a synchronous standby node and shared/replicated WAL storage) uses heartbeat probes. On primary failure—or planned OS patching—a virtual IP and DB ownership fail over automatically in <b>2–5 seconds</b>, satisfying the "must never stop" requirement across 500 beds and scaling cleanly to 3 hospitals via read replicas.</p>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Single Large SMP DB Server vs. Fail-over Cluster</div>
  <pre>Throughput (Amdahl's Law, serial fraction s):
  Single SMP (P cores):   Speedup(P) = 1 / (s + (1-s)/P)   -- bus/lock contention grows O(P)
  N-node Cluster (k req): Capacity ≈ N * T_node - O(N) replication overhead</pre>
  <ul>
    <li><b>Availability:</b> Single SMP has <b>1 SPOF</b> (power, motherboard, or kernel panic stops all 500 beds; patching requires outage). A 2–3 node fail-over cluster sustains <code>n-1</code> node failures with fail-over in seconds (~99.99%+ uptime).</li>
    <li><b>Cost:</b> High-end monolithic SMP servers scale <i>super-linearly</i> in price per core/RAM slot; clusters of commodity 2-socket servers cost substantially less while enabling incremental horizontal growth.</li>
    <li><b>Time (Throughput Scaling):</b> On one SMP, cache-coherency traffic and spinlocks cap speedup at <code>1/s</code> (diminishing returns past 32–64 cores). A cluster scales read throughput near-linearly (<code>O(N)</code>) across nodes.</li>
    <li><b>Space (Memory):</b> Single SMP holds one large shared pool (<code>O(M_max_board)</code>, limited by physical DIMM slots). A cluster aggregates memory across all nodes (<code>N × M_node</code>), though synchronous replication duplicates active working sets (2×–3× storage/RAM overhead).</li>
  </ul>
</div>
"""

ANSWERS[3] = f"""
<div class="ans-banner">ANSWER — TASK 3: Evaluating Operating-System Structures</div>
<table>
  <tr>
    <th style="width:16%;">OS Structure</th>
    <th style="width:14%;">Reliability</th>
    <th style="width:14%;">Performance</th>
    <th style="width:15%;">Ease of Update</th>
    <th style="width:20%;">Real-World Examples</th>
    <th style="width:21%;">Hospital Fit</th>
  </tr>
  <tr>
    <td><b>Simple / Monolithic</b></td>
    <td>Low (single fault crashes kernel)</td>
    <td><b>High</b> (direct function calls)</td>
    <td>Low (full kernel rebuild/reboot)</td>
    <td>Early UNIX, MS-DOS</td>
    <td>Too brittle &amp; hard to patch for modern hospital use.</td>
  </tr>
  <tr>
    <td><b>Layered</b></td>
    <td>Medium-High (clean contracts)</td>
    <td>Low-Medium (layer traversal cost)</td>
    <td>Medium (replace isolated layer)</td>
    <td>THE OS, partial model in OS/2</td>
    <td>Good design discipline; strict layering slows I/O paths.</td>
  </tr>
  <tr>
    <td><b>Microkernel</b></td>
    <td><b>Very High</b> (user-space drivers)</td>
    <td>Medium (IPC message overhead)</td>
    <td><b>High</b> (restart driver server live)</td>
    <td><b>QNX Neutrino</b>, Mach, L4/seL4</td>
    <td><b>Best for Bedside Monitors</b> (fault isolation + small TCB).</td>
  </tr>
  <tr>
    <td><b>Modular (LKM)</b></td>
    <td>High (mature core + isolated modules)</td>
    <td><b>Very High</b> (in-kernel speed)</td>
    <td><b>High</b> (<code>modprobe</code> / live patch)</td>
    <td><b>Linux</b> (ext4, drivers as <code>.ko</code>)</td>
    <td><b>Best for DB &amp; MRI Servers</b> (high I/O throughput).</td>
  </tr>
  <tr>
    <td><b>Hybrid</b></td>
    <td>High (balanced boundaries)</td>
    <td>High (critical paths in kernel)</td>
    <td>High (subsystem updates)</td>
    <td><b>Windows NT/11</b>, macOS, <b>Android</b>*</td>
    <td>Good fit for <b>Workstations &amp; Tablets</b> (rich UI + drivers).</td>
  </tr>
</table>
<p style="font-size:7.6pt;color:#444444;margin-top:-2pt;">*Note: <b>Android</b> uses a modular monolithic <b>Linux kernel</b> underneath a strictly <b>layered</b> user-space stack (HAL → ART Runtime → Java/Kotlin Framework → Apps). <b>FreeRTOS</b> uses a tiny single-address-space real-time kernel (~10 KB ROM) suited to low-power microcontrollers, whereas <b>QNX</b> is a full POSIX microkernel suited to higher-end bedside patient monitors.</p>

<div class="fig-wrap">
  <img src="file://{DIAG}/fig_os_structures.png" alt="OS Structures Comparison"/>
  <div class="fig-cap">Figure 3.1 — Kernel-vs-user boundary comparison for the Smart Hospital’s three primary OS structures.</div>
</div>

<h3>Defended Choices for Two Key Environments</h3>
<ul>
  <li><b>Bedside Patient Monitors → Microkernel (QNX Neutrino):</b> Only IPC, thread scheduling, and minimal memory/interrupt handling reside in privileged kernel space. Sensor, network, and display drivers run as isolated unprivileged user-space servers; if a network driver faults, the kernel stays alive and the alarm server continues meeting its ≤10 ms deadline.</li>
  <li><b>Central Database Server → Modular Monolithic (Linux):</b> DB engines make millions of VFS, page-cache, socket, and block-I/O calls per second. Keeping these subsystems inside one address space avoids IPC copy overhead while Loadable Kernel Modules (LKMs) and kernel live-patching allow hardware driver updates without rebooting the entire cluster node.</li>
</ul>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Monolithic Kernel vs. Microkernel on Bedside Monitors</div>
  <pre>Monolithic driver call: app -> syscall (1 trap) -> direct kernel fn call -> sysret     [O(1), 2 mode switches]
Microkernel IPC call:   app -> trap -> IPC -> driver server -> trap -> IPC -> app       [O(1), 4+ switches + copy]</pre>
  <ul>
    <li><b>Time Cost per Service Request:</b> A monolithic kernel executes <b>1 syscall trap + 1 direct call</b> (typically sub-microsecond), whereas a microkernel incurs <b>2+ context switches and IPC message passing</b> (~2×–10× slower per call). However, bedside sensor sampling runs at modest rates (Hz–kHz), so even a few microseconds of IPC is negligible relative to the 10 ms (10,000 µs) deadline.</li>
    <li><b>Memory Taken by Kernel:</b> Monolithic kernels bundle all filesystems, network stacks, and drivers in privileged RAM (several MB to tens of MB). A microkernel core occupies a much smaller trusted memory footprint (KB to ~1 MB), reducing attack surface and verification cost.</li>
    <li><b>Effect of a Faulty Driver:</b> In a monolithic kernel, a single NULL pointer or buffer overflow in a sensor/Wi-Fi driver triggers a <b>kernel panic</b>—silencing every bedside alarm immediately. In a microkernel, the faulty driver process crashes independently and is restarted by a supervisor without interrupting the alarm task.</li>
  </ul>
</div>
"""

ANSWERS[4] = """
<div class="ans-banner">ANSWER — TASK 4: Evaluating Operating-System Services Across Environments</div>
<p>Legend: <span class="badge">REQ</span> Required (enabled) &nbsp;&nbsp; <span class="badge">MIN</span> Minimal / stripped-down &nbsp;&nbsp; <span class="badge badge-no">EXCL</span> Excluded (omitted for speed, RAM, or safety)</p>

<table>
  <tr>
    <th style="width:18%;">OS Service</th>
    <th style="width:13%;">Monitors</th>
    <th style="width:13%;">Tablets</th>
    <th style="width:13%;">Workst.</th>
    <th style="width:14%;">DB Server</th>
    <th style="width:14%;">MRI Srv.</th>
    <th style="width:15%;">Partner Link</th>
  </tr>
  <tr><td><b>User Interface</b></td><td><span class="badge">MIN</span> Fixed waveform</td><td><span class="badge">REQ</span> Touch UI</td><td><span class="badge">REQ</span> Full GUI</td><td><span class="badge">MIN</span> CLI / SSH</td><td><span class="badge">MIN</span> CLI / Web</td><td><span class="badge badge-no">EXCL</span> Headless</td></tr>
  <tr><td><b>Program Exec.</b></td><td><span class="badge">REQ</span> Fixed RT tasks</td><td><span class="badge">REQ</span> Sandboxed</td><td><span class="badge">REQ</span> Multi-app</td><td><span class="badge">REQ</span> DB daemons</td><td><span class="badge">REQ</span> SMP workers</td><td><span class="badge">REQ</span> Sync svc.</td></tr>
  <tr><td><b>I/O Operations</b></td><td><span class="badge">REQ</span> Sensor ADC</td><td><span class="badge">REQ</span> Wi-Fi/Touch</td><td><span class="badge">REQ</span> USB/Disp.</td><td><span class="badge">REQ</span> RAID/NVMe</td><td><span class="badge">REQ</span> DMA/GPU</td><td><span class="badge">REQ</span> TLS NIC</td></tr>
  <tr><td><b>File Systems</b></td><td><span class="badge">MIN</span> Ring log only</td><td><span class="badge">REQ</span> App flash</td><td><span class="badge">REQ</span> Local+NFS</td><td><span class="badge">REQ</span> Journ./WAL</td><td><span class="badge">REQ</span> Large obj.</td><td><span class="badge">MIN</span> Queue/log</td></tr>
  <tr><td><b>Communication</b></td><td><span class="badge">MIN</span> HL7 alert TX</td><td><span class="badge">REQ</span> Wi-Fi/TLS</td><td><span class="badge">REQ</span> LAN/HTTPS</td><td><span class="badge">REQ</span> Cluster+SQL</td><td><span class="badge">REQ</span> PACS/DICOM</td><td><span class="badge">REQ</span> mTLS API</td></tr>
  <tr><td><b>Error Detection</b></td><td><span class="badge">REQ</span> Watchdog/CRC</td><td><span class="badge">REQ</span> Crash/batt.</td><td><span class="badge">REQ</span> ECC/logs</td><td><span class="badge">REQ</span> ECC/WAL/HA</td><td><span class="badge">REQ</span> Checksums</td><td><span class="badge">REQ</span> Retry/ACK</td></tr>
  <tr><td><b>Resource Alloc.</b></td><td><span class="badge">MIN</span> Static prio.</td><td><span class="badge">REQ</span> Power/CPU</td><td><span class="badge">REQ</span> Fair sched.</td><td><span class="badge">REQ</span> cgroups/NUMA</td><td><span class="badge">REQ</span> SMP affinity</td><td><span class="badge">REQ</span> Rate limit</td></tr>
  <tr><td><b>Accounting</b></td><td><span class="badge badge-no">EXCL</span> Not needed</td><td><span class="badge">MIN</span> Battery log</td><td><span class="badge">MIN</span> Login log</td><td><span class="badge">REQ</span> HIPAA audit</td><td><span class="badge">REQ</span> Job metrics</td><td><span class="badge">REQ</span> Xfer audit</td></tr>
  <tr><td><b>Protection &amp; Sec.</b></td><td><span class="badge">MIN</span> Signed FW/MMU</td><td><span class="badge">REQ</span> Enc./MDM</td><td><span class="badge">REQ</span> RBAC/MFA</td><td><span class="badge">REQ</span> Strict MAC</td><td><span class="badge">REQ</span> Encrypt/ACL</td><td><span class="badge">REQ</span> Zero-trust</td></tr>
</table>

<h3>Services Removed from Bedside Monitors (Smaller, Faster, Safer)</h3>
<p>Removing general-purpose multi-user shells, heavyweight desktop window managers, dynamic package managers, indexing daemons, printing stacks, full journaling filesystems (replaced by a tiny flash ring buffer), and billing/accounting shrinks the firmware image, eliminates background CPU jitter, shortens boot/recovery time to &lt;2 s, and minimizes the cyber-attack surface.</p>

<h3>Essential Services on the Central Database Server</h3>
<p>All core services except a graphical desktop are mandatory—especially <b>error detection</b> (ECC memory, checksums, write-ahead logs, hardware watchdogs), <b>resource allocation</b> (CPU/I/O cgroups preventing runaway reports from starving clinical queries), <b>communication</b> (replicated cluster heartbeats), <b>accounting</b> (immutable "who viewed which patient record and when" audit trails), and <b>protection &amp; security</b>.</p>

<h3>How the OS Protects One Patient’s Records from Another User’s Programs</h3>
<ul>
  <li><b>Virtual Memory &amp; Page Tables (Hardware MMU):</b> Each process gets an isolated virtual address space; user A’s program cannot address user B’s memory pages without triggering a segmentation fault.</li>
  <li><b>UID/GID, POSIX Permissions &amp; ACLs:</b> Patient files/DB tables are owned by the DB service account; arbitrary doctor/nurse logins cannot read raw files directly.</li>
  <li><b>Mandatory Access Control (SELinux / AppArmor) &amp; Role-Based Access:</b> Confines even compromised web/DB processes to least-privilege resources.</li>
  <li><b>Encryption &amp; IPC Controls:</b> Disk encryption (LUKS/AES) protects data at rest; TLS protects network traffic; namespace/cgroup isolation separates tenants or partner services.</li>
</ul>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Full Desktop OS vs. Reduced Handheld OS on Tablets</div>
  <pre>Extra battery drain ≈ (P_desktop_idle + P_bg_daemons - P_handheld_idle) × T_shift
Start-up latency    ≈ O(S_services)   [sequential/parallel init of extra daemons &amp; drivers]</pre>
  <ul>
    <li><b>Memory &amp; Storage (Space):</b> A full desktop OS consumes ~<b>2–4 GB RAM</b> and <b>20–40 GB</b> disk for unused services (print spoolers, legacy APIs, indexing, swap). A reduced handheld OS uses a fraction of storage and aggressively freezes background apps to reclaim RAM (<code>O(S_active)</code> vs <code>O(S_all)</code>).</li>
    <li><b>Start-up Time:</b> Booting dozens of desktop daemons lengthens cold boot time linearly with service count (<code>O(k)</code> extra units, often 20–45 s vs faster resume-from-deep-sleep on handhelds).</li>
    <li><b>Battery Life (Time):</b> Desktop OSes lack aggressive mobile wakelock management and ARM big.LITTLE core parking; constant polling/background services elevate idle wattage, cutting runtime well below a 12-hour nursing shift (<i>directly validating the clinical staff’s concern</i>).</li>
  </ul>
</div>
"""

ANSWERS[5] = f"""
<div class="ans-banner">ANSWER — TASK 5: Examining System Calls &amp; Real Linux <code>strace</code> Evidence</div>
<h3>1. Six Categories of System Calls (Hospital Examples)</h3>
<table>
  <tr><th style="width:21%;">Category</th><th style="width:34%;">Typical Linux / POSIX System Calls</th><th style="width:45%;">Smart Hospital Use Case</th></tr>
  <tr><td><b>Process Control</b></td><td><code>fork()</code>, <code>execve()</code>, <code>waitpid()</code>, <code>_exit()</code></td><td>DB shell launching backup scripts; spawning MRI worker processes.</td></tr>
  <tr><td><b>File Management</b></td><td><code>openat()</code>, <code>read()</code>, <code>write()</code>, <code>close()</code>, <code>lseek()</code></td><td>Storing patient records, reading DICOM scan slices, appending logs.</td></tr>
  <tr><td><b>Device Management</b></td><td><code>ioctl()</code>, <code>read()</code>, <code>write()</code>, <code>mmap()</code></td><td>Reading ADC sensor buffers on monitors; configuring MRI DMA channels.</td></tr>
  <tr><td><b>Information Maint.</b></td><td><code>clock_gettime()</code>, <code>getpid()</code>, <code>uname()</code>, <code>stat()</code></td><td>Timestamping vital-sign alarms accurately; logging audit events.</td></tr>
  <tr><td><b>Communication</b></td><td><code>socket()</code>, <code>connect()</code>, <code>send()</code>, <code>recv()</code>, <code>pipe()</code></td><td>Sending HL7 alerts to nurse tablets; replicating DB across cluster.</td></tr>
  <tr><td><b>Protection</b></td><td><code>chmod()</code>, <code>setuid()</code>, <code>mprotect()</code>, <code>capset()</code></td><td>Restricting EHR files to authorized clinical service accounts.</td></tr>
</table>

<h3>2. Step-by-Step Execution of <code>read(fd, buf, count)</code></h3>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_syscall_flow.png" alt="Step-by-step read() system call"/>
  <div class="fig-cap">Figure 5.1 — User-mode to kernel-mode transition during <code>read()</code> on x86-64 Linux.</div>
</div>
<ol>
  <li><b>Library Call:</b> The program calls the C wrapper <code>read(fd, buf, count)</code> in <code>glibc</code>.</li>
  <li><b>Parameter Setup &amp; Trap:</b> On x86-64 Linux, <code>glibc</code> loads syscall number <code>0</code> (<code>__NR_read</code>) into <code>rax</code>, <code>fd</code>→<code>rdi</code>, <code>buf</code>→<code>rsi</code>, <code>count</code>→<code>rdx</code>, and executes the hardware <code>syscall</code> instruction.</li>
  <li><b>Mode Switch (1 → 0):</b> CPU saves user RIP/RFLAGS, switches privilege level from CPL=3 (user) to CPL=0 (kernel), jumps to the kernel entry vector, and switches to the thread’s kernel stack.</li>
  <li><b>Kernel Dispatch &amp; Work:</b> Kernel validates <code>fd</code> and buffer address, indexes <code>sys_call_table[rax]</code> → <code>sys_read()</code> → VFS → page cache/filesystem/driver, and sleeps if disk I/O is required.</li>
  <li><b>Copy &amp; Return (0 → 1):</b> Kernel calls <code>copy_to_user()</code>, places bytes read (or <code>-errno</code>) into <code>rax</code>, restores user registers, and executes <code>sysret</code>. The C wrapper sets <code>errno</code> on error and returns to the caller.</li>
</ol>
<p><b>Three Parameter-Passing Methods:</b> (a) <b>Registers</b> (fastest; used directly on x86-64 Linux for up to 6 args: <code>rdi, rsi, rdx, r10, r8, r9</code>); (b) <b>Block/Table in memory</b> (address passed in a register when args exceed register count, e.g., legacy Linux <code>mmap</code> or <code>io_uring</code>); (c) <b>Stack</b> (pushed by caller and popped by OS, common in older ABIs like classic 32-bit conventions).</p>

<h3>3. Real Program Execution &amp; <code>strace</code> Evidence (Ubuntu 24.04.5, gcc 13.3.0)</h3>
<p>Source: <code>Task05/syscall_demo.c</code> (writes and reads back a 44-byte patient note via <code>open()</code>, <code>write()</code>, <code>read()</code>, <code>close()</code>):</p>
<pre>{t5_demo_code}</pre>
<p><b>Command:</b> <code>gcc -std=c11 -Wall -Wextra -pthread syscall_demo.c -o syscall_demo &amp;&amp; strace -e trace=openat,read,write,close ./syscall_demo</code></p>
<pre>{t5_strace_detail}</pre>
<p>Notice the first <code>openat</code>/<code>read</code>/<code>close</code> calls are the dynamic linker loading <code>libc.so.6</code>; lines 6–11 are our program’s exact <code>openat → write(44 B) → close → openat → read(44 B) → close</code> sequence, followed by <code>printf</code>’s <code>write(1, ..., 59)</code>. <code>strace -c</code> summary (40 total syscalls, 0.389 ms kernel time):</p>
<pre>{t5_strace_sum}</pre>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: <code>fopen/fread/fwrite</code> vs. Raw <code>open/read/write</code></div>
  <p>Measured on this VM with <code>Task05/stdio_compare.c</code> reading a <b>100,000-byte</b> file (<code>strace -c -e trace=read</code>; note +1–2 baseline <code>read()</code> calls come from dynamic linker loading <code>libc.so.6</code>):</p>
  <pre>{t5_stdio_vs_raw}</pre>
  <ul>
    <li><b>Time (Syscall Count):</b> Raw unbuffered calls require <b><code>⌈n/b⌉ + 1</code></b> <code>read()</code> syscalls (100,001 for <code>b=1</code>, taking <b>1.135 s</b> kernel time under ptrace). <code>stdio</code> internally buffers into a <b>4096-byte (BUFSIZ=8192/4096)</b> chunk, reducing syscalls to <b><code>≈ ⌈n/4096⌉</code></b> (~25 file reads regardless of <code>b=1</code> or <code>b=512</code>!).</li>
    <li><b>Space (Extra Buffer):</b> <code>stdio</code> allocates an extra user-space buffer per open <code>FILE*</code> stream (<code>O(4 KiB–8 KiB)</code> per stream; negligible on servers, worth noticing on tiny microcontrollers with thousands of open streams).</li>
  </ul>
</div>
"""

ANSWERS[6] = f"""
<div class="ans-banner">ANSWER — TASK 6: Evaluating the Cost of System Calls &amp; <code>mmap()</code> Comparison</div>
<h3>1. Why a System Call Costs Far More Than a Function Call</h3>
<p>An ordinary C function call stays entirely in user mode (a few CPU cycles to push a return address and jump). A system call incurs: (1) privilege-level trap and return (<code>syscall</code>/<code>sysret</code>), (2) saving/restoring register state and switching to the kernel stack, (3) Spectre/Meltdown mitigations (KPTI/retpoline/IBRS where active), (4) pointer/permission validation and VFS dispatch, and (5) CPU cache/TLB pollution from kernel code touching different addresses—typically <b>hundreds to thousands of cycles</b> per call.</p>

<h3>2. Executed Program Output &amp; Verification Under <code>strace -c</code></h3>
<p><i>Honesty note:</i> The starter code box on Page 5 of the original PDF contained a blank grey rectangle; the C11 implementation shown inside Page 5 above (<code>Task06/copy_buf_count.c</code>) was reconstructed to match the exact expected output using a <b>10,000-byte</b> file (<code>sample_10000.txt</code>).</p>
<p><b>Compile &amp; run:</b> <code>gcc -std=c11 -Wall -Wextra -pthread copy_buf_count.c -o copy_buf_count &amp;&amp; ./copy_buf_count</code></p>
<pre>{t6_out}</pre>
<p><b>Match check:</b> Output matches the expected output verbatim: <b>10001</b> (10,000 data + 1 EOF), <b>21</b> (⌈10000/512⌉ = 20 + 1 EOF), and <b>4</b> (⌈10000/4096⌉ = 3 + 1 EOF). Total <code>read()</code> calls inside our program = 10,001 + 21 + 4 = <b>10,026</b>.</p>
<p><b><code>strace -c ./copy_buf_count</code> measured output:</b></p>
<pre>{t6_strace}</pre>
<p><b>Why <code>strace -c</code> reports 10,027 <code>read()</code> calls (+1 extra):</b> 10,026 calls come from our three copy loops plus <b>1 extra <code>read()</code></b> issued by the dynamic loader (<code>ld-linux</code>) reading the ELF header of <code>libc.so.6</code> at startup (confirmed earlier in Task 5’s detailed trace!). Similarly, <code>write()</code> reports 10,000 + 20 + 3 = 10,023 file writes + 1 stdout <code>write()</code> from <code>printf()</code> = <b>10,024</b>.</p>

<h3>3. Measured Buffer-Size Performance &amp; Optimal Backup Buffer Size (10 MiB Warm Runs, Median of 3)</h3>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_task6_bench.png" alt="Task 6 10 MiB Copy Benchmark"/>
  <div class="fig-cap">Figure 6.1 — Actual measured median wall time (left) and peak RSS memory (right) copying a 10 MiB file on Ubuntu 24.04.5.</div>
</div>
<table>
  <tr><th>Method / Buffer Size</th><th><code>read()</code> calls</th><th><code>write()</code> calls</th><th>Median Wall (ms)</th><th>Peak RSS (KiB)</th><th>Notes</th></tr>
  <tr><td><code>read/write</code>, 64 B</td><td>163,841</td><td>163,840</td><td><b>101.99</b></td><td>512</td><td>Syscall-bound (heavy kernel CPU time: 0.06–0.10 s)</td></tr>
  <tr><td><code>read/write</code>, 512 B</td><td>20,481</td><td>20,480</td><td><b>22.47</b></td><td>512</td><td>4.5× faster than 64 B</td></tr>
  <tr><td><code>read/write</code>, 4 KiB</td><td>2,561</td><td>2,560</td><td><b>9.30</b></td><td>512</td><td>Matches OS page size; matches <code>stdio</code> buffering</td></tr>
  <tr><td><b><code>read/write</code>, 64 KiB</b></td><td><b>161</b></td><td><b>160</b></td><td><b>5.88</b></td><td><b>512</b></td><td><b>Recommended sweet spot</b> (minimal RAM, fast I/O)</td></tr>
  <tr><td><code>read/write</code>, 1 MiB</td><td>11</td><td>10</td><td><b>4.29</b></td><td>1,408</td><td>Fastest, slightly larger user buffer</td></tr>
  <tr><td><code>mmap()</code> + <code>memcpy()</code></td><td>1 (linker only)</td><td>1 (stdout)</td><td><b>9.69</b></td><td><b>20,912</b></td><td>44 total syscalls, but maps 2×10 MiB into RSS!</td></tr>
</table>
<p><b>Recommendation for Hospital Backup Program:</b> Use a <b>64 KiB – 1 MiB buffer</b> (64 KiB is ideal for general concurrency; 1 MiB for dedicated sequential backup streams). Cutting syscalls from 327,681 (64 B) to 321 (64 KiB) delivers a <b>17.3× speedup</b> while keeping RSS at just 512 KiB. Library buffering (<code>fread</code>/<code>fwrite</code>) automatically coalesces small app writes into ~4–8 KiB chunks, giving large gains over byte-at-a-time syscalls—though explicit 64 KiB+ buffers still beat default 4 KiB buffering for bulk database dumps.</p>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: <code>mmap()</code> vs. <code>read()/write()</code></div>
  <pre>Pseudocode: in = mmap(NULL, sz, PROT_READ, MAP_PRIVATE, fd_in, 0);
            out = mmap(NULL, sz, PROT_READ|PROT_WRITE, MAP_SHARED, fd_out, 0);
            memcpy(out, in, sz);  munmap(...);</pre>
  <ul>
    <li><b>Syscall Count (Time):</b> <code>O(1)</code> setup calls (~2 <code>mmap</code> + <code>ftruncate</code> + 2 <code>munmap</code>) vs. <code>O(n/b)</code> for <code>read()/write()</code>. Measured <code>strace -c</code> on 10 MiB: <b>44 total syscalls</b> (zero file <code>read</code>/<code>write</code>). However, each newly touched 4 KiB page still triggers a <b>minor page fault</b>, making <code>mmap</code> (9.69 ms) slightly <i>slower</i> than 64 KiB <code>read/write</code> (5.88 ms) for a single-pass copy!</li>
    <li><b>Kernel ↔ User Copying:</b> <code>mmap()</code> eliminates the explicit user-space bounce buffer copy (maps page cache directly into process virtual address space). <code>read()/write()</code> copies bytes once between kernel page cache and the user buffer.</li>
    <li><b>Memory for Very Large Files (Space):</b> Peak RSS for 10 MiB <code>mmap</code> jumped to <b>20,912 KiB (~20.4 MiB)</b> because both input and output mappings stayed resident simultaneously (<code>O(n)</code> virtual address space and working set pressure for multi-GB DB backups). <code>read()/write()</code> keeps user memory strictly <b><code>O(b)</code></b> (constant 64 KiB–1 MiB even for a 100 GB backup).</li>
  </ul>
</div>
"""

ANSWERS[7] = f"""
<div class="ans-banner">ANSWER — TASK 7: Process Control System Calls &amp; <code>stdio</code> Buffering Analysis</div>
<h3>1. Roles of Core Process Control Calls</h3>
<ul>
  <li><b><code>fork()</code>:</b> Creates a child process by cloning the parent’s PCB and page tables using <b>Copy-on-Write (CoW)</b>. Returns child PID to parent, <code>0</code> to child, or <code>-1</code> on error.</li>
  <li><b><code>exec()</code> (e.g., <code>execlp()</code>):</b> Replaces the calling process’s code, data, heap, and stack with a new program image while preserving the same PID and open file descriptors (unless <code>O_CLOEXEC</code>). Never returns on success.</li>
  <li><b><code>wait()</code> / <code>waitpid()</code>:</b> Blocks (or polls) the parent until a child terminates, retrieves its exit status (decoded via <code>WIFEXITED</code> / <code>WEXITSTATUS</code>), and releases the child’s kernel process table entry.</li>
  <li><b><code>exit()</code> vs. <code>_exit()</code>:</b> <code>exit()</code> flushes user-space <code>stdio</code> buffers and runs <code>atexit()</code> handlers before calling the kernel; <code>_exit()</code> terminates immediately in the kernel without flushing inherited buffers.</li>
</ul>
<p><b>How a shell runs a command &amp; obtains exit status:</b> The shell parses the command line, calls <code>fork()</code>, configures redirections/pipes in the child, runs <code>exec*()</code> in the child, and calls <code>waitpid(pid, &amp;status, 0)</code> in the parent to read <code>WEXITSTATUS(status)</code>.</p>
<p><b>Zombie vs. Orphan Processes:</b> A <b>zombie</b> (<code>Z</code> state) has terminated, freed its memory, yet retains its PCB slot because the parent hasn’t called <code>wait()</code>; the OS clears it once reaped (or when the parent dies and PID 1 reaps it). An <b>orphan</b> is still running after its parent exited; Linux reparents it to <b>PID 1 (<code>systemd</code> / <code>init</code>)</b>, which automatically calls <code>wait()</code> when it exits.</p>
<p><b>Why <code>fork()</code> + <code>exec()</code> instead of a single "create process":</b> Decoupling creation from program loading lets shells cleanly set up <b>I/O redirections, pipes, environment variables, UID dropping, and working directory</b> in the child <i>between</i> <code>fork()</code> and <code>exec()</code> without bloating a single monolithic create-process API with dozens of parameters.</p>

<div class="fig-wrap">
  <img src="file://{DIAG}/fig_fork_exec_wait.png" style="max-width:78%;" alt="mini_shell process lifecycle"/>
  <div class="fig-cap">Figure 7.1 — Process lifecycle of <code>Task07/mini_shell.c</code> showing both jobs, CoW clones, and status reaping.</div>
</div>

<h3>2. Executed Program Output (Reconstructed Starter + Completed TODO 1)</h3>
<p><i>Honesty note:</i> Original PDF Page 6 code box was a blank grey rectangle; <code>Task07/mini_shell.c</code> was reconstructed in C11 to match the exact expected output.</p>
<pre>{t7_out}</pre>
<p><b>Redirected to file (<code>./mini_shell &gt; redirected_good.txt</code>):</b> Identical 5 lines (clean because both <code>fflush(stdout)</code> calls ran and Child 2 called <code>_exit(3)</code>).</p>

<h3>3. Why <code>stdout</code> Is Flushed Before <code>fork()</code> &amp; Actual Buggy-Variant Output</h3>
<p>When output goes to a <b>terminal</b>, <code>stdout</code> is <i>line-buffered</i> (flushed on <code>\n</code>). When redirected to a <b>file or pipe</b>, <code>glibc</code> switches <code>stdout</code> to <i>fully (block) buffered</i> (~4 KiB). Without <code>fflush(stdout)</code> before <code>fork()</code>, pending bytes stay in user-space memory and are <b>duplicated into the child’s address space</b>.</p>
<p><b>Actual output of <code>Task07/mini_shell_buggy.c</code></b> (2nd <code>fflush(stdout)</code> removed, <code>_exit(3)</code> changed to <code>exit(3)</code>, redirected to file):</p>
<pre>{t7_buggy_out}</pre>
<p>Because output was redirected to a file, <i>both</i> <code>"job 1 exit status 0\n"</code> and <code>"shell: running job 2\n"</code> remained buffered in the parent’s <code>stdout</code> when <code>fork()</code> cloned the process. Child 2 then called <code>exit(3)</code>, which flushed <i>its</i> inherited copy of the buffer to the file; when the parent returned from <code>main()</code>, the parent flushed <i>its</i> copy too—so both lines appeared <b>twice</b>!</p>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: <code>posix_spawn()</code> or Threads vs. <code>fork() + exec()</code></div>
  <p><b>Actual Linux measurement (<code>Task07/spawn_vs_fork.c</code>, 1,000 sequential <code>/bin/true</code> launches on Ubuntu 24.04.5):</b></p>
  <pre>{t7_spawn}</pre>
  <ul>
    <li><b>Launch Time (1,000 commands):</b> <code>posix_spawn()</code> finished in <b>983.25 ms</b> vs. <b>1274.06 ms</b> for <code>fork()+execve()</code> (<b>22.8% faster</b>). Internally on glibc/Linux, <code>posix_spawn()</code> uses <code>clone(CLONE_VM | CLONE_VFORK)</code>, skipping full page-table duplication while waiting until the child calls <code>execve()</code>. Running tasks as <b>threads</b> avoids <code>exec</code> entirely (see Task 10: ~41 ms for 1,000 sequential threads—~25× faster), but cannot execute arbitrary separate binaries cleanly.</li>
    <li><b>Memory Copied / Shared:</b> <code>fork()</code> marks parent page tables read-only CoW (<code>O(P_tables)</code> setup; copies modified 4 KiB pages on write). <code>posix_spawn()</code> shares the address space briefly via <code>vfork</code>-style semantics (<code>O(1)</code> page-table work). Threads share the full address space, heap, and open FDs.</li>
    <li><b>Isolation:</b> <code>fork()+exec()</code> and <code>posix_spawn()</code> give <b>full process isolation</b> (separate virtual memory; one crashing command cannot corrupt the shell/DB). Threads have <b>no memory isolation</b>—a single segfault or buffer overflow brings down the entire database process.</li>
  </ul>
</div>
"""

ANSWERS[8] = """
<div class="ans-banner">ANSWER — TASK 8: Evaluating CPU States, Interrupts &amp; Hardware Protection</div>
<h3>1. Dual-Mode Operation, Privileged Instructions &amp; the Mode Bit</h3>
<p>Modern CPUs enforce hardware separation using a <b>mode bit</b> (e.g., x86 CPL ring bits): <b>Kernel mode (mode bit = 0, CPL = 0)</b> grants unrestricted access to hardware, page tables, and I/O devices; <b>User mode (mode bit = 1, CPL = 3)</b> restricts applications to their own virtual memory and non-privileged instructions.</p>
<p><b>Privileged instructions</b>—such as disabling interrupts (<code>cli</code>/<code>sti</code>), halting the CPU (<code>hlt</code>), loading page-table base registers (<code>mov cr3</code>), modifying timers, and direct port/MMIO access (<code>in</code>/<code>out</code>)—can execute <i>only</i> in kernel mode. If a user-mode program attempts one, the CPU raises a <b>General Protection Fault trap</b> and the OS terminates the offending process.</p>

<h3>2. Interrupts, Traps &amp; the Timer Interrupt</h3>
<ul>
  <li><b>Hardware Interrupts (Asynchronous):</b> Signals from external devices (patient sensor ADC threshold alert, network card packet, DMA completion) that pause the current instruction stream and jump to the kernel’s Interrupt Service Routine (ISR).</li>
  <li><b>Traps / Exceptions (Synchronous):</b> Software-initiated transitions caused by the executing instruction—intentional (<code>syscall</code>) or error (divide-by-zero, page fault, illegal instruction).</li>
  <li><b>Timer Interrupt:</b> A periodic programmable hardware tick (e.g., every 1–10 ms or tickless deadline timer) ensuring the OS <b>regains CPU control</b> from any looping or misbehaving task, guaranteeing preemptive scheduling and enforcing time slices.</li>
</ul>

<h3>3. Why Disabling Interrupts in User Programs Would Be Catastrophic on Monitors</h3>
<p>If any user process (e.g., a logging UI or network sync client) could execute <code>cli</code> to disable interrupts: (a) a bug or infinite loop would block <b>timer interrupts</b> (halting preemption permanently), (b) <b>sensor threshold interrupts</b> would be masked—silencing a life-critical cardiac alarm past the 10 ms deadline, and (c) watchdog/hardware reset mechanisms would be forced to reboot the entire bedside monitor mid-monitoring.</p>

<h3>4. How Hardware Prevents One Program from Reading Another’s Memory</h3>
<p>The <b>Memory Management Unit (MMU)</b> translates every virtual address through per-process <b>page tables</b> (cached in the <b>TLB</b>) whose base register (<code>CR3</code>) is writable only in kernel mode. Each page-table entry carries <code>Present</code>, <code>Read/Write</code>, <code>User/Supervisor</code>, and <code>NX</code> (no-execute) bits. Accessing an unmapped page or a kernel/other-process frame triggers a hardware page fault—making cross-patient memory snooping impossible even for buggy code.</p>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Polling vs. Interrupts on Bedside Monitors</div>
  <pre>Polling loop:  while (1) { if (read_sensor_reg() > CRIT) raise_alarm(); sleep(T_poll); }  // O(f_poll) checks/s
Interrupt ISR: on_sensor_irq() { wake_high_prio_alarm_task(); }                             // O(1) per abnormal event</pre>
  <ul>
    <li><b>Worst-Case Alert Delay (Time):</b> With polling at interval <code>T_poll</code>, worst-case detection latency is <b><code>T_poll + T_service</code></b> (if an event occurs just after a poll). To guarantee ≤10 ms, <code>T_poll</code> must be tiny (e.g., ≤1–2 ms) even when nothing is wrong. Hardware interrupts react immediately at the end of the current instruction with microsecond-scale latency (<code>T_irq + T_ISR</code>, typically <b>2–20 µs</b>).</li>
    <li><b>CPU Time &amp; Power Wasted:</b> Busy-wait polling burns up to <b>100% of one CPU core</b> continuously checking idle sensors (<code>O(T/T_poll)</code> wasted iterations), raising heat and power draw (critical on battery-backed mobile monitors). Interrupt-driven monitoring lets the CPU stay in low-power sleep states (<code>HLT</code>/<code>C-states</code>) 99%+ of the time, waking only on actual samples or critical threshold crossings.</li>
  </ul>
</div>
"""

ANSWERS[9] = f"""
<div class="ans-banner">ANSWER — TASK 9: Memory Hierarchy, Data Placement &amp; I/O Systems</div>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_memory_hierarchy.png" alt="Smart Hospital Memory Hierarchy"/>
  <div class="fig-cap">Figure 9.1 — Smart Hospital memory hierarchy with typical latency, capacity, and data placement (reference ranges).</div>
</div>

<h3>1. Data-Placement Plan &amp; I/O Method per Environment</h3>
<table>
  <tr><th style="width:18%;">Data / Device</th><th style="width:28%;">Primary Storage Placement</th><th style="width:21%;">I/O Method Chosen</th><th style="width:33%;">Justification</th></tr>
  <tr><td><b>Monitor Readings</b><br>(Live vitals)</td><td>Registers (threshold check) → L1/SRAM → RAM ring buffer → flash backup</td><td><b>Interrupt-driven I/O</b> (small periodic/alert words)</td><td>Tiny payloads (bytes per sample) need minimal latency and low CPU wake-up overhead; DMA setup cost would exceed copying a few bytes.</td></tr>
  <tr><td><b>Active Patient Records (EHR)</b></td><td>L3/DRAM DB buffer pool (hot) + NVMe SSD (live WAL/tables)</td><td>Interrupt + buffered block DMA (NVMe)</td><td>High random-read IOPS; DRAM caching avoids ~5–10 ms HDD seeks, turning lookups into ~100 ns hits.</td></tr>
  <tr><td><b>MRI Images</b><br>(500 MB+ / study)</td><td>DMA buffer in DRAM → NVMe staging → RAID HDD → Cloud/object archive</td><td><b>DMA (scatter-gather)</b></td><td>High-bandwidth sequential bursts; DMA moves full blocks straight to RAM while CPUs stay free for reconstruction.</td></tr>
  <tr><td><b>Legacy/Low-rate Peripherals</b></td><td>Device status registers</td><td><b>Programmed I/O (PIO)</b></td><td>Acceptable only for tiny boot/config registers or watchdog pokes (negligible frequency).</td></tr>
</table>

<h3>2. Effect of Caching on Record Look-up Speed (Illustrative Analytical Example)</h3>
<p>Suppose the database achieves a <b>95% RAM buffer-pool hit rate</b> (<code>t_RAM = 100 ns</code>) and a <b>5% miss rate</b> served by NVMe SSD (<code>t_SSD = 50 µs = 50,000 ns</code>) vs. HDD (<code>t_HDD = 8 ms = 8,000,000 ns</code>):</p>
<ul>
  <li><b>Effective Access Time (RAM + NVMe):</b> <code>0.95 × 100 ns + 0.05 × 50,000 ns = 2.60 µs</code> (<b>~19× faster</b> than uncached NVMe!).</li>
  <li><b>Effective Access Time (RAM + HDD):</b> <code>0.95 × 100 ns + 0.05 × 8,000,000 ns = 400.1 µs</code> (<b>~20× faster</b> than uncached HDD, and ~154× slower than NVMe-backed caching).</li>
</ul>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Word-by-Word Interrupt-Driven I/O vs. DMA (500 MB MRI Scan)</div>
  <p>Verified using <code>Task09/mri_io_calc.py</code> (assuming an illustrative <b>2 µs</b> per interrupt entry + ISR + return overhead):</p>
  <pre>{t9_calc}</pre>
  <ul>
    <li><b>Interrupt Count (Time):</b> Interrupt-driven I/O scales as <b><code>O(n / w)</code></b>—transferring 500 MB (SI) as 4-byte words triggers <b>125,000,000 interrupts</b> (~<b>250 s of pure CPU interrupt overhead</b>, saturating a core!). Scatter-gather DMA scales as <b><code>O(n / B)</code></b>—7,630 interrupts at 64 KiB blocks (~0.015 s CPU) or just <b>1 completion interrupt</b> for a chained descriptor ring (<b>125 million× fewer interrupts!</b>).</li>
    <li><b>Memory Buffers (Space):</b> Interrupt-driven I/O uses tiny word-sized registers/ring queues (<code>O(1)</code>), whereas DMA allocates contiguous or scatter-gather <b>DMA-capable pinned RAM buffers</b> (e.g., double-buffered 2 × 64 KiB – 16 MiB ring buffers in physical DRAM) so the device can stream continuously without stalling the CPU.</li>
  </ul>
</div>
"""

ANSWERS[10] = f"""
<div class="ans-banner">ANSWER — TASK 10: Real Linux Measurements &amp; Comparison</div>
<p><b>Test Environment:</b> Ubuntu 24.04.5 LTS (<code>x86_64</code>, kernel <code>6.18.65</code>), 4 vCPU Intel Xeon Platinum 8581C @ 2.10 GHz, 15 GiB RAM, <code>gcc 13.3.0</code>, <code>strace 6.8</code>, GNU <code>/usr/bin/time 1.9</code>. Every figure below is an <b>actual measured value</b> from this VM.</p>

<h3>1. Copy Program System Calls &amp; Time Under <code>strace -c</code> (1 MiB = 1,048,576 B)</h3>
<table>
  <tr><th>Buffer Size</th><th>App <code>read()</code></th><th><code>strace</code> <code>read</code>*</th><th>App <code>write()</code></th><th><code>strace</code> <code>write</code>*</th><th>Total Syscalls</th><th>Wall Time (<code>strace</code>)</th><th>Raw Wall Time (no <code>strace</code>)</th><th>Raw User / Sys</th></tr>
  <tr><td><b>1 B</b></td><td>1,048,577</td><td>1,048,578</td><td>1,048,576</td><td>1,048,577</td><td><b>2,097,155</b></td><td>111,011.1 ms</td><td>584.2 ms</td><td>0.09 s / <b>0.48 s</b></td></tr>
  <tr><td><b>64 B</b></td><td>16,385</td><td>—</td><td>16,384</td><td>—</td><td>32,769 (app)</td><td>—</td><td>9.0 ms</td><td>0.00 s / 0.01 s</td></tr>
  <tr><td><b>512 B</b></td><td>2,049</td><td>2,050</td><td>2,048</td><td>2,049</td><td><b>4,099</b></td><td>207.2 ms</td><td>73.0 ms†</td><td>0.00 s / 0.00 s</td></tr>
  <tr><td><b>4,096 B</b></td><td>257</td><td>258</td><td>256</td><td>257</td><td><b>515</b></td><td>31.8 ms</td><td>0.95 ms</td><td>0.00 s / 0.00 s</td></tr>
  <tr><td><b>65,536 B</b></td><td>17</td><td>18</td><td>16</td><td>17</td><td><b>35</b></td><td>3.2 ms</td><td><b>0.55 ms</b></td><td>0.00 s / 0.00 s</td></tr>
</table>
<p style="font-size:7.4pt;color:#444444;margin-top:-2pt;">*<code>strace</code> includes +1 dynamic-linker <code>read()</code> (loading <code>libc.so.6</code>) and +1 <code>printf()</code> stdout <code>write()</code>. †Single cold-cache spike on the 1 MiB 512 B run; compare with clean warm 10 MiB median runs in Task 6 (512 B = 22.47 ms vs. 4 KiB = 9.30 ms). Notice how <code>strace</code> ptrace adds ~190× overhead on 2.1 million 1-byte syscalls (111 s vs. 0.58 s)!</p>

<h3>2. Creating 1,000 Processes (<code>fork()</code>) vs. 1,000 Threads (<code>pthread_create()</code>)</h3>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_task10_bench.png" style="max-width:80%;" alt="Task 10 fork vs pthread and posix_spawn charts"/>
  <div class="fig-cap">Figure 10.1 — Measured wall-clock time for 1,000 <code>fork()</code> vs. <code>pthread</code> creations (left) and Task 7 <code>posix_spawn()</code> comparison (right).</div>
</div>
<table>
  <tr><th>Workload (N = 1,000)</th><th>Wall Time (ms)</th><th><code>time</code> User (s)</th><th><code>time</code> Sys (s)</th><th>Self <code>getrusage</code> Sys (ms)</th><th>Peak RSS (KiB)</th><th>Speedup vs. <code>fork()</code></th></tr>
  <tr><td><code>fork()</code> + <code>waitpid()</code></td><td><b>132.066</b></td><td>0.06 s</td><td>0.08 s</td><td>83.75 ms</td><td>512</td><td>1.00× (baseline)</td></tr>
  <tr><td><code>pthread_create()</code> + <code>join</code> (seq)</td><td><b>40.752</b></td><td>0.00 s</td><td>0.04 s</td><td>48.31 ms</td><td>512</td><td><b>3.24× faster</b></td></tr>
  <tr><td><code>pthread_create()</code> (1,000 conc.)</td><td><b>35.260</b></td><td>0.00 s</td><td>0.05 s</td><td>53.62 ms</td><td><b>8,576</b></td><td><b>3.75× faster</b></td></tr>
</table>

<p><b>Raw captured snippet (<code>Task10/task10_results.txt</code>):</b></p>
<pre>{"\n".join(t10_raw.splitlines()[:7])}</pre>

<h3>3. Do Measurements Support or Contradict Earlier Judgements?</h3>
<ul>
  <li><b>Supported:</b> Raising buffer size from 1 B → 64 KiB slashes syscalls by <b>61,681×</b> and drops raw 1 MiB copy time from 584 ms (<b>82% spent in kernel mode!</b>) to 0.55 ms (<b>1,062× faster</b>), directly validating Task 5 &amp; 6’s argument against unbuffered syscalls.</li>
  <li><b>Supported:</b> 1,000 <code>pthread</code> threads run <b>3.24×–3.75× faster</b> than 1,000 <code>fork()</code> processes because threads skip duplicating page tables and VMA structures—explaining why the MRI server should use SMP worker threads.</li>
  <li><b>Nuance discovered:</b> Linux’s <b>Copy-on-Write</b> keeps sequential <code>fork()</code> RSS small (512 KiB) when children exit immediately without mutating memory, whereas 1,000 <i>simultaneous</i> threads consume <b>8,576 KiB (~8.4 MiB)</b> of RSS for concurrent thread stacks and TLS (~8 KiB touched per thread stack). Also, <code>strace -c</code> inflates wall-clock time dramatically when syscall counts hit millions—benchmarks should always time <i>without</i> <code>strace</code> for wall-time truth.</li>
</ul>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Threads vs. Processes (Shared State Explanation)</div>
  <ul>
    <li><b>Creation Time:</b> Both are <code>O(1)</code> per thread; <code>fork()</code> is <code>O(P_tables)</code> to copy page-table descriptors even with CoW. Measured: <b>132.1 ms</b> (processes) vs. <b>40.8 ms</b> (sequential threads).</li>
    <li><b>Memory Footprint (Space):</b> Each process gets an independent virtual address space, page tables, signal masks, and FD table. Threads <b>share code, heap, globals, and open FDs</b>, allocating only their own <b>stack, registers, and TLS</b>—allowing fast zero-copy MRI slice sharing at the cost of requiring mutexes/locks and losing fault isolation.</li>
  </ul>
</div>
"""

ANSWERS[11] = """
<div class="ans-banner">ANSWER — TASK 11: Final Recommended &amp; Defended Smart Hospital OS Plan</div>
<table>
  <tr>
    <th style="width:16%;">Environment</th>
    <th style="width:19%;">OS Type &amp; Example</th>
    <th style="width:15%;">OS Structure</th>
    <th style="width:20%;">Core Services &amp; Protection</th>
    <th style="width:15%;">I/O Method</th>
    <th style="width:15%;">Evidence Basis</th>
  </tr>
  <tr>
    <td><b>Bedside Monitors</b><br>(500 beds)</td>
    <td>Hard RTOS<br>(QNX Neutrino)</td>
    <td>Microkernel (user-space drivers)</td>
    <td>Fixed RT sched., watchdog, signed FW, MMU isolation; strip GUI/acct.</td>
    <td>Interrupt-driven ADC + ring buffer</td>
    <td>Task 1–4, 8: ≤10 ms WCET; fault containment</td>
  </tr>
  <tr>
    <td><b>Nurses’ Tablets</b><br>(120 devices)</td>
    <td>Handheld OS<br>(Android Ent./iPadOS)</td>
    <td>Layered stack on modular kernel</td>
    <td>Power mgmt, app sandbox, FDE, MDM wipe, TLS 1.3</td>
    <td>Interrupt + Wi-Fi power-save</td>
    <td>Task 1, 4: 12 h battery shift + security</td>
  </tr>
  <tr>
    <td><b>Doctors’ Workst.</b><br>(80 desktops)</td>
    <td>Desktop OS<br>(Linux / Win 11)</td>
    <td>Modular / Hybrid</td>
    <td>RBAC, MFA, EHR/DICOM apps, audit logs, auto-patch</td>
    <td>Cached NVMe + GPU/display DMA</td>
    <td>Task 2–4: usability + clinical isolation</td>
  </tr>
  <tr>
    <td><b>Central DB Server</b><br>(HA Cluster)</td>
    <td>Clustered Linux<br>+ Pacemaker/Patroni</td>
    <td>Modular monolithic (LKMs)</td>
    <td>Active-passive fail-over, ECC, WAL, SELinux, full audit</td>
    <td>Buffered/DMA NVMe RAID + 64 KiB+ I/O</td>
    <td>Task 6 (17× faster @ 64 KiB), Task 10 (512 KiB RSS)</td>
  </tr>
  <tr>
    <td><b>MRI Imaging Srv.</b><br>(Multi-CPU)</td>
    <td>SMP Linux<br>(x86_64 multi-core)</td>
    <td>Modular monolithic (LKMs)</td>
    <td>SMP thread pool, cgroups, checksums, ACLs</td>
    <td>Scatter-gather DMA (1–500 IRQs/scan)</td>
    <td>Task 9 (125M vs 1 IRQ), Task 10 (threads 3.2× faster)</td>
  </tr>
  <tr>
    <td><b>Partner Link</b><br>(2 other hosp.)</td>
    <td>Distributed layer<br>(HL7 FHIR / mTLS)</td>
    <td>User-space svc. on hardened Linux</td>
    <td>Zero-trust mTLS, rate-limit, retry queues, audit trail</td>
    <td>Async TLS sockets + disk spool</td>
    <td>Task 2, 4: WAN resilience &amp; PHI secrecy</td>
  </tr>
</table>

<h3>Key Limitations and Risks of This Plan</h3>
<ul>
  <li><b>Operational Heterogeneity:</b> Staff must manage 4 distinct OS platforms (QNX, Android/iPadOS, Linux, Windows), requiring specialized RTOS/cluster skills and automated MDM/Ansible configuration management.</li>
  <li><b>Licensing &amp; Hardware Cost:</b> Commercial hard-RTOS certifications (QNX/IEC 62304) and multi-node HA database clusters cost more up-front than single commodity servers.</li>
  <li><b>WAN Partitioning Risk:</b> Temporary link loss between partner hospitals can cause stale reads unless explicit conflict-resolution rules (CRDTs/versioned FHIR records) and local read-write autonomy are enforced.</li>
  <li><b>Microkernel IPC Tuning:</b> On monitors with high-rate waveform displays, driver IPC paths must remain carefully profiled and pinned to prevent priority inversion (mitigated via priority inheritance).</li>
</ul>

<h3>Suitability When Scaling to Three Hospitals</h3>
<p><b>Yes, the plan scales cleanly</b> from 1 ward (40 monitors, 10 tablets) → 1 hospital (500 monitors, 120 tablets, 80 workstations) → <b>3 hospitals (1,500 monitors, 360 tablets, 240 workstations)</b>. Monitors operate autonomously on local networks (zero central-DB bottleneck for ≤10 ms alarms); each hospital keeps a local HA DB cluster with read replicas synced asynchronously across the federated HL7 FHIR layer; MRI compute scales horizontally by adding SMP nodes.</p>

<div class="alt-box">
  <div class="alt-title">Alternative Concept &amp; Complexity Analysis: Consolidating Everything onto VMs on Two Large Servers</div>
  <ul>
    <li><b>Monitor Response Time:</b> Virtualizing hard real-time monitors on shared hypervisors introduces <b>vCPU scheduling jitter, VM-exit overhead, and noisy-neighbor cache/memory contention</b> from MRI jobs—breaking deterministic ≤10 ms guarantees (unless strict real-time KVM + pinned isolated cores + SR-IOV are used, negating consolidation savings!).</li>
    <li><b>CPU &amp; Memory Overhead:</b> Running a hypervisor plus duplicate guest OS kernels wastes <b>~5–15% CPU</b> and <b>O(V × M_guest)</b> RAM across redundant page tables, kernel buffers, and ballooned memory (unlike bare-metal Linux servers or lightweight RTOS units).</li>
    <li><b>Reliability &amp; Blast Radius:</b> Placing monitors, DB, imaging, and partner gateway onto just <b>2 physical chassis</b> turns every server failure, firmware update, or power event into a <b>hospital-wide correlated outage</b> (50% capacity lost instantly; if a bedside monitor runs inside a central VM, a LAN switch fault silences all 500 alarms simultaneously!). Dedicated physical bedside monitors + separated HA DB nodes eliminate this single-chassis failure mode.</li>
  </ul>
</div>
"""

ANSWERS[12] = f"""
<div class="ans-banner">ANSWER — TASK 12 (Day-4 Design Challenge): Home Remote Monitoring &amp; Cloud Records</div>
<p><b>Overall Verdict: <span style="color:#000000;">MODIFY &amp; HYBRIDISE</span></b> (retain validated core hospital tiers; add two new edge/cloud tiers rather than throwing away the architecture).</p>

<div class="fig-wrap">
  <img src="file://{DIAG}/fig_hospital_redesign.png" alt="Day-4 Adapted Architecture"/>
  <div class="fig-cap">Figure 12.1 — Hybrid adapted architecture retaining on-premises hard-RTOS bedside safety while integrating home IoT and cloud records.</div>
</div>

<h3>A. Impact Analysis (2 Marks)</h3>
<ul>
  <li><b>OS Types Affected:</b> Two new environments emerge—<b>ultra-low-power embedded IoT monitors</b> in untrusted patient homes (replacing AC-powered hospital LAN monitors) and a <b>distributed multi-region cloud platform</b> replacing the simple 2-partner point-to-point link.</li>
  <li><b>OS Services Affected:</b> <i>Communication</i> shifts from private hospital VLANs to intermittent public internet (store-and-forward buffering, retries, MQTT/HTTPS); <i>File/Storage</i> on home devices must survive power cuts without corruption; <i>Resource Allocation</i> on home wearables demands deep sleep modes; <i>Accounting</i> requires cross-organization cloud audit logs (HIPAA/DISHA-aligned).</li>
  <li><b>Protection Mechanisms Affected:</b> Physical security is <b>lost</b> for home devices (risk of theft, tampering, rogue Wi-Fi, side-channel probing). Mandatory additions: hardware root-of-trust/Secure Boot, mutual TLS (mTLS) device certificates, encrypted flash, signed OTA firmware updates, zero-trust API gateway, and strict multi-tenant IAM/encryption-at-rest (KMS) in the cloud.</li>
</ul>

<h3>B. Evaluation of the Original Design (2 Marks)</h3>
<table>
  <tr><th style="width:17%;">Criterion</th><th style="width:41%;">Can Original Design Support Home Devices?</th><th style="width:42%;">Can Original Design Support Cloud Shared Records?</th></tr>
  <tr><td><b>Response Time</b></td><td><b>Partially No:</b> Public internet adds 20–500+ ms latency &amp; jitter—cloud <i>cannot</i> enforce a 10 ms bedside alarm. Home device must alarm <b>locally</b>.</td><td><b>Yes (with local cache):</b> Interactive EHR reads work over HTTPS/CDN, though urgent in-hospital queries must still hit a local cache/replica.</td></tr>
  <tr><td><b>Reliability</b></td><td><b>No:</b> Home Wi-Fi drops and power outages break always-connected assumptions; original monitors assumed hospital LAN + UPS.</td><td><b>Partially:</b> Original 2-node cluster wasn’t built for multi-AZ cloud elasticity or cross-hospital partition tolerance (CAP trade-offs).</td></tr>
  <tr><td><b>Security</b></td><td><b>No:</b> Private-LAN trust assumptions fail over the public internet without device attestation, mTLS, secure boot, and tamper resistance.</td><td><b>No:</b> Direct SQL/cluster replication cannot be exposed to the internet; needs zero-trust APIs, tenant isolation, and cloud HSM key management.</td></tr>
</table>

<h3>C. Adaptation / Redesign Plan (2 Marks)</h3>
<ul>
  <li><b>RETAIN (In-Hospital):</b> QNX microkernel bedside monitors (local ≤10 ms alarms), Android/iPadOS tablets, doctors’ workstations, and SMP Linux MRI reconstruction server (all validated by Tasks 1–11).</li>
  <li><b>ADD (Home Edge Tier):</b> <b>Embedded RTOS (FreeRTOS / Zephyr)</b> on home devices with local audible/visual alarm (independent of internet), tiny power-loss-safe flash ring buffer (store-and-forward), battery/deep-sleep profiles, hardware Secure Boot + TPM/SE chip, signed OTA updates, and mTLS MQTT/HTTPS telemetry.</li>
  <li><b>MODIFY (Records Tier → Cloud Distributed System):</b> Move shared master records to a <b>multi-AZ distributed cloud database</b> (cluster replication + automated backups + encrypted S3-style object store for MRI archives) accessed via an <b>HL7 FHIR Zero-Trust API Gateway</b> with RBAC/MFA and immutable audit trails. Keep a small <b>local read/write cache cluster</b> inside each hospital for survivability during ISP outages.</li>
</ul>

<h3>D. Evidence-Based Defence &amp; Trade-Offs (2 Marks)</h3>
<p><b>Why MODIFY &amp; HYBRIDISE instead of RETAIN or FULL REDESIGN:</b></p>
<ul>
  <li><b>Why not RETAIN:</b> Exposing the original LAN DB cluster directly to home devices violates zero-trust security, loses alarm reliability during ISP outages, and cannot scale cleanly to thousands of home endpoints.</li>
  <li><b>Why not FULL REDESIGN:</b> Ripping out validated QNX bedside monitors and SMP Linux MRI servers wastes capital and needlessly risks life-critical ≤10 ms local alarm guarantees—our Task 6 &amp; Task 10 measurements already confirmed Linux’s efficiency for buffered bulk I/O (64 KiB = 5.88 ms / 512 KiB RSS) and SMP threading (3.24× faster than <code>fork()</code>).</li>
  <li><b>Explicit Trade-Offs Accepted:</b> Adding cloud services introduces recurring OpEx, WAN dependency (mitigated by local hospital cache + home store-and-forward buffers), and eventual-consistency reconciliation across 3 hospitals—in exchange for elastic scaling to thousands of home patients, multi-AZ disaster recovery, and secure cross-hospital record sharing.</li>
</ul>
"""

# ---------------------------------------------------------------------------
# 4. Render all 12 Answer PDFs via headless Chrome
# ---------------------------------------------------------------------------
def build_answer_pdfs():
    for t in range(1, 13):
        out = f"{ANS_DIR}/ans_{t:02d}.pdf"
        render_html_pdf(ANSWERS[t], out)
        d = pymupdf.open(out)
        print(f"  Rendered Task {t:02d} answer -> {len(d)} page(s)")
        d.close()

# ---------------------------------------------------------------------------
# 5. Assemble final in-place PDF using clipped original vector sections + Answers
# ---------------------------------------------------------------------------
def make_a4(out_doc):
    return out_doc.new_page(width=596.0, height=842.0)

def place_slices_on_pages(out_doc, src_doc, slices, top_margin=46.0, bottom_limit=786.0, gap=6.0):
    """Places a list of (page_index_0based, y0, y1) verbatim vector slices from src_doc onto out_doc."""
    cur_page = make_a4(out_doc)
    y = top_margin
    for p_idx, y0, y1 in slices:
        h = y1 - y0
        if y + h > bottom_limit and y > top_margin + 1:
            cur_page = make_a4(out_doc)
            y = top_margin
        clip = pymupdf.Rect(0, y0, 596.0, y1)
        dest = pymupdf.Rect(0, y, 596.0, y + h)
        cur_page.show_pdf_page(dest, src_doc, p_idx, clip=clip)
        y += h + gap
    return cur_page, y

def append_answer(out_doc, ans_pdf_path, cur_page=None, cur_y=46.0, bottom_limit=786.0):
    """Appends an answer PDF; if cur_page has >= 220 pt left and ans fits nicely, starts directly below the question!"""
    ans_doc = pymupdf.open(ans_pdf_path)
    first_page = ans_doc[0]
    # Measure actual content height of first answer page using text/image bboxes
    blocks = first_page.get_text("blocks")
    max_y = 0
    for b in blocks:
        if b[3] > max_y:
            max_y = b[3]
    for img in first_page.get_image_info():
        if img["bbox"][3] > max_y:
            max_y = img["bbox"][3]
    needed_first = min(max_y + 10, 795) - 34.0  # subtract top margin

    start_idx = 0
    if cur_page is not None and len(ans_doc) == 1 and (bottom_limit - cur_y) >= needed_first:
        clip = pymupdf.Rect(0, 34.0, 596.0, max_y + 10)
        h = clip.height
        cur_page.show_pdf_page(pymupdf.Rect(0, cur_y + 6, 596.0, cur_y + 6 + h), ans_doc, 0, clip=clip)
        start_idx = 1

    for i in range(start_idx, len(ans_doc)):
        out_doc.insert_pdf(ans_doc, from_page=i, to_page=i)
    ans_doc.close()

def assemble_final_pdf():
    src = pymupdf.open(FILLED_ORIG)
    out = pymupdf.open()

    # 1. Original Cover Page (Page 1) — placeholders filled in place!
    out.insert_pdf(src, from_page=0, to_page=0)

    # 2. Original Page 2 (Scenario + Task 1) + Task 1 Answer
    out.insert_pdf(src, from_page=1, to_page=1)
    append_answer(out, f"{ANS_DIR}/ans_01.pdf")

    # 3. Task 2 (Page 3, y=62..394) + Answer 2
    cp, cy = place_slices_on_pages(out, src, [(2, 62, 394)])
    append_answer(out, f"{ANS_DIR}/ans_02.pdf", cp, cy)

    # 4. Task 3 (Page 3, y=390..722) + Answer 3
    cp, cy = place_slices_on_pages(out, src, [(2, 390, 722)])
    append_answer(out, f"{ANS_DIR}/ans_03.pdf", cp, cy)

    # 5. Task 4 (Page 3 y=718..765 + Page 4 y=64..317) + Answer 4
    cp, cy = place_slices_on_pages(out, src, [(2, 718, 765), (3, 64, 317)])
    append_answer(out, f"{ANS_DIR}/ans_04.pdf", cp, cy)

    # 6. Task 5 (Page 4, y=314..632) + Answer 5
    cp, cy = place_slices_on_pages(out, src, [(3, 314, 632)])
    append_answer(out, f"{ANS_DIR}/ans_05.pdf", cp, cy)

    # 7. Task 6 (Page 4 y=630..765 + FULL Page 5 filled code box + Page 6 y=64..140) + Answer 6
    place_slices_on_pages(out, src, [(3, 630, 765)])
    # Add full Page 5 cleanly (with filled code box and expected output!)
    out.insert_pdf(src, from_page=4, to_page=4)
    cp, cy = place_slices_on_pages(out, src, [(5, 64, 140)])
    append_answer(out, f"{ANS_DIR}/ans_06.pdf", cp, cy)

    # 8. Task 7 (Page 6 y=138..725 filled code box + Page 7 y=64..204) + Answer 7
    place_slices_on_pages(out, src, [(5, 138, 725)])
    cp, cy = place_slices_on_pages(out, src, [(6, 64, 204)])
    append_answer(out, f"{ANS_DIR}/ans_07.pdf", cp, cy)

    # 9. Task 8 (Page 7, y=202..481) + Answer 8
    cp, cy = place_slices_on_pages(out, src, [(6, 202, 481)])
    append_answer(out, f"{ANS_DIR}/ans_08.pdf", cp, cy)

    # 10. Task 9 (Page 7, y=478..762) + Answer 9
    cp, cy = place_slices_on_pages(out, src, [(6, 478, 762)])
    append_answer(out, f"{ANS_DIR}/ans_09.pdf", cp, cy)

    # 11. Task 10 (Page 8, y=86..382) + Answer 10
    cp, cy = place_slices_on_pages(out, src, [(7, 86, 382)])
    append_answer(out, f"{ANS_DIR}/ans_10.pdf", cp, cy)

    # 12. Task 11 (Page 8, y=379..712) + Answer 11
    cp, cy = place_slices_on_pages(out, src, [(7, 379, 712)])
    append_answer(out, f"{ANS_DIR}/ans_11.pdf", cp, cy)

    # 13. Task 12 / Day-4 Design Challenge (Page 9, y=64..562) + Answer 12
    cp, cy = place_slices_on_pages(out, src, [(8, 64, 562)])
    append_answer(out, f"{ANS_DIR}/ans_12.pdf", cp, cy)

    # 14. Original Mark Distribution (Page 9 y=559..775) + Original Page 10 (continuation + Submission + Viva)
    place_slices_on_pages(out, src, [(8, 559, 775), (9, 64, 420)], top_margin=48.0, bottom_limit=790.0, gap=10.0)

    # Stamp clean consistent footer matching original style on EVERY page (cover page included cleanly!)
    total = len(out)
    for i, page in enumerate(out):
        # White out original "Page 1" footer image area safely (y=795..820)
        page.draw_rect(pymupdf.Rect(50, 796, 546, 822), color=None, fill=(1, 1, 1))
        page.draw_line(pymupdf.Point(72, 796), pymupdf.Point(524, 796), color=(0.55, 0.55, 0.55), width=0.5)
        footer_text = f"CSA04 – Operating Systems – CO1 Assignment  |  D Raghul (192511115)  |  Page {i+1} of {total}"
        tw = pymupdf.get_text_length(footer_text, fontname="helv", fontsize=8.0)
        page.insert_text(pymupdf.Point((596.0 - tw) / 2, 809.5), footer_text,
                         fontname="helv", fontsize=8.0, color=(0.30, 0.30, 0.30))

    # Also add subtle running header on continuation pages (page 2+)
    for i in range(1, total):
        page = out[i]
        hdr = "Operating Systems (CSA04) — CO1 Assignment  |  D Raghul (192511115)"
        page.insert_text(pymupdf.Point(72, 28), hdr, fontname="helv", fontsize=7.2, color=(0.38, 0.38, 0.38))
        page.draw_line(pymupdf.Point(72, 32), pymupdf.Point(524, 32), color=(0.65, 0.65, 0.65), width=0.4)

    out.save(FINAL_PDF, garbage=4, deflate=True)
    out.save(FINAL_PDF_ART, garbage=4, deflate=True)
    print(f"SUCCESS: {FINAL_PDF} ({total} pages, {os.path.getsize(FINAL_PDF)/1024:.1f} KiB)")
    src.close()
    out.close()

if __name__ == "__main__":
    build_filled_original()
    build_answer_pdfs()
    assemble_final_pdf()
