import matplotlib.pyplot as plt
import numpy as np


plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig, axes = plt.subplots(2, 3, figsize=(16, 9.5))
fig.suptitle('Performance & Resource Utilization Across All Experimental Steps', fontsize=15, fontweight='bold')

# داده‌های گام ۲، گام ۳، گام ۴ و گام ۵ (بر اساس اسکرین‌شات دقیق جدید)
categories = ['Step 2\n(GPU-Only)', 'Step 3\n(DRAM)', 'Step 4\n(Buffered SSD)', 'Step 5\n(Direct SSD)']
ttft = [1.6041, 1.6045, 1.6480, 1.5966]         # ثانیه
throughput = [66.57, 66.99, 65.74, 66.11]     # tokens/s
gpu_mem = [4557, 5177, 4557, 5177]           # MiB (مقدار دقیق گام ۵: 5177 MiB)
dram_mem = [3.48, 4.88, 6.54, 7.88]          # GiB (مقدار دقیق گام ۵: 7.88 GiB / 8067 MiB)
cpu_util = [275.7, 275.7, 267.8, 309.3]       # Percent Peak (مقدار دقیق گام ۵: 309.3%)
io_wait = [0.0, 0.0, 22.67, 1.01]            # Percent Peak (مقدار دقیق iostat گام ۵: 1.01%)

colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

# 1. TTFT
axes[0, 0].bar(categories, ttft, color=colors, width=0.45)
axes[0, 0].set_title('Time To First Token (TTFT)', fontweight='bold')
axes[0, 0].set_ylabel('Seconds (s)')
axes[0, 0].set_ylim(0, 2.2)
for i, v in enumerate(ttft):
    axes[0, 0].text(i, v + 0.05, f"{v:.4f}s", ha='center', fontsize=9, fontweight='bold')

# 2. Throughput
axes[0, 1].bar(categories, throughput, color=colors, width=0.45)
axes[0, 1].set_title('Throughput Rate', fontweight='bold')
axes[0, 1].set_ylabel('Tokens / Second')
axes[0, 1].set_ylim(0, 85)
for i, v in enumerate(throughput):
    axes[0, 1].text(i, v + 2, f"{v:.2f}", ha='center', fontsize=9, fontweight='bold')

# 3. GPU VRAM Memory Usage
axes[0, 2].bar(categories, gpu_mem, color=colors, width=0.45)
axes[0, 2].set_title('GPU VRAM Usage', fontweight='bold')
axes[0, 2].set_ylabel('MiB')
axes[0, 2].set_ylim(0, 6500)
for i, v in enumerate(gpu_mem):
    axes[0, 2].text(i, v + 120, f"{v} MiB", ha='center', fontsize=9, fontweight='bold')

# 4. System DRAM Usage
axes[1, 0].bar(categories, dram_mem, color=colors, width=0.45)
axes[1, 0].set_title('System DRAM Memory Usage', fontweight='bold')
axes[1, 0].set_ylabel('GiB')
axes[1, 0].set_ylim(0, 10)
for i, v in enumerate(dram_mem):
    axes[1, 0].text(i, v + 0.2, f"{v:.2f} GiB", ha='center', fontsize=9, fontweight='bold')

# 5. CPU Process Utilization (Peak)
axes[1, 1].bar(categories, cpu_util, color=colors, width=0.45)
axes[1, 1].set_title('Process CPU Utilization (Peak)', fontweight='bold')
axes[1, 1].set_ylabel('Percentage (%)')
axes[1, 1].set_ylim(0, 360)
for i, v in enumerate(cpu_util):
    axes[1, 1].text(i, v + 7, f"{v}%", ha='center', fontsize=9, fontweight='bold')

# 6. CPU I/O Wait Percentage (Peak)
axes[1, 2].bar(categories, io_wait, color=colors, width=0.45)
axes[1, 2].set_title('CPU I/O Wait Peak (%iowait)', fontweight='bold')
axes[1, 2].set_ylabel('Percentage (%)')
axes[1, 2].set_ylim(0, 28.0)
for i, v in enumerate(io_wait):
    axes[1, 2].text(i, v + 0.6, f"{v}%", ha='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('four_phase_charts.pdf', dpi=300, bbox_inches='tight')
plt.savefig('four_phase_charts.png', dpi=300, bbox_inches='tight')
print("Charts saved as four_phase_charts.pdf and four_phase_charts.png successfully!")
