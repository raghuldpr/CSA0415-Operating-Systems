import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

OUT = "/home/antigravity/CSA0415-Operating-Systems/diagrams"
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 8.2

NAVY = '#1B365D'
BLUE = '#3E6B99'
AMBER = '#C07A1C'
RED = '#B83232'
GREEN = '#2F6F44'

# Chart 1: Task 6 — 10 MiB copy median elapsed time & syscalls
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 2.9), dpi=220)

labels = ['64 B', '512 B', '4 KiB', '64 KiB', '1 MiB', 'mmap']
times_ms = [101.99, 22.47, 9.30, 5.88, 4.29, 9.69]
colors = [RED, AMBER, BLUE, GREEN, GREEN, NAVY]

bars1 = ax1.bar(labels, times_ms, color=colors, edgecolor='#333333', linewidth=0.6)
ax1.set_title("10 MiB Copy: Median Wall Time (3 warm runs)", fontsize=8.8, fontweight='bold', color=NAVY)
ax1.set_ylabel("Elapsed Time (ms)", fontsize=7.8)
ax1.grid(axis='y', linestyle='--', alpha=0.45)
ax1.set_axisbelow(True)
ax1.set_ylim(0, 122)
for bar, val in zip(bars1, times_ms):
    ax1.text(bar.get_x() + bar.get_width()/2, val + 2.2, f"{val:.1f}", ha='center', va='bottom', fontsize=6.9, fontweight='bold')

# Peak RSS bar chart (log or broken view -> linear clear labels)
rss_mb = [0.50, 0.50, 0.50, 0.50, 1.38, 20.42]
bars2 = ax2.bar(labels, rss_mb, color=colors, edgecolor='#333333', linewidth=0.6)
ax2.set_title("10 MiB Copy: Peak RSS Memory (MiB)", fontsize=8.8, fontweight='bold', color=NAVY)
ax2.set_ylabel("Peak RSS (MiB)", fontsize=7.8)
ax2.grid(axis='y', linestyle='--', alpha=0.45)
ax2.set_axisbelow(True)
ax2.set_ylim(0, 24.5)
for bar, val in zip(bars2, rss_mb):
    ax2.text(bar.get_x() + bar.get_width()/2, val + 0.5, f"{val:.2f}", ha='center', va='bottom', fontsize=6.8, fontweight='bold')

fig.tight_layout(pad=0.8)
fig.savefig(f"{OUT}/fig_task6_bench.png", dpi=220, bbox_inches='tight')
plt.close(fig)

# Chart 2: Task 10 — 1,000 Processes vs 1,000 Threads & fork+exec vs posix_spawn
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 2.75), dpi=220)

lbls = ['fork()\n+ waitpid()', 'pthread\n(seq join)', 'pthread\n(1000 conc.)']
vals = [132.07, 40.75, 35.26]
rss_kb = [512, 512, 8576]
cs = [RED, GREEN, BLUE]

b1 = ax1.bar(lbls, vals, color=cs, edgecolor='#333333', linewidth=0.6, width=0.55)
ax1.set_title("N = 1,000 Creation Time (Measured, ms)", fontsize=8.7, fontweight='bold', color=NAVY)
ax1.set_ylabel("Wall Time (ms)", fontsize=7.8)
ax1.grid(axis='y', linestyle='--', alpha=0.45)
ax1.set_axisbelow(True)
ax1.set_ylim(0, 158)
for bar, val in zip(b1, vals):
    ax1.text(bar.get_x() + bar.get_width()/2, val + 3.0, f"{val:.1f} ms", ha='center', va='bottom', fontsize=7.0, fontweight='bold')

lbls2 = ['fork() +\nexecve()', 'posix_spawn()']
vals2 = [1274.06, 983.25]
b2 = ax2.bar(lbls2, vals2, color=[AMBER, NAVY], edgecolor='#333333', linewidth=0.6, width=0.48)
ax2.set_title("Task 7: N = 1,000 /bin/true Launches (ms)", fontsize=8.7, fontweight='bold', color=NAVY)
ax2.set_ylabel("Wall Time (ms)", fontsize=7.8)
ax2.grid(axis='y', linestyle='--', alpha=0.45)
ax2.set_axisbelow(True)
ax2.set_ylim(0, 1520)
for bar, val in zip(b2, vals2):
    ax2.text(bar.get_x() + bar.get_width()/2, val + 25, f"{val:.1f} ms", ha='center', va='bottom', fontsize=7.0, fontweight='bold')

fig.tight_layout(pad=0.8)
fig.savefig(f"{OUT}/fig_task10_bench.png", dpi=220, bbox_inches='tight')
plt.close(fig)

print("Generated benchmark charts in", OUT)
