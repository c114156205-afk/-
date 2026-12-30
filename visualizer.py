
import os
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字體
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False


def plot_ptt_topic_distribution(summary_df, output_dir="output"):
    """繪製PTT省錢板討論主題分佈圖"""

    os.makedirs(output_dir, exist_ok=True)

    # 1. PTT討論熱度長條圖
    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=summary_df,
        x="主題分類",
        y="討論篇數",
        hue="主題分類",
        palette="viridis",
        legend=False
    )

    plt.title("PTT省錢板各消費主題討論熱度", fontsize=14)
    plt.xlabel("主題分類")
    plt.ylabel("討論篇數")
    plt.tight_layout()

    bar_path = os.path.join(output_dir, "ptt_topic_bar.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()

    print(f"[成功] 已產出圖表：{bar_path}")

    # 2. PTT討論熱度折線圖
    plt.figure(figsize=(8, 5))

    sns.lineplot(
        data=summary_df,
        x="主題分類",
        y="討論篇數",
        marker="o",
        linewidth=2.5,
        color="#2E86AB",
        sort=False
    )

    plt.title("PTT省錢板各消費主題討論熱度（折線圖）", fontsize=14)
    plt.xlabel("主題分類")
    plt.ylabel("討論篇數")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    line_path = os.path.join(output_dir, "ptt_topic_line.png")
    plt.savefig(line_path, dpi=300)
    plt.close()

    print(f"[成功] 已產出圖表：{line_path}")


def plot_student_spending(df_spending, output_dir="output"):
    """繪製模擬學生消費結構與官方CPI比較圖"""

    os.makedirs(output_dir, exist_ok=True)

    # 1. 大學生消費長條圖
    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=df_spending,
        x="monthly_avg",
        y="category",
        hue="category",
        palette="coolwarm",
        legend=False
    )

    plt.title("大學生每月消費結構（模擬資料）", fontsize=14)
    plt.xlabel("每月平均花費（新台幣）")
    plt.ylabel("消費類別")
    plt.tight_layout()

    bar_path = os.path.join(
        output_dir, "student_spending_bar.png"
    )

    plt.savefig(bar_path, dpi=300)
    plt.close()

    print(f"[成功] 已產出圖表：{bar_path}")

    # 2. 大學生消費折線圖
    plt.figure(figsize=(8, 5))

    sns.lineplot(
        data=df_spending,
        x="category",
        y="monthly_avg",
        marker="o",
        linewidth=2.5,
        color="#E07A5F",
        sort=False
    )

    plt.title("大學生每月消費結構（模擬折線圖）", fontsize=14)
    plt.xlabel("消費類別")
    plt.ylabel("每月平均花費（新台幣）")
    plt.xticks(rotation=30)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    line_path = os.path.join(
        output_dir, "student_spending_line.png"
    )

    plt.savefig(line_path, dpi=300)
    plt.close()

    print(f"[成功] 已產出圖表：{line_path}")

    # 3. 官方CPI年增率長條圖
    plt.figure(figsize=(10, 6))

    cpi_df = df_spending.sort_values(
        "cpi_growth",
        ascending=False
    )

    ax = sns.barplot(
        data=cpi_df,
        x="cpi_growth",
        y="cpi_item",
        color="#2E86AB"
    )

    # 顯示各項目數值
    for container in ax.containers:
        ax.bar_label(container, fmt="%.2f%%", padding=3)

    period = df_spending["cpi_period"].iloc[0]

    plt.title(f"各消費代表項目CPI年增率（{period}）", fontsize=14)
    plt.xlabel("物價年增率（%）")
    plt.ylabel("官方CPI項目")
    plt.axvline(0, color="gray", linewidth=0.8)
    plt.margins(x=0.15)
    plt.grid(axis="x", linestyle="--", alpha=0.4)
    plt.tight_layout()

    cpi_path = os.path.join(
        output_dir, "cpi_growth_bar.png"
    )

    plt.savefig(cpi_path, dpi=300)
    plt.close()

    print(f"[成功] 已產出圖表：{cpi_path}")
