import matplotlib.pyplot as plt
import numpy as np


plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig, axes = plt.subplots(2, 3, figsize=(15, 9))
fig.suptitle('Performance & Resource Utilization Comparison', fontsize=16, fontweight='bold')

# داده‌های فاز ۲ (GPU-Only) و فاز ۳ (DRAM Offloading)
categories = ['GPU-Only (Baseline)', 'DRAM Offloading']
ttft = [1.6041, 1.6045]          # ثانیه
throughput = [66.57, 66.99]     # tokens/s
gpu_mem = [4557, 5177]          # MiB
dram_mem = [3.48, 4.88]          # GiB
cpu_util = [182.3, 201.3]        # Percent Peak
gpu_util = [97.5, 100.0]        # Percent Peak

colors = ['#1f77b4', '#ff7f0e']

# 1. TTFT
axes[0, 0].bar(categories, ttft, color=colors, width=0.4)
axes[0, 0].set_title('Time To First Token (TTFT)')
axes[0, 0].set_ylabel('Seconds (s)')
axes[0, 0].set_ylim(0, 2.0)
for i, v in enumerate(ttft):
    axes[0, 0].text(i, v + 0.05, f"{v:.4f}s", ha='center', fontweight='bold')

# 2. Throughput
axes[0, 1].bar(categories, throughput, color=colors, width=0.4)
axes[0, 1].set_title('Throughput')
axes[0, 1].set_ylabel('Tokens / Second')
axes[0, 1].set_ylim(0, 80)
for i, v in enumerate(throughput):
    axes[0, 1].text(i, v + 2, f"{v:.2f}", ha='center', fontweight='bold')

# 3. GPU Memory Usage
axes[0, 2].bar(categories, gpu_mem, color=colors, width=0.4)
axes[0, 2].set_title('GPU VRAM Memory Usage')
axes[0, 2].set_ylabel('MiB')
axes[0, 2].set_ylim(0, 6000)
for i, v in enumerate(gpu_mem):
    axes[0, 2].text(i, v + 100, f"{v} MiB", ha='center', fontweight='bold')

# 4. DRAM Usage
axes[1, 0].bar(categories, dram_mem, color=colors, width=0.4)
axes[1, 0].set_title('System DRAM Memory Usage')
axes[1, 0].set_ylabel('GiB')
axes[1, 0].set_ylim(0, 6)
for i, v in enumerate(dram_mem):
    axes[1, 0].text(i, v + 0.1, f"{v} GiB", ha='center', fontweight='bold')

# 5. CPU Process Utilization
axes[1, 1].bar(categories, cpu_util, color=colors, width=0.4)
axes[1, 1].set_title('Python Process CPU Utilization (Peak)')
axes[1, 1].set_ylabel('Percentage (%)')
axes[1, 1].set_ylim(0, 300)
for i, v in enumerate(cpu_util):
    axes[1, 1].text(i, v + 5, f"{v}%", ha='center', fontweight='bold')

# 6. GPU Utilization
axes[1, 2].bar(categories, gpu_util, color=colors, width=0.4)
axes[1, 2].set_title('GPU Utilization (Peak)')
axes[1, 2].set_ylabel('Percentage (%)')
axes[1, 2].set_ylim(0, 120)
for i, v in enumerate(gpu_util):
    axes[1, 2].text(i, v + 2, f"{v}%", ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('benchmark_charts.pdf', dpi=300, bbox_inches='tight')
plt.savefig('benchmark_charts.png', dpi=300, bbox_inches='tight')
print("Charts saved as benchmark_charts.pdf and benchmark_charts.png!")
