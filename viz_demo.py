# -*- coding: utf-8 -*-
"""
可视化数据呈现示例：某工厂 2026 年月度生产数据看板
包含：柱状图（计划 vs 实际产量）+ 折线（达成率）双轴组合图
运行：python viz_demo.py  （输出 chart.png）
"""
import matplotlib
matplotlib.use("Agg")  # 无界面环境也能出图
import matplotlib.pyplot as plt

# 中文字体（Windows 自带微软雅黑）
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

months = ["1月", "2月", "3月", "4月", "5月", "6月",
          "7月", "8月", "9月", "10月", "11月", "12月"]
plan = [1200, 1100, 1250, 1300, 1280, 1350, 1400, 1380, 1420, 1450, 1400, 1500]
actual = [1150, 1205, 1180, 1345, 1310, 1420, 1360, 1445, 1470, 1490, 0, 0]  # 11-12月未发生
reach_rate = [a / p * 100 if p and a else None
              for a, p in zip(actual, plan)]

fig, ax1 = plt.subplots(figsize=(12, 6), dpi=120)

x = range(len(months))
w = 0.38
ax1.bar([i - w / 2 for i in x], plan, width=w,
        label="计划产量", color="#B0BEC5", edgecolor="none")
ax1.bar([i + w / 2 for i in x], actual, width=w,
        label="实际产量", color="#D32F2F", edgecolor="none")  # 涨=红，符合国内习惯
ax1.set_ylabel("产量（件）")
ax1.set_xticks(list(x))
ax1.set_xticklabels(months)
ax1.set_title("某工厂 2026 年月度生产计划达成看板", fontsize=15, fontweight="bold")
ax1.grid(axis="y", linestyle="--", alpha=0.4)

# 折线：达成率（右轴）
ax2 = ax1.twinx()
ax2.plot(list(x), reach_rate, marker="o", color="#1976D2",
         linewidth=2, label="达成率")
ax2.set_ylabel("达成率（%）")
ax2.set_ylim(0, 130)
ax2.axhline(100, color="#9E9E9E", linestyle=":", linewidth=1)

# 合并图例
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", ncol=3)

fig.tight_layout()
fig.savefig("chart.png", bbox_inches="tight")
print("已生成 chart.png")
