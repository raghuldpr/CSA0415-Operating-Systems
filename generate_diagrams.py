import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT = "/home/antigravity/CSA0415-Operating-Systems/diagrams"
os.makedirs(OUT, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 8.5

NAVY = '#1B365D'
SLATE = '#334E68'
BLUE_BG = '#EAF1F8'
GRAY_BG = '#F4F5F7'
BORDER = '#4A5568'
RED_BG = '#FDECEC'
RED_BD = '#B83232'
GREEN_BG = '#EBF7EF'
GREEN_BD = '#2F6F44'
AMBER_BG = '#FEF6E7'
AMBER_BD = '#B7791F'

def box(ax, x, y, w, h, text, fc=GRAY_BG, ec=BORDER, lw=1.0, fs=7.8, bold=False, tc='#111111', ls='-'):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.003,rounding_size=0.012",
                       facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs,
            fontweight='bold' if bold else 'normal', color=tc)

def arrow(ax, x1, y1, x2, y2, label='', color=NAVY, lw=1.1, ls='-', lx=0, ly=0, fs=6.8):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>,head_length=4,head_width=2.5',
                        color=color, linewidth=lw, linestyle=ls, mutation_scale=1.0)
    ax.add_patch(a)
    if label:
        ax.text((x1+x2)/2 + lx, (y1+y2)/2 + ly, label, ha='center', va='center',
                fontsize=fs, color=color, bbox=dict(boxstyle='round,pad=0.1', fc='white', ec='none', alpha=0.85))

# 1. OS Structures Comparison (Task 3)
def make_os_structures():
    fig, ax = plt.subplots(figsize=(8.6, 3.2), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Comparison of OS Kernel Structures for the Smart Hospital", ha='center', va='top', fontsize=10, fontweight='bold', color=NAVY)

    # Panel 1: Microkernel (Monitors - QNX/RTOS)
    ax.text(0.165, 0.87, "A. Microkernel (Bedside Monitors: QNX)", ha='center', fontsize=8.0, fontweight='bold', color=NAVY)
    box(ax, 0.02, 0.48, 0.29, 0.35, "", fc='#FAFBFC', ec=BORDER, lw=0.9, ls='--')
    ax.text(0.03, 0.81, "User Space", fontsize=6.5, color=SLATE, va='top', fontweight='bold')
    box(ax, 0.035, 0.65, 0.085, 0.11, "Alarm\nApp", fc=GREEN_BG, ec=GREEN_BD, fs=6.8, bold=True)
    box(ax, 0.13, 0.65, 0.08, 0.11, "Sensor\nDriver", fc=AMBER_BG, ec=AMBER_BD, fs=6.5)
    box(ax, 0.22, 0.65, 0.08, 0.11, "FS / Net\nServer", fc=AMBER_BG, ec=AMBER_BD, fs=6.5)
    box(ax, 0.06, 0.51, 0.21, 0.08, "Fault Isolation: Driver crash != Kernel crash", fc=RED_BG, ec=RED_BD, fs=5.7)
    box(ax, 0.02, 0.14, 0.29, 0.27, "", fc=BLUE_BG, ec=NAVY, lw=1.1)
    ax.text(0.03, 0.39, "Kernel Space (Minimal)", fontsize=6.5, color=NAVY, va='top', fontweight='bold')
    box(ax, 0.04, 0.20, 0.08, 0.12, "IPC", fc='white', ec=NAVY, fs=7.0, bold=True)
    box(ax, 0.128, 0.20, 0.08, 0.12, "RT\nSched", fc='white', ec=NAVY, fs=6.5, bold=True)
    box(ax, 0.216, 0.20, 0.08, 0.12, "Basic\nMem/IRQ", fc='white', ec=NAVY, fs=6.0, bold=True)
    arrow(ax, 0.077, 0.65, 0.08, 0.32, "", color=NAVY, lw=0.9)
    arrow(ax, 0.09, 0.32, 0.165, 0.65, "IPC", color=NAVY, lw=0.9, lx=0.0, ly=-0.02, fs=6.0)
    box(ax, 0.02, 0.02, 0.29, 0.09, "Hardware (Sensors, CPU, RAM)", fc='#E2E8F0', ec=BORDER, fs=6.7, bold=True)

    # Panel 2: Modular Monolithic (Linux - DB & Imaging)
    ax.text(0.50, 0.87, "B. Modular Monolithic (DB/MRI: Linux)", ha='center', fontsize=8.0, fontweight='bold', color=NAVY)
    box(ax, 0.355, 0.60, 0.29, 0.23, "", fc='#FAFBFC', ec=BORDER, lw=0.9, ls='--')
    ax.text(0.365, 0.81, "User Space", fontsize=6.5, color=SLATE, va='top', fontweight='bold')
    box(ax, 0.375, 0.64, 0.12, 0.12, "DB Engine /\nCluster Daemon", fc=GREEN_BG, ec=GREEN_BD, fs=6.4, bold=True)
    box(ax, 0.51, 0.64, 0.12, 0.12, "MRI Compute\n(SMP Workers)", fc=GREEN_BG, ec=GREEN_BD, fs=6.4, bold=True)
    box(ax, 0.355, 0.14, 0.29, 0.40, "", fc=BLUE_BG, ec=NAVY, lw=1.1)
    ax.text(0.365, 0.52, "Kernel Space (Single Address Space)", fontsize=6.5, color=NAVY, va='top', fontweight='bold')
    box(ax, 0.37, 0.35, 0.085, 0.11, "VFS &\next4/XFS", fc='white', ec=NAVY, fs=6.4)
    box(ax, 0.462, 0.35, 0.085, 0.11, "TCP/IP\nNet Stack", fc='white', ec=NAVY, fs=6.4)
    box(ax, 0.554, 0.35, 0.078, 0.11, "CFS/EEVDF\nSched", fc='white', ec=NAVY, fs=6.0)
    box(ax, 0.37, 0.18, 0.125, 0.12, "Memory Mgr /\nPage Cache / DMA", fc='white', ec=NAVY, fs=6.0)
    box(ax, 0.505, 0.18, 0.127, 0.12, "Loadable Kernel\nModules (.ko)", fc=AMBER_BG, ec=AMBER_BD, fs=6.0, bold=True)
    arrow(ax, 0.435, 0.64, 0.435, 0.54, "syscall", color=NAVY, lw=0.9, lx=0.055, fs=5.8)
    arrow(ax, 0.57, 0.64, 0.57, 0.54, "", color=NAVY, lw=0.9)
    box(ax, 0.355, 0.02, 0.29, 0.09, "Hardware (SMP CPUs, RAID, NIC, GPU)", fc='#E2E8F0', ec=BORDER, fs=6.5, bold=True)

    # Panel 3: Hybrid / Layered (Windows/Android)
    ax.text(0.835, 0.87, "C. Hybrid / Layered (Tablets & Workst.)", ha='center', fontsize=8.0, fontweight='bold', color=NAVY)
    box(ax, 0.69, 0.48, 0.29, 0.35, "", fc='#FAFBFC', ec=BORDER, lw=0.9, ls='--')
    ax.text(0.70, 0.81, "User Space", fontsize=6.5, color=SLATE, va='top', fontweight='bold')
    box(ax, 0.71, 0.68, 0.25, 0.08, "Nurse / Doctor UI Apps", fc=GREEN_BG, ec=GREEN_BD, fs=6.6, bold=True)
    box(ax, 0.71, 0.58, 0.25, 0.075, "App Runtime (ART / Win32 Subsys.)", fc=AMBER_BG, ec=AMBER_BD, fs=6.3)
    box(ax, 0.71, 0.495, 0.25, 0.065, "HAL / System Services (Power, Sec.)", fc='white', ec=BORDER, fs=6.1)
    box(ax, 0.69, 0.14, 0.29, 0.27, "", fc=BLUE_BG, ec=NAVY, lw=1.1)
    ax.text(0.70, 0.39, "Kernel Space (Linux / NT Executive)", fontsize=6.5, color=NAVY, va='top', fontweight='bold')
    box(ax, 0.71, 0.19, 0.25, 0.14, "Scheduler • Memory • IPC\nBinder/ALPC • Power & Display Drivers", fc='white', ec=NAVY, fs=6.2)
    arrow(ax, 0.835, 0.495, 0.835, 0.41, "syscall", color=NAVY, lw=0.9, lx=0.055, fs=5.8)
    box(ax, 0.69, 0.02, 0.29, 0.09, "Hardware (ARM/x86, Battery, Wi-Fi)", fc='#E2E8F0', ec=BORDER, fs=6.5, bold=True)

    fig.tight_layout(pad=0.25)
    fig.savefig(f"{OUT}/fig_os_structures.png", dpi=220, bbox_inches='tight')
    plt.close(fig)

# 2. Step-by-step read() System Call (Task 5)
def make_syscall_flow():
    fig, ax = plt.subplots(figsize=(8.4, 2.7), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.95, "Step-by-Step Execution of the read(fd, buf, count) System Call (x86-64 Linux)", ha='center', va='top', fontsize=9.8, fontweight='bold', color=NAVY)

    # User vs kernel horizontal bands
    ax.add_patch(FancyBboxPatch((0.01, 0.50), 0.98, 0.37, boxstyle="square,pad=0", fc='#F7FAFC', ec=BORDER, lw=0.8, ls='--'))
    ax.add_patch(FancyBboxPatch((0.01, 0.06), 0.98, 0.40, boxstyle="square,pad=0", fc=BLUE_BG, ec=NAVY, lw=1.0))
    ax.text(0.02, 0.85, "USER MODE  (CPL=3, mode bit = 1)", fontsize=7.0, fontweight='bold', color=SLATE, va='top')
    ax.text(0.02, 0.44, "KERNEL MODE (CPL=0, mode bit = 0)", fontsize=7.0, fontweight='bold', color=NAVY, va='top')

    box(ax, 0.03, 0.57, 0.16, 0.20, "1. User Program\nread(fd, buf, n)", fc=GREEN_BG, ec=GREEN_BD, fs=7.2, bold=True)
    box(ax, 0.23, 0.57, 0.19, 0.20, "2. C Library (glibc)\nrax=0, rdi=fd,\nrsi=buf, rdx=n", fc=AMBER_BG, ec=AMBER_BD, fs=6.7, bold=True)
    box(ax, 0.23, 0.14, 0.19, 0.21, "3. Trap / Entry\nSave user regs;\nswitch to kstack", fc='white', ec=NAVY, fs=6.7, bold=True)
    box(ax, 0.46, 0.14, 0.21, 0.21, "4. Syscall Table\nsys_read() → VFS →\npage cache / driver", fc='white', ec=NAVY, fs=6.7, bold=True)
    box(ax, 0.71, 0.14, 0.18, 0.21, "5. Copy & Return\ncopy_to_user(buf);\nrax=bytes; sysret", fc='white', ec=NAVY, fs=6.7, bold=True)
    box(ax, 0.71, 0.57, 0.25, 0.20, "6. Resume User Mode\nCheck return / errno;\nprocess data", fc=GREEN_BG, ec=GREEN_BD, fs=7.0, bold=True)

    arrow(ax, 0.19, 0.67, 0.23, 0.67)
    arrow(ax, 0.325, 0.57, 0.325, 0.35, "syscall\n(1 → 0)", lx=0.055, fs=6.1, color=RED_BD)
    arrow(ax, 0.42, 0.245, 0.46, 0.245)
    arrow(ax, 0.67, 0.245, 0.71, 0.245)
    arrow(ax, 0.80, 0.35, 0.80, 0.57, "sysret\n(0 → 1)", lx=0.055, fs=6.1, color=GREEN_BD)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_syscall_flow.png", dpi=220, bbox_inches='tight')
    plt.close(fig)

# 3. fork() / exec() / waitpid() Process Diagram (Task 7)
def make_process_diagram():
    fig, ax = plt.subplots(figsize=(8.6, 3.0), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Process Lifecycle in mini_shell: fork() → execlp() → waitpid() & _exit()", ha='center', va='top', fontsize=9.8, fontweight='bold', color=NAVY)

    # Parent timeline
    ax.text(0.02, 0.75, "Parent\n(mini_shell)", fontsize=7.5, fontweight='bold', color=NAVY, va='center')
    box(ax, 0.12, 0.66, 0.13, 0.18, "printf(job 1)\nfflush(stdout)", fc=BLUE_BG, ec=NAVY, fs=6.6, bold=True)
    box(ax, 0.28, 0.66, 0.10, 0.18, "fork()\n(Job 1)", fc=AMBER_BG, ec=AMBER_BD, fs=6.6, bold=True)
    box(ax, 0.41, 0.66, 0.14, 0.18, "waitpid(p1)\n(blocked)", fc=GRAY_BG, ec=BORDER, fs=6.5)
    box(ax, 0.58, 0.66, 0.14, 0.18, "print status 0\nprintf(job 2)\nfflush(stdout)", fc=BLUE_BG, ec=NAVY, fs=6.0, bold=True)
    box(ax, 0.75, 0.66, 0.10, 0.18, "fork()\n(Job 2)", fc=AMBER_BG, ec=AMBER_BD, fs=6.6, bold=True)
    box(ax, 0.87, 0.66, 0.11, 0.18, "waitpid(p2)\nstatus = 3", fc=GREEN_BG, ec=GREEN_BD, fs=6.3, bold=True)

    arrow(ax, 0.25, 0.75, 0.28, 0.75)
    arrow(ax, 0.38, 0.75, 0.41, 0.75)
    arrow(ax, 0.55, 0.75, 0.58, 0.75)
    arrow(ax, 0.72, 0.75, 0.75, 0.75)
    arrow(ax, 0.85, 0.75, 0.87, 0.75)

    # Child 1
    ax.text(0.02, 0.36, "Child 1\n(PID p1)", fontsize=7.3, fontweight='bold', color=GREEN_BD, va='center')
    box(ax, 0.28, 0.27, 0.12, 0.18, "CoW clone\n(p1 == 0)", fc=GREEN_BG, ec=GREEN_BD, fs=6.4)
    box(ax, 0.43, 0.27, 0.13, 0.18, "execlp(\"echo\",\n\"42\", NULL)\nprints 42", fc=GREEN_BG, ec=GREEN_BD, fs=6.1, bold=True)
    arrow(ax, 0.33, 0.66, 0.33, 0.45, "clone", lx=0.035, fs=6.0)
    arrow(ax, 0.40, 0.36, 0.43, 0.36)
    arrow(ax, 0.495, 0.45, 0.495, 0.66, "exit(0)", lx=0.04, fs=6.0, color=GREEN_BD)

    # Child 2
    ax.text(0.65, 0.36, "Child 2\n(PID p2)", fontsize=7.3, fontweight='bold', color=RED_BD, va='center')
    box(ax, 0.75, 0.27, 0.11, 0.18, "CoW clone\n(p2 == 0)", fc=RED_BG, ec=RED_BD, fs=6.3)
    box(ax, 0.88, 0.27, 0.10, 0.18, "_exit(3)\nno stdio flush", fc=RED_BG, ec=RED_BD, fs=6.0, bold=True)
    arrow(ax, 0.80, 0.66, 0.80, 0.45, "clone", lx=0.035, fs=6.0)
    arrow(ax, 0.86, 0.36, 0.88, 0.36)
    arrow(ax, 0.925, 0.45, 0.925, 0.66, "status 3", lx=-0.04, fs=6.0, color=RED_BD)

    # Note strip about zombie/orphan & bug
    box(ax, 0.02, 0.03, 0.96, 0.14,
        "If parent does NOT call waitpid(), exited child stays a ZOMBIE (PCB kept until reaped). If parent exits first, child becomes an ORPHAN (adopted by PID 1 / systemd).\n"
        "Buggy variant (redirected to file = fully buffered): omitting fflush(stdout) leaves \"shell: running job 2\\n\" in BOTH buffers; exit(3) in Child 2 flushes it a second time!",
        fc=AMBER_BG, ec=AMBER_BD, fs=6.3, tc='#222222')

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_fork_exec_wait.png", dpi=220, bbox_inches='tight')
    plt.close(fig)

# 4. Memory Hierarchy Pyramid (Task 9)
def make_memory_hierarchy():
    fig, ax = plt.subplots(figsize=(8.5, 3.3), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Memory Hierarchy & Smart Hospital Data Placement Plan", ha='center', va='top', fontsize=9.8, fontweight='bold', color=NAVY)

    levels = [
        ("Registers",           "~0.3–1 ns",   "Hundreds B – few KB",  "Current sensor sample, alarm threshold",      '#1B365D', 'white'),
        ("L1 / L2 / L3 Cache",  "~1–15 ns",    "32 KB – 64 MB",        "Hot patient ID index, ISR code/vectors",      '#2B4C7E', 'white'),
        ("Main Memory (DRAM)",  "~50–100 ns",  "16 GB – 1 TB",         "Active EHR cache, RTOS state, DMA buffers",   '#3E6B99', 'white'),
        ("NVMe SSD",            "~20–100 µs",  "512 GB – 10 TB",       "Live patient database, active MRI queue",     '#5A8BB5', 'white'),
        ("Hard Disk (HDD/RAID)","~5–10 ms",    "4 TB – 100+ TB",       "Historical EHR records, full MRI studies",    '#90B4CE', '#111111'),
        ("Network / Cloud",     "~1–100 ms",   "Virtually unlimited",  "3-hospital shared records, off-site backups", '#CBDCEB', '#111111'),
    ]

    ax.text(0.24, 0.88, "Hierarchy Level (Faster ↑  |  Larger ↓)", ha='center', fontsize=7.5, fontweight='bold', color=SLATE)
    ax.text(0.50, 0.88, "Typical Latency", ha='center', fontsize=7.5, fontweight='bold', color=SLATE)
    ax.text(0.66, 0.88, "Typical Size", ha='center', fontsize=7.5, fontweight='bold', color=SLATE)
    ax.text(0.86, 0.88, "Hospital Data Placed Here", ha='center', fontsize=7.5, fontweight='bold', color=SLATE)

    top_y = 0.82
    row_h = 0.125
    cx = 0.24
    for i, (name, lat, sz, data, fc, tc) in enumerate(levels):
        y1 = top_y - i * row_h
        y0 = y1 - row_h + 0.012
        hw_top = 0.075 + i * 0.025
        hw_bot = 0.075 + (i + 1) * 0.025
        poly = Polygon([[cx - hw_top, y1], [cx + hw_top, y1], [cx + hw_bot, y0], [cx - hw_bot, y0]],
                       closed=True, facecolor=fc, edgecolor='white', linewidth=1.2)
        ax.add_patch(poly)
        ax.text(cx, (y0+y1)/2, name, ha='center', va='center', fontsize=6.9, fontweight='bold', color=tc)
        ax.text(0.50, (y0+y1)/2, lat, ha='center', va='center', fontsize=6.9, color='#111111')
        ax.text(0.66, (y0+y1)/2, sz, ha='center', va='center', fontsize=6.7, color='#111111')
        box(ax, 0.74, y0, 0.245, y1-y0, data, fc=GRAY_BG, ec='#CBD5E1', lw=0.7, fs=6.3)

    ax.text(0.50, 0.025, "Note: Access times and sizes are typical industry reference ranges for evaluating placement decisions (not measured on this VM).",
            ha='center', fontsize=6.3, style='italic', color='#555555')
    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_memory_hierarchy.png", dpi=220, bbox_inches='tight')
    plt.close(fig)

# 5. Day-4 Redesign Architecture (Task 12)
def make_redesign():
    fig, ax = plt.subplots(figsize=(8.6, 2.8), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.95, "Day-4 Adapted Architecture: Home Remote Monitoring + Cloud Shared Records", ha='center', va='top', fontsize=9.8, fontweight='bold', color=NAVY)

    # Home zone
    box(ax, 0.02, 0.16, 0.22, 0.68, "", fc=AMBER_BG, ec=AMBER_BD, ls='--', lw=1.0)
    ax.text(0.13, 0.80, "Patient Homes (NEW)", ha='center', fontsize=7.2, fontweight='bold', color=AMBER_BD)
    box(ax, 0.04, 0.52, 0.18, 0.20, "Home Monitor\nEmbedded RTOS\n(FreeRTOS/Zephyr)", fc='white', ec=AMBER_BD, fs=6.3, bold=True)
    box(ax, 0.04, 0.22, 0.18, 0.22, "Local Alarm +\nStore-and-Forward\nFlash Ring Buffer", fc='white', ec=AMBER_BD, fs=6.0)

    # Edge / Internet
    box(ax, 0.285, 0.26, 0.145, 0.48, "Untrusted Internet\nTLS 1.3 + mTLS\nMQTT/HTTPS\nZero-Trust\nAPI Gateway", fc=RED_BG, ec=RED_BD, fs=6.3, bold=True)

    # Cloud zone
    box(ax, 0.475, 0.16, 0.24, 0.68, "", fc=BLUE_BG, ec=NAVY, ls='--', lw=1.0)
    ax.text(0.595, 0.80, "Cloud Platform (NEW)", ha='center', fontsize=7.2, fontweight='bold', color=NAVY)
    box(ax, 0.495, 0.52, 0.20, 0.20, "Distributed Cloud DB\nMulti-AZ Replication\n(Clustered Fail-over)", fc='white', ec=NAVY, fs=6.1, bold=True)
    box(ax, 0.495, 0.22, 0.20, 0.22, "IAM / RBAC / Audit\nEncrypted Object Store\n(MRI Archives)", fc='white', ec=NAVY, fs=6.0)

    # Hospital On-Prem
    box(ax, 0.76, 0.16, 0.22, 0.68, "", fc=GREEN_BG, ec=GREEN_BD, ls='--', lw=1.0)
    ax.text(0.87, 0.80, "3 Hospitals (RETAINED)", ha='center', fontsize=7.2, fontweight='bold', color=GREEN_BD)
    box(ax, 0.78, 0.52, 0.18, 0.20, "Bedside Monitors\nHard RTOS (QNX)\n≤10 ms Local Alarm", fc='white', ec=GREEN_BD, fs=6.0, bold=True)
    box(ax, 0.78, 0.22, 0.18, 0.22, "Tablets / Workst.\nMRI SMP + Local\nCache Fail-over DB", fc='white', ec=GREEN_BD, fs=5.9)

    arrow(ax, 0.22, 0.62, 0.285, 0.56, "mTLS", ly=0.05, fs=5.8, color=RED_BD)
    arrow(ax, 0.43, 0.56, 0.495, 0.62, "ingests", ly=0.05, fs=5.8, color=NAVY)
    arrow(ax, 0.695, 0.62, 0.78, 0.34, "VPN\nsync", ly=0.01, fs=5.7, color=GREEN_BD)
    arrow(ax, 0.78, 0.32, 0.695, 0.32, "", color=NAVY)

    ax.text(0.50, 0.06, "Decision: MODIFY & HYBRIDISE (not full redesign) — Retain hospital hard-RTOS monitors & MRI SMP; add RTOS home edge + cloud distributed records.",
            ha='center', fontsize=6.7, fontweight='bold', color=NAVY)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_hospital_redesign.png", dpi=220, bbox_inches='tight')
    plt.close(fig)

if __name__ == "__main__":
    make_os_structures()
    make_syscall_flow()
    make_process_diagram()
    make_memory_hierarchy()
    make_redesign()
    print("Generated 5 diagrams in", OUT)
