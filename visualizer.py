import os
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字體（Windows 預設使用微軟正黑體）
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False

def plot_ptt_topic_distribution(summary_df, output_dir="output"):
    """繪製 PTT 省錢板討論主題分佈圖（長條圖 + 折線圖）"""
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. 原本的長條圖
    plt.figure(figsize=(8, 5))
    sns.barplot(data=summary_df, x="主題分類", y="討論篇數", palette="viridis")
    plt.title("PTT 省錢板各消費主題討論熱度", fontsize=14)
    plt.xlabel("主題分類")
    plt.ylabel("討論篇數")
    plt.tight_layout()
    bar_path = os.path.join(output_dir, "ptt_topic_bar.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{bar_path}")

    # 2. 新增的折線圖
    plt.figure(figsize=(8, 5))
    sns.lineplot(data=summary_df, x="主題分類", y="討論篇數", marker="o", linewidth=2.5, color="#2E86AB")
    plt.title("PTT 省錢板各消費主題討論熱度 (折線圖)", fontsize=14)
    plt.xlabel("主題分類")
    plt.ylabel("討論篇數")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    line_path = os.path.join(output_dir, "ptt_topic_line.png")
    plt.savefig(line_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{line_path}")

def plot_student_spending(df_spending, output_dir="output"):
    """繪製大學生每月平均消費結構圖（長條圖 + 折線圖）"""
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. 原本的長條圖
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df_spending, x="monthly_avg", y="category", palette="coolwarm")
    plt.title("大學生每月平均消費結構 (元)", fontsize=14)
    plt.xlabel("每月平均花費 (新台幣)")
    plt.ylabel("消費類別")
    plt.tight_layout()
    bar_path = os.path.join(output_dir, "student_spending_bar.png")
    plt.savefig(bar_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{bar_path}")

    # 2. 新增的折線圖（將消費類別放 X 軸，金額放 Y 軸比較好讀）
    plt.figure(figsize=(8, 5))
    sns.lineplot(data=df_spending, x="category", y="monthly_avg", marker="o", linewidth=2.5, color="#E07A5F")
    plt.title("大學生每月平均消費結構 (折線圖)", fontsize=14)
    plt.xlabel("消費類別")
    plt.ylabel("每月平均花費 (新台幣)")
    plt.xticks(rotation=30) # 如果類別名稱較長，稍微斜著放避免重疊
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    line_path = os.path.join(output_dir, "student_spending_line.png")
    plt.savefig(line_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{line_path}")