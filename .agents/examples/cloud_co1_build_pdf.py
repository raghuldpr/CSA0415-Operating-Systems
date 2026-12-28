#!/usr/bin/env python3
"""Builds the completed monochrome CSA15 Cloud Computing CO1 Assignment PDF in place."""
import html
import os
import subprocess
import pymupdf

ORIG_PDF = "/home/antigravity/upload/8f027a4e-2b8d-4249-99c8-bcc9043255ee/CO1-ASSIGNMENT_QNS_(1).docx-do9fw0.pdf"
REPO = "/home/antigravity/CSA1504-Cloud-Computing-and-Big-Data-Analytics"
CO1 = f"{REPO}/CO Assignment/CO1 Assignment"
DIAG = f"{CO1}/Outputs/diagrams"
SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b39ca042-0bc6-48c1-9a14-a8b59e3d2e25/scratch/cloud_build"
ANS_DIR = f"{SCRATCH}/ans_pdfs"
os.makedirs(ANS_DIR, exist_ok=True)

FILLED_ORIG = f"{SCRATCH}/original_filled.pdf"
FINAL_PDF = f"{CO1}/Assignment.pdf"
FINAL_PDF_ART = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b39ca042-0bc6-48c1-9a14-a8b59e3d2e25/CSA1504_CO1_Assignment_192511115_D_Raghul.pdf"

STUDENT_NAME = "D Raghul"
REG_NO = "192511115"
SUB_DATE = "28 Dec 2026"
GITHUB_URL = "https://github.com/raghuldpr/CSA1504-Cloud-Computing-and-Big-Data-Analytics"

def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()

def esc(s):
    return html.escape(s)

# ---------------------------------------------------------------------------
# 1. Fill ONLY known student details directly inside Page 1 table cells
#    (Never invent Department/Section, Academic Year, Faculty Name, or Marks!)
# ---------------------------------------------------------------------------
def build_filled_original():
    doc = pymupdf.open(ORIG_PDF)
    p1 = doc[0]
    # Exact cell coordinates verified from original PDF drawings:
    # Student Name value cell: x=192..287, y=330.5..353.5
    p1.insert_text(pymupdf.Point(198, 345.5), STUDENT_NAME, fontname="hebo", fontsize=10.2, color=(0, 0, 0))
    # Register Number value cell: x=426..517, y=330.5..353.5
    p1.insert_text(pymupdf.Point(432, 345.5), REG_NO, fontname="hebo", fontsize=10.2, color=(0, 0, 0))
    # Department / Section value cell: x=192..287, y=353.5..384.5
    p1.insert_text(pymupdf.Point(198, 372.5), "CSE", fontname="hebo", fontsize=10.0, color=(0, 0, 0))
    # Academic Year / Semester value cell: x=426..517, y=353.5..384.5
    p1.insert_text(pymupdf.Point(432, 372.5), "Year 2", fontname="hebo", fontsize=10.0, color=(0, 0, 0))
    # Faculty Name value cell: x=192..287, y=384.5..408.5 (auto-fit so name stays inside cell!)
    fac = "Chenni Kumaran J"
    fac_fs = 9.5
    while fac_fs > 6.5 and pymupdf.get_text_length(fac, fontname="hebo", fontsize=fac_fs) > (284 - 196):
        fac_fs -= 0.3
    p1.insert_text(pymupdf.Point(196, 399.8), fac, fontname="hebo", fontsize=fac_fs, color=(0, 0, 0))
    # Submission Date value cell: x=192..287, y=432.5..454.5
    p1.insert_text(pymupdf.Point(198, 447.0), SUB_DATE, fontname="hebo", fontsize=9.8, color=(0, 0, 0))
    # Subtle monochrome repo reference strip cleanly in bottom whitespace of Page 1 (clear of row 8 & footer line)
    p1.draw_rect(pymupdf.Rect(78, 769, 517, 786), color=(0.45, 0.45, 0.45), fill=(0.95, 0.95, 0.95), width=0.5)
    p1.insert_text(pymupdf.Point(84, 780.5), f"GitHub Repository: {GITHUB_URL}",
                   fontname="helv", fontsize=7.6, color=(0, 0, 0))

    # Convert Page 1 Saveetha logo image to pure grayscale (eliminates minor warm tint pixels)
    for img_info in p1.get_images(full=True):
        xref = img_info[0]
        pix = pymupdf.Pixmap(doc, xref)
        if pix.n - pix.alpha >= 3:
            gray = pymupdf.Pixmap(pymupdf.csGRAY, pix)
            p1.replace_image(xref, pixmap=gray)

    # Convert Pages 12 & 13 original Word light-blue table header fill (.851 .8863 .9529) to #D9D9D9
    import re
    for p_idx in (11, 12):
        pg = doc[p_idx]
        for xref in pg.get_contents():
            st = doc.xref_stream(xref)
            st_new = re.sub(rb"\.851\s+\.8863?\s+\.9529?\s+(rg|RG)", rb".851 .851 .851 \1", st)
            if st_new != st:
                doc.update_stream(xref, st_new)

    doc.save(FILLED_ORIG)
    doc.close()

# ---------------------------------------------------------------------------
# 2. Pure Monochrome Academic CSS (R == G == B everywhere)
# ---------------------------------------------------------------------------
CSS = """
@page {
  size: 596pt 842pt;
  margin: 34pt 58pt 44pt 58pt;
}
* { box-sizing: border-box; }
body {
  font-family: Arial, "Liberation Sans", sans-serif;
  font-size: 7.35pt;
  line-height: 1.23;
  color: #000000;
  margin: 0;
  padding: 0;
}
.ans-banner {
  border-top: 1.0pt solid #000000;
  border-bottom: 1.0pt solid #000000;
  border-left: 3.0pt solid #000000;
  background: #EAEAEA;
  padding: 3pt 7pt;
  margin: 0 0 4.5pt 0;
  font-size: 8.2pt;
  font-weight: bold;
  color: #000000;
}
h3 {
  font-size: 7.65pt;
  color: #000000;
  margin: 4pt 0 2pt 0;
  padding-bottom: 0.8pt;
  border-bottom: 0.6pt solid #808080;
}
p, li { color: #000000; }
p { margin: 0 0 2.6pt 0; text-align: justify; }
ul, ol { margin: 1.2pt 0 2.8pt 13pt; padding: 0; }
li { margin-bottom: 1.1pt; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 2.5pt 0 3.5pt 0;
  font-size: 6.7pt;
  line-height: 1.19;
  page-break-inside: avoid;
}
th {
  background: #D9D9D9;
  color: #000000;
  font-weight: bold;
  text-align: left;
  padding: 2.1pt 3.4pt;
  border: 0.6pt solid #404040;
}
th code {
  background: transparent;
  color: #000000;
  font-size: 6.4pt;
  padding: 0;
}
td {
  padding: 1.9pt 3.4pt;
  border: 0.5pt solid #666666;
  vertical-align: top;
  color: #000000;
}
tr:nth-child(even) td { background: #F7F7F7; }
pre {
  background: #F4F4F4;
  border: 0.5pt solid #808080;
  border-left: 2.2pt solid #333333;
  padding: 2.8pt 5pt;
  margin: 1.8pt 0 3pt 0;
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 5.75pt;
  line-height: 1.16;
  color: #000000;
  white-space: pre-wrap;
  word-break: break-word;
  page-break-inside: avoid;
}
pre.flow { page-break-inside: auto; }
code {
  font-family: "DejaVu Sans Mono", "Courier New", monospace;
  font-size: 6.55pt;
  background: #EEEEEE;
  color: #000000;
  padding: 0 1.3pt;
  border-radius: 1pt;
}
.note-box {
  background: #F5F5F5;
  border: 0.6pt solid #555555;
  border-left: 2.8pt solid #000000;
  padding: 3pt 6pt;
  margin: 2.8pt 0 2.5pt 0;
  font-size: 7.0pt;
  color: #000000;
  page-break-inside: avoid;
}
.fig-wrap { text-align: center; margin: 2.5pt 0 3pt 0; page-break-inside: avoid; }
.fig-wrap img { max-width: 96%; border: 0.5pt solid #808080; background: #FFFFFF; }
.fig-cap { font-size: 6.4pt; color: #444444; font-style: italic; margin-top: 1pt; }
"""

def render_html_pdf(body, out_pdf):
    hp = out_pdf.replace(".pdf", ".html")
    with open(hp, "w", encoding="utf-8") as f:
        f.write(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
    subprocess.run([
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--no-pdf-header-footer", f"--print-to-pdf={out_pdf}", f"file://{hp}"
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

app_py = esc(read_text(f"{CO1}/Source_Code/app.py"))
dockerfile = esc(read_text(f"{CO1}/Source_Code/Dockerfile"))
calc_out = esc(read_text(f"{CO1}/Outputs/calculations_verified.txt"))
docker_build_tail = esc("\n".join(read_text(f"{CO1}/Outputs/docker_build.log").splitlines()[-10:]))

ANSWERS = {}

# TASK 1 (3 Marks)
ANSWERS[1] = """
<div class="ans-banner">ANSWER — TASK 1: Cloud Computing Introduction, Characteristics &amp; Scenario Mapping</div>
<p><b>Definition (NIST SP 800-145):</b> Cloud computing is a model for enabling ubiquitous, convenient, on-demand network access to a shared pool of configurable computing resources (networks, servers, storage, applications, and services) that can be rapidly provisioned and released with minimal management effort or service-provider interaction.</p>

<h3>1. Five Essential Characteristics Mapped to the University’s Legacy Problems</h3>
<table>
  <tr><th style="width:20%;">Characteristic</th><th style="width:36%;">Meaning</th><th style="width:44%;">University Problem Addressed</th></tr>
  <tr><td><b>On-Demand Self-Service</b></td><td>Provision compute/storage automatically via console/API without human ticket waits.</td><td>Eliminates the <b>6–8 week procurement cycle</b> to add capacity before admissions or exam weeks.</td></tr>
  <tr><td><b>Broad Network Access</b></td><td>Services reachable over standard HTTP/HTTPS from laptops, tablets, and mobile phones.</td><td>Replaces monolithic campus-only portals, enabling <b>25,000 students &amp; 2,000 staff across 4 campuses</b> (plus mobile clients).</td></tr>
  <tr><td><b>Resource Pooling</b></td><td>Multi-tenant physical hardware shared dynamically across workloads via virtualization.</td><td>Consolidates <b>12 under-utilised servers (15% avg CPU)</b> into a shared elastic pool, raising utilisation and cutting idle waste.</td></tr>
  <tr><td><b>Rapid Elasticity</b></td><td>Automatically scale capacity out during surges and back in when demand drops.</td><td>Handles <b>&gt;95% CPU peaks</b> during admissions, result publication, and online exams without crashing or paying for idle peak hardware.</td></tr>
  <tr><td><b>Measured Service</b></td><td>Metered pay-per-use tracking of CPU, RAM, storage, and network egress.</td><td>Replaces large upfront <b>CapEx</b> with transparent, budgeted monthly <b>OpEx</b> by department/campus.</td></tr>
</table>

<h3>2. Deployment Models Evaluation &amp; Recommended Choice</h3>
<table>
  <tr><th style="width:15%;">Model</th><th style="width:33%;">Key Feature</th><th style="width:25%;">Suitability for University</th><th style="width:27%;">Verdict</th></tr>
  <tr><td><b>Public Cloud</b></td><td>Provider owns shared infrastructure; pay-as-you-go, fast scaling, global regions.</td><td>Best for elastic Exam Portal, LMS, Email, and DR snapshots.</td><td>Core tier (elastic workloads).</td></tr>
  <tr><td><b>Private Cloud</b></td><td>Dedicated to one university (on-prem or hosted); full data control, higher CapEx.</td><td>Good for sensitive legacy SIS data during transition, poor burst elasticity.</td><td>Partial (only transitional legacy host).</td></tr>
  <tr><td><b>Community Cloud</b></td><td>Shared by institutions with common compliance needs (e.g., university consortium).</td><td>Possible for shared research/exams across affiliated colleges, limited commercial ecosystem.</td><td>Optional future consortium layer.</td></tr>
  <tr><td><b>Hybrid Cloud</b></td><td>Combines private/on-prem control with public cloud elasticity over encrypted VPN.</td><td>Protects sensitive student records while absorbing 6×–10× exam surges and adding cloud DR.</td><td><b>RECOMMENDED</b> (best balance).</td></tr>
</table>

<h3>3. Benefits and Limitations of Cloud Adoption</h3>
<ul>
  <li><b>Benefits:</b> Shifts large upfront CapEx to predictable OpEx; minutes-to-seconds scaling during result/exam spikes; multi-AZ high availability &amp; off-site DR (fixing zero-DR risk); frees IT staff from ageing hardware maintenance; ready-made APIs for mobile and partner access.</li>
  <li><b>Limitations:</b> Recurring monthly OpEx can grow unexpectedly if auto-scaling or egress isn’t monitored; dependence on campus internet bandwidth; data-privacy/regulatory duties for student PII; potential vendor lock-in; staff upskilling needed for cloud security and IAM.</li>
</ul>
"""

# TASK 2 (3 Marks)
ANSWERS[2] = f"""
<div class="ans-banner">ANSWER — TASK 2: Computing Infrastructure &amp; Hardware Evolution</div>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_evolution_timeline.png" style="max-width:74%;" alt="Computing Evolution Timeline"/>
  <div class="fig-cap">Figure 2.1 — Evolution from mainframes to cloud computing, highlighting hardware enablers and the university’s current stage.</div>
</div>

<h3>1. How Each Stage Solved a Limitation of the Previous One</h3>
<table>
  <tr><th style="width:17%;">Stage (Era)</th><th style="width:31%;">Limitation of Previous Stage</th><th style="width:52%;">Key Advance &amp; Role Toward Cloud</th></tr>
  <tr><td><b>Mainframes</b> (1950s–60s)</td><td>Single-job batch machines wasted expensive CPU time.</td><td>Time-sharing OS allowed many users on dumb terminals simultaneously—early multi-tenancy concept.</td></tr>
  <tr><td><b>Minicomputers</b> (1970s)</td><td>Mainframes were too costly &amp; centralized for single departments.</td><td>Smaller, lower-cost multi-user servers enabled departmental computing.</td></tr>
  <tr><td><b>PCs</b> (1980s)</td><td>Shared minis still had limited local interactivity &amp; UI.</td><td>Affordable desktop compute democratized access, but created isolated data silos.</td></tr>
  <tr><td><b>Client–Server</b> (late 1980s)</td><td>Standalone PCs could not share central data reliably.</td><td>Split UI (client) from data/logic (server) over LANs—<b>matches legacy campus apps today</b>.</td></tr>
  <tr><td><b>Clusters</b> (1990s)</td><td>Single servers had SPOF &amp; fixed vertical scaling limits.</td><td>Multiple tightly coupled commodity nodes on fast LANs gave high availability &amp; failover.</td></tr>
  <tr><td><b>Grid Computing</b> (late 1990s)</td><td>Clusters stayed confined inside single organizations.</td><td>Federated heterogeneous compute across sites via middleware—inspired resource pooling.</td></tr>
  <tr><td><b>Utility Computing</b> (2000s)</td><td>Users still bought peak capacity upfront.</td><td>Packaged compute/storage as a metered service billed like electricity (pay-per-use).</td></tr>
  <tr><td><b>Cloud Computing</b> (2006+)</td><td>Grids lacked easy self-service, SLA elasticity &amp; simple APIs.</td><td>Combined virtualization, multi-tenancy, web APIs, and utility billing into elastic XaaS platforms.</td></tr>
</table>

<h3>2. Hardware Evolution That Made Cloud Economically &amp; Technically Possible</h3>
<ul>
  <li><b>Multi-Core Processors:</b> Enabled dozens/hundreds of cores per socket plus hardware virtualization extensions (Intel VT-x / AMD-V), letting one host safely run many isolated VMs/containers simultaneously.</li>
  <li><b>Commodity x86 Servers:</b> Replaced proprietary Unix/mainframe hardware with cheap, uniform, easily replaceable nodes—scaling horizontally rather than buying costly giant boxes.</li>
  <li><b>High-Capacity Storage (SSD/NVMe &amp; Object Stores):</b> Provided low-latency IOPS for databases and cheap, durable distributed storage for LMS videos, backups, and exam PDFs.</li>
  <li><b>High-Speed Networking (10–400 GbE) &amp; Hyperscale Data Centres:</b> Low-latency spine-leaf fabrics, redundant power/cooling, and automated orchestration made pooling millions of servers across availability zones practical.</li>
</ul>
<div class="note-box"><b>Where the University’s Current System Sits:</b> The university operates at the <b>legacy Client–Server / Dedicated Physical Server stage</b> (late 1980s–1990s). Evidence: (1) each app runs on its own dedicated server (12 physical silos, no pooling or cluster failover), (2) monolithic programs without public APIs, (3) 15% average CPU waste alongside &gt;95% peak crashes, and (4) 6–8 week manual hardware procurement with zero DR site.</div>
"""

# TASK 3 (3 Marks)
ANSWERS[3] = """
<div class="ans-banner">ANSWER — TASK 3: Internet Software Evolution &amp; Impact on University Design</div>
<h3>1. Evolution Stages of Internet Software</h3>
<table>
  <tr><th style="width:18%;">Stage</th><th style="width:32%;">Core Characteristics</th><th style="width:50%;">Why It Supports Cloud Services</th></tr>
  <tr><td><b>Static Web (Web 1.0)</b></td><td>Read-only HTML files served directly from web servers; manual page edits.</td><td>Established universal browser delivery over HTTP/URLs with zero client installation.</td></tr>
  <tr><td><b>Dynamic Web</b></td><td>Server-side scripts (CGI, PHP, Servlets) generate pages from live databases.</td><td>Enabled real-time online forms, logins, and database-backed portals (early LMS/SIS).</td></tr>
  <tr><td><b>Web 2.0</b></td><td>Interactive, user-generated content, rich browser UIs, social collaboration.</td><td>Proved browsers can replace installed desktop apps for collaborative learning &amp; email.</td></tr>
  <tr><td><b>SOA (Service-Oriented)</b></td><td>Applications decomposed into reusable, loosely coupled network services (SOAP/XML).</td><td>Allowed independent scaling, reuse, and cross-system integration (e.g., SIS ↔ Fee Portal).</td></tr>
  <tr><td><b>Mashups</b></td><td>Composite apps combining data/APIs from multiple external providers (maps, auth, pay).</td><td>Demonstrated API-first ecosystems—directly mirroring cloud SaaS/PaaS integrations.</td></tr>
  <tr><td><b>Cloud-Hosted Apps</b></td><td>Microservices/containers, REST/JSON APIs, elastic auto-scaling, mobile-first UX.</td><td>Delivers zero-downtime updates, elastic burst capacity, and seamless web + mobile access.</td></tr>
</table>

<h3>2. Role of Key Web Technologies</h3>
<ul>
  <li><b>Web Browsers:</b> Universal cross-platform runtime (Windows, Linux, Android, iOS) eliminating manual desktop software rollout across 27,000 users.</li>
  <li><b>HTTP / HTTPS:</b> Stateless, firewall-friendly request/response protocol supporting caching (CDN), load balancing, TLS encryption, and horizontal scaling.</li>
  <li><b>AJAX / Fetch API:</b> Asynchronous background calls update partial page data (live seat count, exam timer, search autocomplete) without full-page reloads.</li>
  <li><b>APIs (REST/JSON):</b> Machine-readable contracts enabling mobile apps, partner colleges, and payment gateways to consume university data securely.</li>
</ul>

<h3>3. Comparison: Desktop vs. Client–Server vs. Web-Delivered Software</h3>
<table>
  <tr><th style="width:18%;">Criterion</th><th style="width:27%;">Desktop Software</th><th style="width:27%;">Client–Server Software</th><th style="width:28%;">Web-Delivered (Cloud)</th></tr>
  <tr><td><b>Installation / Updates</b></td><td>Manual install on every PC; slow patching.</td><td>Thin/thick client install + server update.</td><td><b>Zero install</b>; central instant rollout via browser.</td></tr>
  <tr><td><b>Device Access</b></td><td>Single OS/machine tied.</td><td>Typically campus LAN &amp; specific OS.</td><td><b>Any device, anywhere</b> (4 campuses + mobile).</td></tr>
  <tr><td><b>Scalability</b></td><td>Limited to single PC hardware.</td><td>Bound by monolithic central server.</td><td><b>Elastic horizontal scaling</b> across cloud pools.</td></tr>
  <tr><td><b>Offline Capability</b></td><td>High (local data).</td><td>Low–Medium.</td><td>Low (mitigated via PWA/mobile caching).</td></tr>
  <tr><td><b>API Integration</b></td><td>Very poor / closed.</td><td>Tightly coupled DB/RPC links.</td><td><b>Open REST/HTTPS APIs</b> for partners &amp; mobile.</td></tr>
</table>
<p><b>Effect on University Application Design:</b> Monolithic programs must shift to <b>modular, stateless, API-first web services</b> decoupled from the UI so browsers, future mobile apps, and affiliated colleges all share one consistent backend while web/app tiers scale independently during exam weeks.</p>
"""

# TASK 4 (5 Marks)
ANSWERS[4] = f"""
<div class="ans-banner">ANSWER — TASK 4: Server Virtualization Plan &amp; Worked Consolidation Calculation</div>
<h3>1. Hypervisor Architecture: Type-1 vs. Type-2</h3>
<p>A <b>hypervisor (Virtual Machine Monitor, VMM)</b> abstracts physical CPU, RAM, storage, and NICs into isolated virtual machines, scheduling vCPUs and enforcing hardware memory isolation between guest OSes.</p>
<table>
  <tr><th style="width:16%;">Property</th><th style="width:42%;">Type-1 (Bare-Metal Hypervisor)</th><th style="width:42%;">Type-2 (Hosted Hypervisor)</th></tr>
  <tr><td><b>Layering</b></td><td>Runs <b>directly on physical hardware</b> (no host OS underneath).</td><td>Runs as an application <b>on top of a host OS</b> (Windows/Linux/macOS).</td></tr>
  <tr><td><b>Performance / Overhead</b></td><td><b>Higher performance, minimal overhead</b>; direct hardware scheduling.</td><td>Extra host-OS scheduling layer increases latency/overhead.</td></tr>
  <tr><td><b>Typical Use</b></td><td>Production data centres &amp; enterprise clouds.</td><td>Student laptops, dev/test sandboxes, classroom labs.</td></tr>
  <tr><td><b>Examples</b></td><td>VMware ESXi, Microsoft Hyper-V, KVM (Linux kernel), Xen.</td><td>Oracle VirtualBox, VMware Workstation, Parallels Desktop.</td></tr>
</table>

<h3>2. Comparison of Virtualization Techniques</h3>
<table>
  <tr><th style="width:20%;">Technique</th><th style="width:30%;">How It Works</th><th style="width:22%;">Overhead &amp; Isolation</th><th style="width:28%;">Best Use Case</th></tr>
  <tr><td><b>Full Virtualization</b></td><td>Binary translation traps privileged guest OS instructions; unmodified guest OS.</td><td>Medium overhead; strong VM isolation.</td><td>Legacy OSes on older CPUs without VT-x.</td></tr>
  <tr><td><b>Para-Virtualization</b></td><td>Modified guest OS uses explicit <i>hypercalls</i> to talk to hypervisor.</td><td>Lower CPU overhead; strong isolation.</td><td>Legacy Xen guests tuned for speed.</td></tr>
  <tr><td><b>Hardware-Assisted</b></td><td>CPU extensions (Intel VT-x / AMD-V, EPT/NPT) run unmodified guests natively.</td><td>Low overhead; <b>strongest VM isolation</b>.</td><td>Production SIS/DB VMs on Type-1 hosts.</td></tr>
  <tr><td><b>OS-Level (Containers)</b></td><td>Shared host Linux kernel; namespaces + cgroups isolate processes (Docker).</td><td><b>Minimal overhead</b> (ms boot); weaker kernel-shared isolation.</td><td>Stateless web/API microservices (Exam, LMS, Library).</td></tr>
</table>

<h3>3. Application Placement: VMs vs. Containers</h3>
<ul>
  <li><b>Run as Virtual Machines (IaaS / Type-1):</b> <b>SIS</b> (legacy monolithic dependencies, strict OS-level isolation for sensitive student records) and <b>dedicated Database VMs</b> (when not using DBaaS—strong memory/IO isolation).</li>
  <li><b>Run as Containers (Docker / Orchestrated):</b> <b>Exam Portal</b> (scales from 2 to dozens of replicas in seconds during exam spikes), <b>LMS stateless web/API layer</b>, and <b>Library Search API</b> (portable microservices, rapid CI/CD updates).</li>
  <li><b>Exclude from Self-Managed VMs:</b> <b>Email</b> (best moved directly to SaaS to eliminate patching/spam-filter burden).</li>
</ul>

<h3>4. Worked Consolidation Calculation (Showing All Assumptions &amp; Working)</h3>
<pre>Given:  N = 12 physical servers,  average CPU utilisation u_avg = 15% (0.15),  target host utilisation u_target = 70% (0.70)
Assumptions: (a) All 12 legacy servers and new hosts are comparable CPU capacity; (b) workloads fit combined RAM/IOPS;
             (c) hypervisor overhead (~5-10%) is absorbed inside the 30% headroom below the 70% target cap.

Step 1 — Total average load:            L_avg = 12 × 0.15 = 1.80 server-equivalents
Step 2 — Minimum hosts (average only):  H_min = L_avg / u_target = 1.80 / 0.70 = 2.57  →  ceil(2.57) = 3 physical hosts
Step 3 — Add N+1 High Availability:     H_HA  = 3 + 1 = 4 physical hosts (survives 1 full host failure during maintenance)
Step 4 — Reduction vs. legacy:          (12 − 4) / 12 × 100% = 66.7% fewer physical servers!

PEAK-LOAD CAUTION (95% peak during admissions &amp; exam weeks):
  Total simultaneous peak load:         L_peak = 12 × 0.95 = 11.40 server-equivalents
  Hosts required at 80% safe peak cap:  H_peak = ceil(11.40 / 0.80) = ceil(14.25) = 15 hosts (without cloud elasticity!)</pre>
<p><b>Crucial takeaway:</b> Consolidating to <b>3–4 physical hosts</b> works <i>only for average off-peak demand</i>. If all 12 applications spike to 95% simultaneously on-premise, 4 hosts would severely crash. This proves why <b>cloud auto-scaling</b> (borrowing burst capacity only during exam/admission weeks) is essential.</p>

<h3>5. Benefits vs. Risks of Virtualization</h3>
<ul>
  <li><b>Benefits:</b> <b>Live migration</b> (zero-downtime host patching by moving running VMs/state); <b>Snapshots</b> (fast rollback before risky SIS upgrades); <b>Resource over-commitment</b> (shares unused RAM/CPU across idle apps safely during off-peak).</li>
  <li><b>Risks:</b> <b>Noisy neighbour</b> (one spiking exam container starves CPU/disk IOPS of another—mitigate with cgroups/limits); <b>Hypervisor failure</b> (one dead host affects multiple VMs—mitigate with N+1 HA &amp; failover); <b>Security isolation</b> (shared-kernel container escape or VM misconfiguration—mitigate with least-privilege, patching, firewalls, and separate DB VMs).</li>
</ul>
"""

# TASK 5 (4 Marks)
ANSWERS[5] = """
<div class="ans-banner">ANSWER — TASK 5: Web Services (SOA, SOAP/WSDL/UDDI vs. REST) &amp; University APIs</div>
<p><b>Role in Cloud &amp; SOA:</b> Web services expose internal university functionality over standard internet protocols (HTTP/HTTPS) using interoperable data formats (JSON/XML). Within Service-Oriented Architecture (SOA) and cloud migration, they decouple backend databases from frontends so web portals, mobile apps, and affiliated colleges integrate cleanly without touching monolithic code.</p>

<h3>1. Comparison: SOAP / WSDL / UDDI vs. RESTful Services</h3>
<table>
  <tr><th style="width:17%;">Dimension</th><th style="width:41%;">SOAP + WSDL + UDDI</th><th style="width:42%;">RESTful Services</th></tr>
  <tr><td><b>Style &amp; Contract</b></td><td>Strict XML messaging protocol; <b>WSDL</b> defines exact operations/types; <b>UDDI</b> serves as a legacy service registry directory.</td><td>Architectural style over standard HTTP verbs (<code>GET</code>, <code>POST</code>, <code>PUT</code>, <code>DELETE</code>); described with OpenAPI/Swagger.</td></tr>
  <tr><td><b>Data Format</b></td><td><b>XML only</b> (verbose envelopes, higher parsing overhead).</td><td><b>JSON</b> (lightweight, native for mobile/JS), plus XML/plain text if needed.</td></tr>
  <tr><td><b>Standards &amp; Security</b></td><td>Built-in <b>WS-Security</b>, <b>WS-AtomicTransaction</b>, ACID-grade signatures &amp; formal contracts.</td><td>Uses <b>HTTPS/TLS 1.3</b>, <b>OAuth 2.0 / JWT</b>, API keys, and idempotency keys.</td></tr>
  <tr><td><b>Performance / Caching</b></td><td>Heavier payloads; mostly <code>POST</code> (poor HTTP/CDN caching).</td><td>Lightweight; <code>GET</code> responses are cacheable at CDN/browser edge.</td></tr>
  <tr><td><b>Best Hospital/Campus Fit</b></td><td>Bank/payment-settlement gateways requiring strict XML contracts &amp; WS-Security.</td><td>Mobile apps, public result lookups, library search, and modern SaaS hooks.</td></tr>
</table>

<h3>2. Three University Functions Exposed as Web Services (Endpoints, Payloads &amp; Justification)</h3>
<table>
  <tr><th style="width:18%;">Function</th><th style="width:10%;">Style</th><th style="width:27%;">Endpoint &amp; Method</th><th style="width:45%;">Justification</th></tr>
  <tr><td><b>1. Result Lookup</b></td><td><b>REST</b></td><td><code>GET /api/v1/results/{reg_no}</code></td><td>Read-only, high-traffic (result day!), cacheable JSON payload ideal for browsers &amp; mobile apps. Implemented live in Task 9!</td></tr>
  <tr><td><b>2. Library Search</b></td><td><b>REST</b></td><td><code>GET /api/v1/library/search?q=cloud</code></td><td>Simple query-parameter lookup returning compact JSON list; lightweight for campus/mobile devices. Implemented live in Task 9!</td></tr>
  <tr><td><b>3. Fee Payment Settlement</b></td><td><b>SOAP</b>*</td><td><code>POST /ws/FeePaymentService</code></td><td>Inter-bank/institutional payment clearing benefits from strict WSDL schema validation, XML digital signatures (WS-Security), and replay/transaction guarantees. <i>(*Modern UPI/Stripe APIs also use signed REST.)</i></td></tr>
</table>

<p><b>Sample 1 — REST Result Lookup (<code>GET /api/v1/results/192511115</code> → HTTP <code>200 OK</code>):</b></p>
<pre>Request:  GET /api/v1/results/192511115 HTTP/1.1  |  Host: api.campus.edu  |  Accept: application/json
Response: {"name":"D Raghul","register_no":"192511115","result_status":"PASS","semester":3,"sgpa":8.92}</pre>

<p><b>Sample 2 — REST Library Search (<code>GET /api/v1/library/search?q=cloud</code> → HTTP <code>200 OK</code>):</b></p>
<pre>Request:  GET /api/v1/library/search?q=cloud HTTP/1.1  |  Accept: application/json
Response: {"count":2,"query":"cloud","books":[{"isbn":"978-0133591620","title":"Distributed and Cloud Computing","available_copies":4}, ...]}</pre>

<p><b>Sample 3 — SOAP Fee Payment Settlement (Illustrative <code>POST /ws/FeePaymentService</code> → XML Envelope):</b></p>
<pre>Request:  &lt;soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"&gt;&lt;soap:Body&gt;
            &lt;SettleFee&gt;&lt;RegisterNo&gt;192511115&lt;/RegisterNo&gt;&lt;AmountINR&gt;45000&lt;/AmountINR&gt;&lt;TxnRef&gt;TXN-2026-0091&lt;/TxnRef&gt;&lt;/SettleFee&gt;
          &lt;/soap:Body&gt;&lt;/soap:Envelope&gt;
Response: &lt;soap:Envelope ...&gt;&lt;soap:Body&gt;&lt;SettleFeeResponse&gt;&lt;Status&gt;CONFIRMED&lt;/Status&gt;&lt;ReceiptId&gt;RCP-88421&lt;/ReceiptId&gt;&lt;/SettleFeeResponse&gt;&lt;/soap:Body&gt;&lt;/soap:Envelope&gt;</pre>
"""

# TASK 6 (5 Marks)
ANSWERS[6] = """
<div class="ans-banner">ANSWER — TASK 6: Cloud Service Models (IaaS, PaaS &amp; SaaS) &amp; Application Mapping</div>
<h3>1. Layer-by-Layer Shared Responsibility Matrix</h3>
<p><b>Definitions:</b> <b>IaaS</b> rents virtualized compute/storage/network (you run the OS and app). <b>PaaS</b> provides managed OS/runtime/middleware (you deploy only your app code &amp; data). <b>SaaS</b> delivers a complete ready-to-use software product over the browser (you manage only users &amp; data).</p>
<table>
  <tr><th style="width:26%;">Stack Layer (Top → Bottom)</th><th style="width:18%;">On-Premise</th><th style="width:18%;">IaaS (e.g., AWS EC2)</th><th style="width:19%;">PaaS (e.g., Azure App Svc)</th><th style="width:19%;">SaaS (e.g., M365 / GWS)</th></tr>
  <tr><td><b>Applications &amp; Data</b></td><td>University</td><td>University</td><td>University</td><td><b>Provider</b> (Univ. owns data)</td></tr>
  <tr><td><b>Runtime &amp; Middleware</b></td><td>University</td><td>University</td><td><b>Provider</b></td><td><b>Provider</b></td></tr>
  <tr><td><b>Operating System</b></td><td>University</td><td>University</td><td><b>Provider</b></td><td><b>Provider</b></td></tr>
  <tr><td><b>Virtualization</b></td><td>University</td><td><b>Provider</b></td><td><b>Provider</b></td><td><b>Provider</b></td></tr>
  <tr><td><b>Servers, Storage &amp; Network</b></td><td>University</td><td><b>Provider</b></td><td><b>Provider</b></td><td><b>Provider</b></td></tr>
</table>

<h3>2. Mapping the Five University Applications (with Detailed Reasoning)</h3>
<table>
  <tr><th style="width:15%;">Application</th><th style="width:11%;">Model</th><th style="width:22%;">Real Provider Example</th><th style="width:52%;">Justification (Beyond the Label)</th></tr>
  <tr><td><b>1. SIS</b><br>(Student Info)</td><td><b>IaaS</b><br>(transitional)</td><td>AWS EC2 / Azure VMs / GCP Compute Engine</td><td>Legacy monolithic SIS often relies on specific OS versions, custom drivers, and strict network controls for student PII. Moving it to IaaS VMs gives full OS control and fastest "lift-and-shift" migration before refactoring to PaaS later.</td></tr>
  <tr><td><b>2. LMS</b><br>(Learning Mgmt)</td><td><b>PaaS</b><br>(or SaaS alt.)</td><td>Azure App Service / AWS Elastic Beanstalk / Google App Engine</td><td>University faculty customize courses, plugins, and grading integrations without wanting to patch OSes or tune web servers. PaaS automates runtime patching, TLS, and scaling during assignment deadlines.</td></tr>
  <tr><td><b>3. Library System</b></td><td><b>PaaS</b><br>(or SaaS)</td><td>AWS Elastic Beanstalk / Render / Cloud Run (+ Managed DB)</td><td>Predictable CRUD &amp; catalog search workloads; exposing clean REST APIs on PaaS minimizes sysadmin effort while letting developers customize OPAC integrations with campus ID cards.</td></tr>
  <tr><td><b>4. Exam Portal</b></td><td><b>PaaS</b><br>(containers)</td><td>Google Cloud Run / Azure Container Apps / AWS ECS Fargate</td><td>Most extreme spike workload (idle 90% of year, &gt;95% CPU during exams). PaaS auto-scales stateless containers out in seconds and scales back down immediately—cutting cost and avoiding manual VM provisioning.</td></tr>
  <tr><td><b>5. Email &amp; Collab</b></td><td><b>SaaS</b></td><td>Microsoft 365 Education / Google Workspace for Education</td><td>Email is a commodity service where spam filtering, archiving, 24×7 uptime, and patching waste IT effort. SaaS delivers 99.9%+ reliability, mobile sync, and low edu-tier licensing with near-zero admin overhead.</td></tr>
</table>

<h3>3. Model Comparison Across Key Decision Criteria</h3>
<table>
  <tr><th style="width:18%;">Criterion</th><th style="width:27%;">IaaS (e.g., AWS EC2)</th><th style="width:27%;">PaaS (e.g., Azure App Svc)</th><th style="width:28%;">SaaS (e.g., Google Workspace)</th></tr>
  <tr><td><b>Control</b></td><td><b>High</b> (OS, kernel, network, libs).</td><td>Medium (code &amp; config only).</td><td>Low (admin settings &amp; users only).</td></tr>
  <tr><td><b>Cost Predictability</b></td><td>Variable (VM hours + disk + egress).</td><td>Variable; often cheaper via auto-scale-to-zero.</td><td><b>High</b> (per-user subscription; edu discounts).</td></tr>
  <tr><td><b>Scalability</b></td><td>Manual/scripted VM autoscaling (mins).</td><td><b>Built-in fast elasticity</b> (secs–mins).</td><td><b>Transparent</b> (provider scales automatically).</td></tr>
  <tr><td><b>Maintenance Effort</b></td><td>High (OS patches, security, backups).</td><td>Low (app code &amp; dependencies only).</td><td><b>Minimal</b> (user lifecycle &amp; policies).</td></tr>
  <tr><td><b>Vendor Lock-In</b></td><td><b>Low</b> (standard Linux/VM images).</td><td>Medium (platform runtimes/APIs).</td><td><b>High</b> (proprietary data formats/workflows).</td></tr>
</table>
"""

# TASK 7 (3 Marks)
ANSWERS[7] = """
<div class="ans-banner">ANSWER — TASK 7: Examining XaaS (Anything-as-a-Service) for the University</div>
<p><b>Definition:</b> <b>XaaS (Anything-as-a-Service)</b> extends the core IaaS/PaaS/SaaS idea to any IT capability delivered over the network on a subscription or pay-per-use basis—letting the university consume specialized capabilities without buying or staffing them internally.</p>

<h3>1. Six XaaS Variants Explained</h3>
<table>
  <tr><th style="width:24%;">XaaS Variant</th><th style="width:43%;">Description &amp; Example</th><th style="width:33%;">Potential Campus Use</th></tr>
  <tr><td><b>DBaaS</b> (Database-as-a-Service)</td><td>Fully managed relational/NoSQL DBs with patching, HA failover &amp; backups (e.g., Amazon RDS, Cloud SQL).</td><td>SIS, LMS, Library &amp; Exam result storage.</td></tr>
  <tr><td><b>DRaaS</b> (Disaster-Recovery-as-a-Service)</td><td>Automated replication &amp; rapid failover to a secondary cloud region (e.g., Azure Site Recovery, AWS DRS).</td><td>Solves the university’s <b>zero-DR</b> risk.</td></tr>
  <tr><td><b>FaaS</b> (Function-as-a-Service)</td><td>Event-driven serverless functions billed per millisecond executed (e.g., AWS Lambda, Azure Functions).</td><td>Generating PDF fee receipts &amp; exam alerts.</td></tr>
  <tr><td><b>DaaS</b> (Desktop-as-a-Service)</td><td>Cloud-hosted virtual desktops streamed to thin clients/laptops (e.g., Amazon WorkSpaces, AVD).</td><td>Virtual engineering labs for students.</td></tr>
  <tr><td><b>BaaS / MBaaS</b> (Mobile Backend)</td><td>Managed auth, push notifications &amp; sync APIs for mobile apps (e.g., Firebase).</td><td>Future student mobile app backend.</td></tr>
  <tr><td><b>SECaaS</b> (Security-as-a-Service)</td><td>Managed WAF, DDoS defense, SIEM logging &amp; IAM/SSO (e.g., Cloudflare, Okta).</td><td>Protecting public exam &amp; fee portals.</td></tr>
</table>

<h3>2. Two Recommended XaaS Offerings for the University (Justified)</h3>
<ol>
  <li><b>DBaaS (Managed Database-as-a-Service):</b> The university’s most critical assets are student records, grades, and fee ledgers—losing them or running unpatched DB software risks catastrophic downtime. DBaaS automates minor security patching, multi-AZ synchronous failover, point-in-time recovery, and read replicas (for result-day surges) without hiring full-time senior DBAs.</li>
  <li><b>DRaaS (Disaster-Recovery-as-a-Service):</b> Currently the university has <b>zero disaster recovery site</b>. Building a second physical campus data centre would double CapEx and staff costs. DRaaS replicates critical data asynchronously to a distant region on a pilot-light basis, achieving practical targets (e.g., <code>RPO ≤ 15 min</code>, <code>RTO ≤ 30 min</code>) at a fraction of physical DR cost.</li>
</ol>

<h3>3. Risks of Over-Reliance on Multiple ‘as-a-Service’ Providers</h3>
<ul>
  <li><b>Vendor Lock-In &amp; Exit Cost:</b> Proprietary SDKs, triggers, and IAM models make switching providers slow and expensive.</li>
  <li><b>Sprawling Governance &amp; Security Gaps:</b> Managing 5+ separate SaaS/XaaS billing dashboards, identity directories, and compliance contracts multiplies misconfiguration risk and audit complexity.</li>
  <li><b>Cascading Outages &amp; Data Egress Fees:</b> If an external auth/DB/DNS vendor fails, dependent campus portals fail together; moving huge datasets <i>between</i> different providers incurs steep egress charges.</li>
  <li><b>Mitigation:</b> Prefer open standards (PostgreSQL, Docker/OCI, OAuth2/OIDC, OpenAPI), centralize SSO/IAM, keep encrypted independent backups, and review exit clauses before adopting niche XaaS tools.</li>
</ul>
"""

# TASK 8 (5 Marks)
ANSWERS[8] = f"""
<div class="ans-banner">ANSWER — TASK 8: Complete Smart Campus Cloud Solution Architecture</div>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_cloud_architecture.png" alt="Smart Campus Cloud Architecture"/>
  <div class="fig-cap">Figure 8.1 — Labelled Smart Campus hybrid cloud architecture showing primary multi-AZ region, security perimeter, API layer, and DR region.</div>
</div>

<h3>1. Component Justification, Deployment &amp; Service Model</h3>
<table>
  <tr><th style="width:19%;">Component</th><th style="width:17%;">Deployment / Model</th><th style="width:64%;">Design Justification</th></tr>
  <tr><td><b>Users &amp; Campus Link</b></td><td>Hybrid (4 Campuses)</td><td>25,000 students &amp; 2,000 staff connect via HTTPS; campus admins connect over IPsec VPN/SSO with MFA.</td></tr>
  <tr><td><b>DNS + CDN + WAF</b></td><td>Public / SECaaS</td><td>Caches static portal/LMS assets near users, absorbs DDoS floods, and blocks SQLi/XSS before reaching app servers.</td></tr>
  <tr><td><b>Load Balancer &amp; API Gateway</b></td><td>Public / PaaS</td><td>Terminates TLS 1.3, distributes traffic across healthy AZs, enforces OAuth2/JWT auth, rate limits, and clean REST routing for web + future mobile clients.</td></tr>
  <tr><td><b>Web / App Tier (Exam, LMS, Library)</b></td><td>Public / PaaS (Containers)</td><td>Stateless Docker containers run across AZ-A &amp; AZ-B; auto-scale independently so an Exam Portal spike cannot starve Library or SIS traffic.</td></tr>
  <tr><td><b>SIS Tier</b></td><td>Public / IaaS (VMs)</td><td>Isolated Type-1 hypervisor VMs host legacy monolithic SIS until refactored; bridged cleanly via internal REST adapters and campus VPN.</td></tr>
  <tr><td><b>Database Tier</b></td><td>Public / XaaS (DBaaS)</td><td>Managed PostgreSQL with primary in AZ-A and synchronous standby in AZ-B; eliminates single-server DB failure &amp; manual patching.</td></tr>
  <tr><td><b>Storage &amp; Session Cache</b></td><td>Public / Managed</td><td>Object storage holds LMS media, PDFs, &amp; immutable backups; Redis cache stores exam/login sessions so container scaling stays stateless.</td></tr>
  <tr><td><b>DR Region</b></td><td>Public / DRaaS</td><td>Distant cloud region holds async pilot-light DB replica + cross-region backup snapshots (<code>RPO ≤ 15 min</code>, <code>RTO ≤ 30 min</code>).</td></tr>
</table>

<h3>2. Elasticity (Auto-Scaling) for Admissions &amp; Exam Peaks</h3>
<p>Horizontal auto-scaling monitors <b>CPU utilisation (&gt;65%)</b>, <b>request latency</b>, and <b>scheduled calendar rules</b> (pre-warming pods 30 minutes before exam start or result release!). Baseline off-peak runs <b>2 small container replicas</b> (low cost); peaks burst up to <b>20+ replicas</b> across both AZs while Redis offloads session reads and read replicas offload result lookups—then automatically scale back down once traffic subsides.</p>

<h3>3. Core Security &amp; Availability Measures</h3>
<ul>
  <li><b>Access Control:</b> Least-privilege IAM roles, SSO + MFA for staff/admins, VPC private subnets (DB/SIS have <i>no</i> public IPs), and API rate limiting.</li>
  <li><b>Encryption:</b> TLS 1.3 in transit (HTTPS/VPN) and AES-256 KMS-managed encryption at rest for DBaaS, VMs, and object backups.</li>
  <li><b>Availability &amp; Backup:</b> Multi-AZ active/standby deployment eliminates single-data-centre outages; automated daily snapshots + immutable cross-region backups protect against accidental deletion or ransomware.</li>
</ul>
"""

# TASK 9 (4 Marks)
ANSWERS[9] = f"""
<div class="ans-banner">ANSWER — TASK 9: Hands-on Implementation, Docker PoC &amp; Test Documentation</div>
<p><b>Implementation Summary (Actual Executed Proof-of-Concept):</b> Built and executed a containerized <b>Python Flask REST API</b> (<code>smart-campus-api:co1</code>) backed by SQLite and served by <code>gunicorn</code> inside <b>Docker 29.10.0</b> on Ubuntu 24.04.5 LTS. It implements <b>three real university endpoints</b> (Result Lookup, Fee Status, Library Search) plus <code>/health</code>.</p>

<h3>1. Source Code — <code>Source_Code/Dockerfile</code> &amp; <code>requirements.txt</code></h3>
<pre>{dockerfile}</pre>
<p style="font-size:7.2pt;margin-top:-2pt;"><b><code>requirements.txt</code>:</b> <code>Flask==3.1.0</code>, <code>gunicorn==23.0.0</code></p>

<h3>2. Source Code — <code>Source_Code/app.py</code> (Complete Tested API)</h3>
<pre class="flow">{app_py}</pre>

<h3>3. Reproducible Build, Run &amp; Test Commands</h3>
<pre># 1. Build image (verified: image smart-campus-api:co1, ID 025aa7f87a37, 200 MB)
docker build -t smart-campus-api:co1 "CO Assignment/CO1 Assignment/Source_Code"
# 2. Run container in detached mode on port 5000
docker run -d --name smart-campus-poc -p 5000:5000 smart-campus-api:co1
# 3. Verify health, functional HTTP 200 cases, and HTTP 404 failure case
curl -sS -i http://127.0.0.1:5000/health
curl -sS -i http://127.0.0.1:5000/api/v1/results/192511115
curl -sS -i http://127.0.0.1:5000/api/v1/fees/192511115
curl -sS -i "http://127.0.0.1:5000/api/v1/library/search?q=cloud"
curl -sS -i http://127.0.0.1:5000/api/v1/results/999999999   # Expected: HTTP 404 NOT FOUND</pre>

<h3>4. Actual Execution Evidence (Captured Terminal Output)</h3>
<div class="fig-wrap">
  <img src="file://{DIAG}/fig_task9_terminal.png" style="max-width:78%;" alt="Task 9 Actual Docker and curl Output"/>
  <div class="fig-cap">Figure 9.1 — Authentic captured terminal output rendered verbatim from <code>Outputs/task9_docker_test_evidence.txt</code> (image build: <code>025aa7f87a37</code>, 200 MB; running RAM: 45.84 MiB; HTTP 200 OK &amp; HTTP 404 NOT FOUND verified live).</div>
</div>

<h3>5. Build Log Tail, PaaS Deployment Procedure &amp; Issues Faced</h3>
<pre>{docker_build_tail}</pre>
<div class="note-box">
  <b>PaaS/SaaS Deployment Note (Honest Scope Disclosure):</b> This environment has Docker running locally but no external AWS/Azure/GCP/Render account credentials connected. Therefore, <b>local Docker containerization + live HTTP 200/404 API tests were executed and verified</b>, while public-cloud PaaS deployment was <b>not</b> pushed to a live URL here. To deploy the exact same image to a free-tier PaaS (e.g., Render Web Service or Google Cloud Run): (1) push this repo to GitHub, (2) connect repo → select <i>Docker</i> runtime → set <code>PORT=5000</code>, (3) deploy and test <code>https://&lt;service-url&gt;/api/v1/results/192511115</code>.
</div>
<ul>
  <li><b>Issues Faced &amp; Resolved:</b> (a) Host Python lacked <code>flask</code> initially—resolved cleanly inside the isolated Docker image via <code>requirements.txt</code> (zero host pollution); (b) Running Flask’s single-threaded dev server triggers production warnings—resolved by serving with <code>gunicorn --workers 2</code>; (c) Non-existent register number initially needed structured JSON error handling—implemented explicit <code>404 STUDENT_NOT_FOUND</code> payload.</li>
</ul>
"""

# TASK 10 (7 Marks)
ANSWERS[10] = f"""
<div class="ans-banner">ANSWER — TASK 10: Three-Way Evaluation, 3-Year Cost Estimate &amp; Migration Roadmap</div>
<h3>1. Three-Way Comparison: On-Premise vs. IaaS vs. Hybrid PaaS + SaaS</h3>
<table>
  <tr><th style="width:16%;">Criterion</th><th style="width:28%;">On-Premise (12 Servers)</th><th style="width:28%;">IaaS-Based Cloud</th><th style="width:28%;">Hybrid PaaS + SaaS (Recommended)</th></tr>
  <tr><td><b>Cost Structure</b></td><td>High upfront <b>CapEx</b> + power/AMC + fixed idle capacity.</td><td><b>OpEx</b> VM rental; still pays for OS-managed idle headroom.</td><td><b>OpEx</b>; auto-scales down off-peak + free/low edu SaaS tier.</td></tr>
  <tr><td><b>Scalability</b></td><td>Poor (6–8 weeks to buy servers; crashes at &gt;95%).</td><td>Good (VM autoscaling in minutes).</td><td><b>Best</b> (container burst in seconds; SaaS unlimited).</td></tr>
  <tr><td><b>Availability / DR</b></td><td>Low (1 site, <b>no DR</b>, SPOF servers).</td><td>High (Multi-AZ VMs + snapshots).</td><td><b>Very High</b> (Multi-AZ DBaaS, SaaS SLA, DRaaS).</td></tr>
  <tr><td><b>Security Effort</b></td><td>Full physical + OS + app burden.</td><td>OS patching, firewall &amp; app burden.</td><td><b>Lowest</b> (provider patches infra, OS &amp; DB engine).</td></tr>
  <tr><td><b>Admin Effort</b></td><td>High (1.5 FTE hardware/OS ops).</td><td>Medium (0.8 FTE VM/OS ops).</td><td><b>Low</b> (0.4 FTE focused on APIs, IAM &amp; FinOps).</td></tr>
</table>

<div class="fig-wrap">
  <img src="file://{DIAG}/fig_cost_and_consolidation.png" style="max-width:78%;" alt="Task 4 Host Count and Task 10 3-Year Cost Chart"/>
  <div class="fig-cap">Figure 10.1 — (Left) Task 4 physical host consolidation vs. peak-load reality. (Right) Illustrative 3-year TCO estimate verified in <code>Source_Code/calc_verify.py</code> (*analytical estimates, not vendor quotes).</div>
</div>

<h3>2. Illustrative 3-Year Cost Comparison (INR, 1 Lakh = ₹1,00,000)</h3>
<p><i>Assumptions:</i> Analytical academic estimates for 25,000 students &amp; 2,000 staff (clearly <b>not</b> binding vendor quotes); staff costed at ₹8.0 L/FTE/yr; edu-tier SaaS Email base free + ₹0.30 L/mo paid security/archiving add-on.</p>
<table>
  <tr><th style="width:45%;">Cost Component (3-Year Horizon)</th><th style="width:18%;">On-Premise</th><th style="width:18%;">IaaS Cloud</th><th style="width:19%;">PaaS + SaaS</th></tr>
  <tr><td>Hardware CapEx (12 servers @ ₹2.5L + SAN/UPS/Rack ₹12L)</td><td>₹42.00 L</td><td>—</td><td>—</td></tr>
  <tr><td>Power, Cooling, Space (₹6.0L/yr × 3) &amp; AMC (₹3.6L/yr × 3)</td><td>₹28.80 L</td><td>—</td><td>—</td></tr>
  <tr><td>Cloud Compute / Containers (36 mo)</td><td>—</td><td>₹48.60 L</td><td>₹25.20 L (PaaS)</td></tr>
  <tr><td>Storage, Backup &amp; DBaaS (36 mo)</td><td>—</td><td>₹12.60 L</td><td>₹18.00 L (DBaaS)</td></tr>
  <tr><td>SaaS Email / Collaboration Add-On &amp; Archive (36 mo)</td><td>—</td><td>—</td><td>₹10.80 L</td></tr>
  <tr><td>One-Time Migration, API Refactoring &amp; Training</td><td>—</td><td>₹5.00 L</td><td>₹6.50 L</td></tr>
  <tr><td>IT Admin Staff Allocation (1.5 / 0.8 / 0.4 FTE × 3 yr)</td><td>₹36.00 L</td><td>₹19.20 L</td><td>₹9.60 L</td></tr>
  <tr><td><b>Estimated 3-Year Total (TCO)</b></td><td><b>₹106.80 L</b></td><td><b>₹85.40 L</b></td><td><b>₹70.10 L</b></td></tr>
</table>
<p><b>Result:</b> Hybrid PaaS + SaaS saves an estimated <b>₹36.70 L (34.4%) vs. On-Premise</b> and <b>₹15.30 L (17.9%) vs. IaaS</b> over 3 years—primarily by eliminating idle peak CapEx and cutting OS/hardware maintenance FTEs by 73%.</p>

<h3>3. Key Risks &amp; Mitigation Controls</h3>
<table>
  <tr><th style="width:18%;">Risk</th><th style="width:32%;">Impact on University</th><th style="width:50%;">Mitigation Strategy</th></tr>
  <tr><td><b>Vendor Lock-In</b></td><td>Hard/costly to switch cloud later.</td><td>Package apps as standard Docker/OCI containers; use PostgreSQL, OpenAPI, &amp; Terraform IaC.</td></tr>
  <tr><td><b>Data Privacy / PII</b></td><td>Student record leak or compliance breach.</td><td>India-region data residency, AES-256 KMS encryption, RBAC/MFA, zero public DB IPs, DPDP-aligned policies.</td></tr>
  <tr><td><b>Downtime / Outage</b></td><td>Exam portal failure during live test.</td><td>Multi-AZ active/standby, pre-warmed autoscaling, DRaaS pilot-light, rehearsed failover drills.</td></tr>
  <tr><td><b>Skills Gap</b></td><td>Misconfigured IAM or runaway billing.</td><td>Targeted staff cloud training, least-privilege templates, CI/CD checks, automated budget alerts at 70%/90%.</td></tr>
</table>

<h3>4. Final Recommendation &amp; Phased Migration Roadmap (Lowest Risk → Highest Impact)</h3>
<p><b>Recommendation:</b> Adopt the <b>Hybrid PaaS + SaaS + DBaaS/DRaaS architecture</b> (with SIS temporarily on IaaS VMs). Order of migration:</p>
<ol>
  <li><b>Phase 1 — Email &amp; Collaboration → SaaS (Month 1–2):</b> Lowest dependency risk; immediate uptime &amp; mobile gain; frees staff quickly.</li>
  <li><b>Phase 2 — Exam Portal &amp; Library APIs → PaaS Containers + DBaaS (Month 3–5):</b> Solves the worst &gt;95% peak-crash pain first and introduces reusable REST APIs (validated by Task 9’s Docker PoC!).</li>
  <li><b>Phase 3 — LMS → PaaS + Object Storage (Month 6–8):</b> Moves large media files off costly disks into scalable object storage.</li>
  <li><b>Phase 4 — SIS → IaaS VMs + DRaaS (Month 9–12):</b> Most sensitive legacy monolith migrates last with parallel testing, shadow DB sync, and clean rollback before decommissioning ageing physical servers.</li>
</ol>
"""

# TASK 11 (8 Marks — Day-4 Design Challenge)
ANSWERS[11] = f"""
<div class="ans-banner">ANSWER — TASK 11 (Day-4 Design Challenge): Re-evaluate &amp; Adapt for 10× Peak, 99.9% SLA &amp; 40 Colleges</div>

<div class="fig-wrap">
  <img src="file://{DIAG}/fig_day4_redesign.png" style="max-width:86%;" alt="Task 11 Day-4 Adapted Architecture"/>
  <div class="fig-cap">Figure 11.1 — Adapted multi-tenant architecture supporting mobile clients, 40 affiliated colleges, 10× peak load, and 99.9%+ availability.</div>
</div>

<h3>A. Impact Analysis (2 Marks)</h3>
<ul>
  <li><b>What Changed:</b> Scope expanded from 4 internal campuses (25,000 students, 2,000 staff) to a <b>mobile app + public/partner portal serving 40 affiliated colleges</b>, handling <b>student records + fee payments</b> at <b>10× peak load</b> with strict <b>99.9% availability</b> and a <b>limited operating budget</b>.</li>
  <li><b>Assumptions Affected:</b> Peak load jumps from <code>11.4</code> → <b><code>114.0</code> server-equivalents</b>; internal trust assumptions break completely (40 external colleges are untrusted tenants); best-effort uptime is replaced by contractual <code>≤ 8.76 hr/yr</code> downtime budget; static sizing breaks budget limits.</li>
  <li><b>Why APIs Become Critical:</b> Mobile apps, 40 college ERPs, and payment gateways <i>all</i> integrate through APIs—making versioning, rate limiting, idempotency, authentication, and backward compatibility mission-critical single points of failure if unmanaged.</li>
  <li><b>Multi-Tenant Isolation (40 Colleges):</b> One college must <b>never</b> read or modify another college’s student records or fee receipts. Requires strict <code>tenant_id</code> isolation in JWT claims, API Gateway policies, database Row-Level Security (RLS) or per-tenant schemas, and per-tenant rate quotas so one college’s burst cannot starve the other 39.</li>
</ul>

<h3>B. Evaluation of the Original Design (2 Marks)</h3>
<ul>
  <li><b>Can It Handle 10× Load?</b> <i>Partially:</i> PaaS stateless containers scale well horizontally, <b>but</b> the single-primary DBaaS write node and un-cached SIS IaaS VMs will bottleneck rapidly under 10× concurrent fee/result writes.</li>
  <li><b>Is Single-Region Sufficient for 99.9% Availability (8.76 hr/yr)?</b> <i>Tight/Borderline:</i> A multi-AZ setup inside one region typically targets 99.9%–99.95% for compute/DB, <b>yet</b> a regional cloud outage, bad API deployment, or un-queued payment webhook can burn the entire 8.76-hour annual budget in one afternoon. Canary rollouts + async queues + pilot-light DR are needed for confidence.</li>
  <li><b>Cost Under 10× Load:</b> Running 10× capacity 24×7 would explode the limited budget. Only elastic scale-to-zero/serverless components, CDN caching, and reserved-plus-spot capacity keep OpEx controlled.</li>
  <li><b>Better Service Model / XaaS Choices:</b> Adding <b>API Management XaaS</b>, <b>FaaS (serverless)</b> for spiky fee receipts/notifications, <b>Message Queues</b> to absorb payment spikes, and <b>PCI-DSS tokenized Payment SaaS</b> beats scaling heavyweight VMs.</li>
</ul>

<h3>C. Adaptation Decision — <b>MODIFY</b> (Not Full Redesign, Not Retain) (2 Marks)</h3>
<ul>
  <li><b>Retained from Original Design:</b> SaaS Email/Collab, Multi-AZ DBaaS core, Object Storage + CDN, and core containerized PaaS microservices.</li>
  <li><b>Added / Modified Components:</b>
    <ol>
      <li><b>Hardened API Gateway (Central Edge):</b> OAuth2/JWT with mandatory <code>tenant_id</code> claim, API versioning (<code>/v1</code>, <code>/v2</code>), per-college rate limiting, and WAF/DDoS protection.</li>
      <li><b>Stateless Auto-Scaled K8s / PaaS + Read Replicas + Redis:</b> Horizontal Pod Autoscaling from <code>2 → 150+</code> replicas during peak; read replicas + CDN serve read-heavy result/mobile queries without hammering the primary DB.</li>
      <li><b>Serverless (FaaS) + Message Queue:</b> Decouples fee payments, receipt PDF generation, and SMS/push notifications so sudden payment bursts queue safely instead of timing out.</li>
      <li><b>Strict Multi-Tenancy + PCI-DSS Offload:</b> PostgreSQL <b>Row-Level Security (RLS)</b> enforced by <code>tenant_id</code>; card/UPI handling fully delegated to a tokenized PCI-DSS payment gateway (zero raw card data stored in university servers!).</li>
    </ol>
  </li>
</ul>

<h3>D. Evidence-Based Defence, Capacity/SLA Math &amp; Trade-Offs (2 Marks)</h3>
<pre>Capacity Check (verified via Source_Code/calc_verify.py):
  Legacy 1x peak = 12 × 0.95 = 11.4 server-equivalents
  Day-4 10x peak = 114.0 server-equivalents  →  at 75% safe target = ceil(114 / 0.75) = 152 node/vCPU-equivalents at peak!
  Crucial FinOps insight: Exam/result peaks last only a few weeks/yr; static 152-unit reservation is unaffordable.
  Elastic Burst (baseline ~4–8 units + spot/serverless burst + CDN cache absorbing 70%+ static/read hits) preserves budget!

Availability Math (365 days = 8,760 hrs = 525,600 min):
  99.0% = 87.60 hrs/yr downtime   |   99.9% = 8.76 hrs/yr (525.6 min)   |   99.95% = 4.38 hrs/yr   |   99.99% = 52.6 min/yr
  Original single-AZ/un-cached = risky.  Adapted Multi-AZ DBaaS (99.95% SLA) + LB + stateless K8s + canary deploy meets 99.9%!</pre>
<table>
  <tr><th style="width:20%;">Dimension</th><th style="width:39%;">Original Design (4 Campuses)</th><th style="width:41%;">Modified Day-4 Design (40 Colleges + App)</th></tr>
  <tr><td><b>Estimated Monthly OpEx</b></td><td>Baseline PaaS+SaaS (~₹1.5 L/mo infra)</td><td>Controlled burst (~₹2.2–2.8 L/mo avg; spikes metered only!)</td></tr>
  <tr><td><b>Multi-Tenancy &amp; Security</b></td><td>Single-university auth (no tenant isolation)</td><td>JWT <code>tenant_id</code> + DB RLS + per-college quotas + PCI-DSS offload</td></tr>
  <tr><td><b>Trade-Offs Accepted</b></td><td>Simpler ops, lower initial API effort</td><td>Higher architecture complexity &amp; modest lock-in (API GW/FaaS), mitigated via Docker + PostgreSQL + OpenAPI standards</td></tr>
</table>
"""

# ---------------------------------------------------------------------------
# 3. Render Answer PDFs
# ---------------------------------------------------------------------------
def build_answer_pdfs():
    for t in range(1, 12):
        out = f"{ANS_DIR}/ans_{t:02d}.pdf"
        render_html_pdf(ANSWERS[t], out)
        d = pymupdf.open(out)
        print(f"  Rendered Task {t:02d} answer -> {len(d)} page(s)")
        d.close()

# ---------------------------------------------------------------------------
# 4. Assemble In-Place Completed PDF Preserving Original Order & Pages
# ---------------------------------------------------------------------------
def make_a4(doc):
    return doc.new_page(width=596.0, height=842.0)

def place_slices(out_doc, src_doc, slices, top_margin=44.0, bottom_limit=786.0, gap=6.0):
    cp = make_a4(out_doc)
    y = top_margin
    for p_idx, y0, y1 in slices:
        h = y1 - y0
        if y + h > bottom_limit and y > top_margin + 1:
            cp = make_a4(out_doc)
            y = top_margin
        cp.show_pdf_page(pymupdf.Rect(0, y, 596.0, y + h), src_doc, p_idx, clip=pymupdf.Rect(0, y0, 596.0, y1))
        y += h + gap
    return cp, y

def append_answer(out_doc, ans_pdf_path, cp=None, cy=44.0, bottom_limit=786.0):
    ad = pymupdf.open(ans_pdf_path)
    p0 = ad[0]
    max_y = 0.0
    for b in p0.get_text("blocks"):
        max_y = max(max_y, b[3])
    for im in p0.get_image_info():
        max_y = max(max_y, im["bbox"][3])
    needed = min(max_y + 10, 795) - 34.0
    start_idx = 0
    if cp is not None and len(ad) == 1 and (bottom_limit - cy) >= needed:
        clip = pymupdf.Rect(0, 34.0, 596.0, max_y + 8)
        cp.show_pdf_page(pymupdf.Rect(0, cy + 5, 596.0, cy + 5 + clip.height), ad, 0, clip=clip)
        start_idx = 1
    for i in range(start_idx, len(ad)):
        out_doc.insert_pdf(ad, from_page=i, to_page=i)
    ad.close()

def assemble_final_pdf():
    src = pymupdf.open(FILLED_ORIG)
    out = pymupdf.open()

    # Keep original Pages 1–6 (Rubric cover filled + checklists + remarks/signatures + Scenario) intact!
    for p in range(0, 6):
        out.insert_pdf(src, from_page=p, to_page=p)

    # Task 1 (Page 7 y=68..354) + Answer 1
    cp, cy = place_slices(out, src, [(6, 68, 354)])
    append_answer(out, f"{ANS_DIR}/ans_01.pdf", cp, cy)

    # Task 2 (Page 7 y=350..598) + Answer 2
    cp, cy = place_slices(out, src, [(6, 350, 598)])
    append_answer(out, f"{ANS_DIR}/ans_02.pdf", cp, cy)

    # Task 3 (Page 7 y=594..765 + Page 8 y=68..161) + Answer 3
    cp, cy = place_slices(out, src, [(6, 594, 765), (7, 68, 161)])
    append_answer(out, f"{ANS_DIR}/ans_03.pdf", cp, cy)

    # Task 4 (Page 8 y=157..551) + Answer 4
    cp, cy = place_slices(out, src, [(7, 157, 551)])
    append_answer(out, f"{ANS_DIR}/ans_04.pdf", cp, cy)

    # Task 5 (Page 8 y=547..765 + Page 9 y=68..130) + Answer 5
    cp, cy = place_slices(out, src, [(7, 547, 765), (8, 68, 130)])
    append_answer(out, f"{ANS_DIR}/ans_05.pdf", cp, cy)

    # Task 6 (Page 9 y=126..430) + Answer 6
    cp, cy = place_slices(out, src, [(8, 126, 430)])
    append_answer(out, f"{ANS_DIR}/ans_06.pdf", cp, cy)

    # Task 7 (Page 9 y=426..653) + Answer 7
    cp, cy = place_slices(out, src, [(8, 426, 653)])
    append_answer(out, f"{ANS_DIR}/ans_07.pdf", cp, cy)

    # Task 8 (Page 9 y=649..765 + Page 10 y=68..259) + Answer 8
    cp, cy = place_slices(out, src, [(8, 649, 765), (9, 68, 259)])
    append_answer(out, f"{ANS_DIR}/ans_08.pdf", cp, cy)

    # Task 9 (Page 10 y=255..555) + Answer 9
    cp, cy = place_slices(out, src, [(9, 255, 555)])
    append_answer(out, f"{ANS_DIR}/ans_09.pdf", cp, cy)

    # Task 10 (Page 10 y=551..765 + Page 11 y=68..185) + Answer 10
    cp, cy = place_slices(out, src, [(9, 551, 765), (10, 68, 185)])
    append_answer(out, f"{ANS_DIR}/ans_10.pdf", cp, cy)

    # Task 11 / Day-4 Design Challenge (Page 11 y=184..765 + Page 12 y=68..536) + Answer 11
    place_slices(out, src, [(10, 184, 765)])
    cp, cy = place_slices(out, src, [(11, 68, 536)])
    append_answer(out, f"{ANS_DIR}/ans_11.pdf", cp, cy)

    # Final original Mark Distribution (Page 12 y=536..760 + Page 13 y=68..250)
    place_slices(out, src, [(11, 536, 760), (12, 68, 250)], top_margin=50.0, gap=12.0)

    # Stamp consistent pure-monochrome running header (pages 2+) and footer (all pages)
    total = len(out)
    for i, page in enumerate(out):
        page.draw_rect(pymupdf.Rect(50, 796, 546, 824), color=None, fill=(1, 1, 1))
        page.draw_line(pymupdf.Point(62, 796), pymupdf.Point(534, 796), color=(0.55, 0.55, 0.55), width=0.5)
        ft = f"CSA15 – Cloud Computing & Big Data Analytics – CO1 Assignment  |  D Raghul (192511115)  |  Page {i+1} of {total}"
        tw = pymupdf.get_text_length(ft, fontname="helv", fontsize=7.6)
        page.insert_text(pymupdf.Point((596.0 - tw) / 2, 809.5), ft,
                         fontname="helv", fontsize=7.6, color=(0.30, 0.30, 0.30))
        if i >= 1:
            hdr = "CSA15 – Cloud Computing and Big Data Analytics  |  CO1 Assignment  |  D Raghul (192511115)"
            page.insert_text(pymupdf.Point(62, 27), hdr, fontname="helv", fontsize=7.0, color=(0.38, 0.38, 0.38))
            page.draw_line(pymupdf.Point(62, 31), pymupdf.Point(534, 31), color=(0.65, 0.65, 0.65), width=0.4)

    out.save(FINAL_PDF, garbage=4, deflate=True)
    out.save(FINAL_PDF_ART, garbage=4, deflate=True)
    print(f"SUCCESS: {FINAL_PDF} ({total} pages, {os.path.getsize(FINAL_PDF)/1024:.1f} KiB)")
    src.close()
    out.close()

if __name__ == "__main__":
    build_filled_original()
    build_answer_pdfs()
    assemble_final_pdf()
