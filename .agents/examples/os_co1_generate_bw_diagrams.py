import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b39ca042-0bc6-48c1-9a14-a8b59e3d2e25/scratch/diagrams_bw"
os.makedirs(OUT, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 8.5

# STRICT BLACK, WHITE & NEUTRAL GREY PALETTE ONLY (R == G == B)
BLK   = '#000000'
DARK  = '#262626'
MID   = '#555555'
LINE  = '#404040'
G_HDR = '#D9D9D9'   # Matches original Mark Distribution table header (#D9D9D9)
G_MED = '#E6E6E6'
G_LT  = '#F2F2F2'
G_VLT = '#F8F8F8'
WHT   = '#FFFFFF'

def box(ax, x, y, w, h, text, fc=G_LT, ec=BLK, lw=0.95, fs=7.8, bold=False, tc=BLK, ls='-'):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.003,rounding_size=0.012",
                       facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs,
            fontweight='bold' if bold else 'normal', color=tc)

def arrow(ax, x1, y1, x2, y2, label='', color=BLK, lw=1.05, ls='-', lx=0, ly=0, fs=6.8):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>,head_length=4,head_width=2.5',
                        color=color, linewidth=lw, linestyle=ls, mutation_scale=1.0)
    ax.add_patch(a)
    if label:
        ax.text((x1+x2)/2 + lx, (y1+y2)/2 + ly, label, ha='center', va='center',
                fontsize=fs, color=BLK, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.1', fc=WHT, ec='none', alpha=0.92))

# 1. OS Structures Comparison (Task 3)
def make_os_structures():
    fig, ax = plt.subplots(figsize=(8.6, 3.2), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Comparison of OS Kernel Structures for the Smart Hospital", ha='center', va='top', fontsize=10, fontweight='bold', color=BLK)

    # Panel A: Microkernel
    ax.text(0.165, 0.87, "A. Microkernel (Bedside Monitors: QNX)", ha='center', fontsize=8.0, fontweight='bold', color=BLK)
    box(ax, 0.02, 0.48, 0.29, 0.35, "", fc=G_VLT, ec=MID, lw=0.9, ls='--')
    ax.text(0.03, 0.81, "User Space", fontsize=6.5, color=DARK, va='top', fontweight='bold')
    box(ax, 0.035, 0.65, 0.085, 0.11, "Alarm\nApp", fc=WHT, ec=BLK, fs=6.8, bold=True)
    box(ax, 0.13, 0.65, 0.08, 0.11, "Sensor\nDriver", fc=G_MED, ec=BLK, fs=6.5)
    box(ax, 0.22, 0.65, 0.08, 0.11, "FS / Net\nServer", fc=G_MED, ec=BLK, fs=6.5)
    box(ax, 0.05, 0.51, 0.23, 0.08, "Fault Isolation: Driver crash != Kernel crash", fc=G_LT, ec=BLK, lw=0.8, ls=':', fs=5.7)
    box(ax, 0.02, 0.14, 0.29, 0.27, "", fc=G_HDR, ec=BLK, lw=1.1)
    ax.text(0.03, 0.39, "Kernel Space (Minimal)", fontsize=6.5, color=BLK, va='top', fontweight='bold')
    box(ax, 0.04, 0.20, 0.08, 0.12, "IPC", fc=WHT, ec=BLK, fs=7.0, bold=True)
    box(ax, 0.128, 0.20, 0.08, 0.12, "RT\nSched", fc=WHT, ec=BLK, fs=6.5, bold=True)
    box(ax, 0.216, 0.20, 0.08, 0.12, "Basic\nMem/IRQ", fc=WHT, ec=BLK, fs=6.0, bold=True)
    arrow(ax, 0.077, 0.65, 0.08, 0.32, "", color=BLK, lw=0.9)
    arrow(ax, 0.09, 0.32, 0.165, 0.65, "IPC", color=BLK, lw=0.9, lx=0.0, ly=-0.02, fs=6.0)
    box(ax, 0.02, 0.02, 0.29, 0.09, "Hardware (Sensors, CPU, RAM)", fc=G_MED, ec=BLK, fs=6.7, bold=True)

    # Panel B: Modular Monolithic
    ax.text(0.50, 0.87, "B. Modular Monolithic (DB/MRI: Linux)", ha='center', fontsize=8.0, fontweight='bold', color=BLK)
    box(ax, 0.355, 0.60, 0.29, 0.23, "", fc=G_VLT, ec=MID, lw=0.9, ls='--')
    ax.text(0.365, 0.81, "User Space", fontsize=6.5, color=DARK, va='top', fontweight='bold')
    box(ax, 0.375, 0.64, 0.12, 0.12, "DB Engine /\nCluster Daemon", fc=WHT, ec=BLK, fs=6.4, bold=True)
    box(ax, 0.51, 0.64, 0.12, 0.12, "MRI Compute\n(SMP Workers)", fc=WHT, ec=BLK, fs=6.4, bold=True)
    box(ax, 0.355, 0.14, 0.29, 0.40, "", fc=G_HDR, ec=BLK, lw=1.1)
    ax.text(0.365, 0.52, "Kernel Space (Single Address Space)", fontsize=6.5, color=BLK, va='top', fontweight='bold')
    box(ax, 0.37, 0.35, 0.085, 0.11, "VFS &\next4/XFS", fc=WHT, ec=BLK, fs=6.4)
    box(ax, 0.462, 0.35, 0.085, 0.11, "TCP/IP\nNet Stack", fc=WHT, ec=BLK, fs=6.4)
    box(ax, 0.554, 0.35, 0.078, 0.11, "CFS/EEVDF\nSched", fc=WHT, ec=BLK, fs=6.0)
    box(ax, 0.37, 0.18, 0.125, 0.12, "Memory Mgr /\nPage Cache / DMA", fc=WHT, ec=BLK, fs=6.0)
    box(ax, 0.505, 0.18, 0.127, 0.12, "Loadable Kernel\nModules (.ko)", fc=G_LT, ec=BLK, fs=6.0, bold=True)
    arrow(ax, 0.435, 0.64, 0.435, 0.54, "syscall", color=BLK, lw=0.9, lx=0.055, fs=5.8)
    arrow(ax, 0.57, 0.64, 0.57, 0.54, "", color=BLK, lw=0.9)
    box(ax, 0.355, 0.02, 0.29, 0.09, "Hardware (SMP CPUs, RAID, NIC, GPU)", fc=G_MED, ec=BLK, fs=6.5, bold=True)

    # Panel C: Hybrid / Layered
    ax.text(0.835, 0.87, "C. Hybrid / Layered (Tablets & Workst.)", ha='center', fontsize=8.0, fontweight='bold', color=BLK)
    box(ax, 0.69, 0.48, 0.29, 0.35, "", fc=G_VLT, ec=MID, lw=0.9, ls='--')
    ax.text(0.70, 0.81, "User Space", fontsize=6.5, color=DARK, va='top', fontweight='bold')
    box(ax, 0.71, 0.68, 0.25, 0.08, "Nurse / Doctor UI Apps", fc=WHT, ec=BLK, fs=6.6, bold=True)
    box(ax, 0.71, 0.58, 0.25, 0.075, "App Runtime (ART / Win32 Subsys.)", fc=G_MED, ec=BLK, fs=6.3)
    box(ax, 0.71, 0.495, 0.25, 0.065, "HAL / System Services (Power, Sec.)", fc=WHT, ec=BLK, fs=6.1)
    box(ax, 0.69, 0.14, 0.29, 0.27, "", fc=G_HDR, ec=BLK, lw=1.1)
    ax.text(0.70, 0.39, "Kernel Space (Linux / NT Executive)", fontsize=6.5, color=BLK, va='top', fontweight='bold')
    box(ax, 0.71, 0.19, 0.25, 0.14, "Scheduler  |  Memory  |  IPC\nBinder/ALPC  |  Power & Display Drivers", fc=WHT, ec=BLK, fs=6.1)
    arrow(ax, 0.835, 0.495, 0.835, 0.41, "syscall", color=BLK, lw=0.9, lx=0.055, fs=5.8)
    box(ax, 0.69, 0.02, 0.29, 0.09, "Hardware (ARM/x86, Battery, Wi-Fi)", fc=G_MED, ec=BLK, fs=6.5, bold=True)

    fig.tight_layout(pad=0.25)
    fig.savefig(f"{OUT}/fig_os_structures.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 2. Step-by-step read() System Call (Task 5)
def make_syscall_flow():
    fig, ax = plt.subplots(figsize=(8.4, 2.7), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.95, "Step-by-Step Execution of the read(fd, buf, count) System Call (x86-64 Linux)", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    ax.add_patch(FancyBboxPatch((0.01, 0.50), 0.98, 0.37, boxstyle="square,pad=0", fc=G_VLT, ec=MID, lw=0.8, ls='--'))
    ax.add_patch(FancyBboxPatch((0.01, 0.06), 0.98, 0.40, boxstyle="square,pad=0", fc=G_HDR, ec=BLK, lw=1.0))
    ax.text(0.02, 0.85, "USER MODE  (CPL=3, mode bit = 1)", fontsize=7.0, fontweight='bold', color=DARK, va='top')
    ax.text(0.02, 0.44, "KERNEL MODE (CPL=0, mode bit = 0)", fontsize=7.0, fontweight='bold', color=BLK, va='top')

    box(ax, 0.03, 0.57, 0.16, 0.20, "1. User Program\nread(fd, buf, n)", fc=WHT, ec=BLK, fs=7.2, bold=True)
    box(ax, 0.23, 0.57, 0.19, 0.20, "2. C Library (glibc)\nrax=0, rdi=fd,\nrsi=buf, rdx=n", fc=G_MED, ec=BLK, fs=6.7, bold=True)
    box(ax, 0.23, 0.14, 0.19, 0.21, "3. Trap / Entry\nSave user regs;\nswitch to kstack", fc=WHT, ec=BLK, fs=6.7, bold=True)
    box(ax, 0.46, 0.14, 0.21, 0.21, "4. Syscall Table\nsys_read() -> VFS ->\npage cache / driver", fc=WHT, ec=BLK, fs=6.7, bold=True)
    box(ax, 0.71, 0.14, 0.18, 0.21, "5. Copy & Return\ncopy_to_user(buf);\nrax=bytes; sysret", fc=WHT, ec=BLK, fs=6.7, bold=True)
    box(ax, 0.71, 0.57, 0.25, 0.20, "6. Resume User Mode\nCheck return / errno;\nprocess data", fc=WHT, ec=BLK, fs=7.0, bold=True)

    arrow(ax, 0.19, 0.67, 0.23, 0.67)
    arrow(ax, 0.325, 0.57, 0.325, 0.35, "syscall\n(1 -> 0)", lx=0.055, fs=6.1, color=BLK)
    arrow(ax, 0.42, 0.245, 0.46, 0.245)
    arrow(ax, 0.67, 0.245, 0.71, 0.245)
    arrow(ax, 0.80, 0.35, 0.80, 0.57, "sysret\n(0 -> 1)", lx=0.055, fs=6.1, color=BLK)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_syscall_flow.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 3. fork() / exec() / waitpid() Process Diagram (Task 7)
def make_process_diagram():
    fig, ax = plt.subplots(figsize=(8.6, 3.0), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Process Lifecycle in mini_shell: fork() -> execlp() -> waitpid() & _exit()", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    ax.text(0.02, 0.75, "Parent\n(mini_shell)", fontsize=7.5, fontweight='bold', color=BLK, va='center')
    box(ax, 0.12, 0.66, 0.13, 0.18, "printf(job 1)\nfflush(stdout)", fc=G_LT, ec=BLK, fs=6.6, bold=True)
    box(ax, 0.28, 0.66, 0.10, 0.18, "fork()\n(Job 1)", fc=G_HDR, ec=BLK, fs=6.6, bold=True)
    box(ax, 0.41, 0.66, 0.14, 0.18, "waitpid(p1)\n(blocked)", fc=G_VLT, ec=MID, ls='--', fs=6.5)
    box(ax, 0.58, 0.66, 0.14, 0.18, "print status 0\nprintf(job 2)\nfflush(stdout)", fc=G_LT, ec=BLK, fs=6.0, bold=True)
    box(ax, 0.75, 0.66, 0.10, 0.18, "fork()\n(Job 2)", fc=G_HDR, ec=BLK, fs=6.6, bold=True)
    box(ax, 0.87, 0.66, 0.11, 0.18, "waitpid(p2)\nstatus = 3", fc=WHT, ec=BLK, lw=1.2, fs=6.3, bold=True)

    arrow(ax, 0.25, 0.75, 0.28, 0.75)
    arrow(ax, 0.38, 0.75, 0.41, 0.75)
    arrow(ax, 0.55, 0.75, 0.58, 0.75)
    arrow(ax, 0.72, 0.75, 0.75, 0.75)
    arrow(ax, 0.85, 0.75, 0.87, 0.75)

    ax.text(0.02, 0.36, "Child 1\n(PID p1)", fontsize=7.3, fontweight='bold', color=BLK, va='center')
    box(ax, 0.28, 0.27, 0.12, 0.18, "CoW clone\n(p1 == 0)", fc=WHT, ec=BLK, fs=6.4)
    box(ax, 0.43, 0.27, 0.13, 0.18, "execlp(\"echo\",\n\"42\", NULL)\nprints 42", fc=G_MED, ec=BLK, fs=6.1, bold=True)
    arrow(ax, 0.33, 0.66, 0.33, 0.45, "clone", lx=0.035, fs=6.0)
    arrow(ax, 0.40, 0.36, 0.43, 0.36)
    arrow(ax, 0.495, 0.45, 0.495, 0.66, "exit(0)", lx=0.04, fs=6.0, color=BLK)

    ax.text(0.65, 0.36, "Child 2\n(PID p2)", fontsize=7.3, fontweight='bold', color=BLK, va='center')
    box(ax, 0.75, 0.27, 0.11, 0.18, "CoW clone\n(p2 == 0)", fc=WHT, ec=BLK, fs=6.3)
    box(ax, 0.88, 0.27, 0.10, 0.18, "_exit(3)\nno stdio flush", fc=G_MED, ec=BLK, ls='--', fs=6.0, bold=True)
    arrow(ax, 0.80, 0.66, 0.80, 0.45, "clone", lx=0.035, fs=6.0)
    arrow(ax, 0.86, 0.36, 0.88, 0.36)
    arrow(ax, 0.925, 0.45, 0.925, 0.66, "status 3", lx=-0.04, fs=6.0, color=BLK)

    box(ax, 0.02, 0.03, 0.96, 0.14,
        "If parent does NOT call waitpid(), exited child stays a ZOMBIE (PCB kept until reaped). If parent exits first, child becomes an ORPHAN (adopted by PID 1 / systemd).\n"
        "Buggy variant (redirected to file = fully buffered): omitting fflush(stdout) leaves \"shell: running job 2\\n\" in BOTH buffers; exit(3) in Child 2 flushes it a second time!",
        fc=G_LT, ec=BLK, lw=0.8, fs=6.3, tc=BLK)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_fork_exec_wait.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 4. Memory Hierarchy Pyramid (Task 9)
def make_memory_hierarchy():
    fig, ax = plt.subplots(figsize=(8.5, 3.3), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Memory Hierarchy & Smart Hospital Data Placement Plan", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    levels = [
        ("Registers",            "~0.3-1 ns",   "Hundreds B - few KB",  "Current sensor sample, alarm threshold",      '#1A1A1A', WHT),
        ("L1 / L2 / L3 Cache",   "~1-15 ns",    "32 KB - 64 MB",        "Hot patient ID index, ISR code/vectors",      '#404040', WHT),
        ("Main Memory (DRAM)",   "~50-100 ns",  "16 GB - 1 TB",         "Active EHR cache, RTOS state, DMA buffers",   '#666666', WHT),
        ("NVMe SSD",             "~20-100 us",  "512 GB - 10 TB",       "Live patient database, active MRI queue",     '#999999', BLK),
        ("Hard Disk (HDD/RAID)", "~5-10 ms",    "4 TB - 100+ TB",       "Historical EHR records, full MRI studies",    '#CCCCCC', BLK),
        ("Network / Cloud",      "~1-100 ms",   "Virtually unlimited",  "3-hospital shared records, off-site backups", '#EAEAEA', BLK),
    ]

    ax.text(0.24, 0.88, "Hierarchy Level (Faster Up  |  Larger Down)", ha='center', fontsize=7.5, fontweight='bold', color=BLK)
    ax.text(0.50, 0.88, "Typical Latency", ha='center', fontsize=7.5, fontweight='bold', color=BLK)
    ax.text(0.66, 0.88, "Typical Size", ha='center', fontsize=7.5, fontweight='bold', color=BLK)
    ax.text(0.86, 0.88, "Hospital Data Placed Here", ha='center', fontsize=7.5, fontweight='bold', color=BLK)

    top_y = 0.82
    row_h = 0.125
    cx = 0.24
    for i, (name, lat, sz, data, fc, tc) in enumerate(levels):
        y1 = top_y - i * row_h
        y0 = y1 - row_h + 0.012
        hw_top = 0.075 + i * 0.025
        hw_bot = 0.075 + (i + 1) * 0.025
        poly = Polygon([[cx - hw_top, y1], [cx + hw_top, y1], [cx + hw_bot, y0], [cx - hw_bot, y0]],
                       closed=True, facecolor=fc, edgecolor=BLK, linewidth=0.7)
        ax.add_patch(poly)
        ax.text(cx, (y0+y1)/2, name, ha='center', va='center', fontsize=6.9, fontweight='bold', color=tc)
        ax.text(0.50, (y0+y1)/2, lat, ha='center', va='center', fontsize=6.9, color=BLK)
        ax.text(0.66, (y0+y1)/2, sz, ha='center', va='center', fontsize=6.7, color=BLK)
        box(ax, 0.74, y0, 0.245, y1-y0, data, fc=G_VLT, ec=MID, lw=0.65, fs=6.3)

    ax.text(0.50, 0.025, "Note: Access times and sizes are typical industry reference ranges for evaluating placement decisions (not measured on this VM).",
            ha='center', fontsize=6.3, style='italic', color=MID)
    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_memory_hierarchy.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 5. Day-4 Redesign Architecture (Task 12)
def make_redesign():
    fig, ax = plt.subplots(figsize=(8.6, 2.8), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.95, "Day-4 Adapted Architecture: Home Remote Monitoring + Cloud Shared Records", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    box(ax, 0.02, 0.16, 0.22, 0.68, "", fc=G_VLT, ec=BLK, ls='--', lw=0.95)
    ax.text(0.13, 0.80, "Patient Homes (NEW)", ha='center', fontsize=7.2, fontweight='bold', color=BLK)
    box(ax, 0.04, 0.52, 0.18, 0.20, "Home Monitor\nEmbedded RTOS\n(FreeRTOS/Zephyr)", fc=WHT, ec=BLK, fs=6.3, bold=True)
    box(ax, 0.04, 0.22, 0.18, 0.22, "Local Alarm +\nStore-and-Forward\nFlash Ring Buffer", fc=G_LT, ec=BLK, fs=6.0)

    box(ax, 0.285, 0.26, 0.145, 0.48, "Untrusted Internet\nTLS 1.3 + mTLS\nMQTT/HTTPS\nZero-Trust\nAPI Gateway", fc=G_MED, ec=BLK, lw=1.15, fs=6.3, bold=True)

    box(ax, 0.475, 0.16, 0.24, 0.68, "", fc=G_HDR, ec=BLK, ls='--', lw=0.95)
    ax.text(0.595, 0.80, "Cloud Platform (NEW)", ha='center', fontsize=7.2, fontweight='bold', color=BLK)
    box(ax, 0.495, 0.52, 0.20, 0.20, "Distributed Cloud DB\nMulti-AZ Replication\n(Clustered Fail-over)", fc=WHT, ec=BLK, fs=6.1, bold=True)
    box(ax, 0.495, 0.22, 0.20, 0.22, "IAM / RBAC / Audit\nEncrypted Object Store\n(MRI Archives)", fc=WHT, ec=BLK, fs=6.0)

    box(ax, 0.76, 0.16, 0.22, 0.68, "", fc=G_VLT, ec=BLK, ls='-', lw=1.05)
    ax.text(0.87, 0.80, "3 Hospitals (RETAINED)", ha='center', fontsize=7.2, fontweight='bold', color=BLK)
    box(ax, 0.78, 0.52, 0.18, 0.20, "Bedside Monitors\nHard RTOS (QNX)\n<=10 ms Local Alarm", fc=WHT, ec=BLK, fs=6.0, bold=True)
    box(ax, 0.78, 0.22, 0.18, 0.22, "Tablets / Workst.\nMRI SMP + Local\nCache Fail-over DB", fc=G_LT, ec=BLK, fs=5.9)

    arrow(ax, 0.22, 0.62, 0.285, 0.56, "mTLS", ly=0.05, fs=5.8, color=BLK)
    arrow(ax, 0.43, 0.56, 0.495, 0.62, "ingests", ly=0.05, fs=5.8, color=BLK)
    arrow(ax, 0.695, 0.62, 0.78, 0.34, "VPN\nsync", ly=0.01, fs=5.7, color=BLK)
    arrow(ax, 0.78, 0.32, 0.695, 0.32, "", color=BLK)

    ax.text(0.50, 0.06, "Decision: MODIFY & HYBRIDISE (not full redesign) — Retain hospital hard-RTOS monitors & MRI SMP; add RTOS home edge + cloud distributed records.",
            ha='center', fontsize=6.7, fontweight='bold', color=BLK)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_hospital_redesign.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 6. Task 6 Benchmark Chart (Pure Grayscale + Hatching for B&W Print Clarity)
def make_task6_bench():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 2.9), dpi=220)
    labels = ['64 B', '512 B', '4 KiB', '64 KiB', '1 MiB', 'mmap']
    times_ms = [101.99, 22.47, 9.30, 5.88, 4.29, 9.69]
    rss_mb = [0.50, 0.50, 0.50, 0.50, 1.38, 20.42]
    shades = ['#262626', '#4D4D4D', '#808080', '#B3B3B3', '#D9D9D9', '#FFFFFF']
    hatches = ['', '', '', '', '', '///']

    bars1 = ax1.bar(labels, times_ms, color=shades, edgecolor=BLK, linewidth=0.8)
    for b, h in zip(bars1, hatches):
        if h: b.set_hatch(h)
    ax1.set_title("10 MiB Copy: Median Wall Time (3 warm runs)", fontsize=8.8, fontweight='bold', color=BLK)
    ax1.set_ylabel("Elapsed Time (ms)", fontsize=7.8, color=BLK)
    ax1.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax1.set_axisbelow(True)
    ax1.set_ylim(0, 122)
    ax1.tick_params(colors=BLK)
    for spine in ax1.spines.values(): spine.set_color(BLK)
    for bar, val in zip(bars1, times_ms):
        ax1.text(bar.get_x() + bar.get_width()/2, val + 2.2, f"{val:.1f}", ha='center', va='bottom', fontsize=6.9, fontweight='bold', color=BLK)

    bars2 = ax2.bar(labels, rss_mb, color=shades, edgecolor=BLK, linewidth=0.8)
    for b, h in zip(bars2, hatches):
        if h: b.set_hatch(h)
    ax2.set_title("10 MiB Copy: Peak RSS Memory (MiB)", fontsize=8.8, fontweight='bold', color=BLK)
    ax2.set_ylabel("Peak RSS (MiB)", fontsize=7.8, color=BLK)
    ax2.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax2.set_axisbelow(True)
    ax2.set_ylim(0, 24.5)
    ax2.tick_params(colors=BLK)
    for spine in ax2.spines.values(): spine.set_color(BLK)
    for bar, val in zip(bars2, rss_mb):
        ax2.text(bar.get_x() + bar.get_width()/2, val + 0.5, f"{val:.2f}", ha='center', va='bottom', fontsize=6.8, fontweight='bold', color=BLK)

    fig.tight_layout(pad=0.8)
    fig.savefig(f"{OUT}/fig_task6_bench.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 7. Task 10 Benchmark Chart (Pure Grayscale + Hatching)
def make_task10_bench():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 2.75), dpi=220)
    lbls = ['fork()\n+ waitpid()', 'pthread\n(seq join)', 'pthread\n(1000 conc.)']
    vals = [132.07, 40.75, 35.26]
    b1 = ax1.bar(lbls, vals, color=['#333333', '#8C8C8C', '#D9D9D9'], edgecolor=BLK, linewidth=0.8, width=0.55)
    ax1.set_title("N = 1,000 Creation Time (Measured, ms)", fontsize=8.7, fontweight='bold', color=BLK)
    ax1.set_ylabel("Wall Time (ms)", fontsize=7.8, color=BLK)
    ax1.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax1.set_axisbelow(True)
    ax1.set_ylim(0, 158)
    ax1.tick_params(colors=BLK)
    for spine in ax1.spines.values(): spine.set_color(BLK)
    for bar, val in zip(b1, vals):
        ax1.text(bar.get_x() + bar.get_width()/2, val + 3.0, f"{val:.1f} ms", ha='center', va='bottom', fontsize=7.0, fontweight='bold', color=BLK)

    lbls2 = ['fork() +\nexecve()', 'posix_spawn()']
    vals2 = [1274.06, 983.25]
    b2 = ax2.bar(lbls2, vals2, color=['#4D4D4D', '#D9D9D9'], edgecolor=BLK, linewidth=0.8, width=0.48)
    b2[1].set_hatch('//')
    ax2.set_title("Task 7: N = 1,000 /bin/true Launches (ms)", fontsize=8.7, fontweight='bold', color=BLK)
    ax2.set_ylabel("Wall Time (ms)", fontsize=7.8, color=BLK)
    ax2.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax2.set_axisbelow(True)
    ax2.set_ylim(0, 1520)
    ax2.tick_params(colors=BLK)
    for spine in ax2.spines.values(): spine.set_color(BLK)
    for bar, val in zip(b2, vals2):
        ax2.text(bar.get_x() + bar.get_width()/2, val + 25, f"{val:.1f} ms", ha='center', va='bottom', fontsize=7.0, fontweight='bold', color=BLK)

    fig.tight_layout(pad=0.8)
    fig.savefig(f"{OUT}/fig_task10_bench.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

if __name__ == "__main__":
    make_os_structures()
    make_syscall_flow()
    make_process_diagram()
    make_memory_hierarchy()
    make_redesign()
    make_task6_bench()
    make_task10_bench()
    print("Generated 7 pure grayscale diagrams/charts in", OUT)
