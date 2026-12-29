import os
import matplotlib.pyplot as plt
import seaborn as sns

# 設定中文字體（Windows 預設使用微軟正黑體）
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False

def plot_ptt_topic_distribution(summary_df, output_dir="output"):
    """繪製 PTT 省錢板討論主題分佈圖"""
    os.makedirs(output_dir, exist_ok=True)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=summary_df, x="主題分類", y="討論篇數", palette="viridis")
    plt.title("PTT 省錢板各消費主題討論熱度", fontsize=14)
    plt.xlabel("主題分類")
    plt.ylabel("討論篇數")
    plt.tight_layout()
    save_path = os.path.join(output_dir, "ptt_topic_bar.png")
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{save_path}")

def plot_student_spending(df_spending, output_dir="output"):
    """繪製大學生每月平均消費結構圖"""
    os.makedirs(output_dir, exist_ok=True)
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df_spending, x="monthly_avg", y="category", palette="coolwarm")
    plt.title("大學生每月平均消費結構 (元)", fontsize=14)
    plt.xlabel("每月平均花費 (新台幣)")
    plt.ylabel("消費類別")
    plt.tight_layout()
    save_path = os.path.join(output_dir, "student_spending_bar.png")
    plt.savefig(save_path, dpi=300)
    plt.close()
    print(f"[成功] 已產出圖表：{save_path}")