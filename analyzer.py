import sqlite3
import pandas as pd

class SpendingAnalyzer:
    """資料分析類別：整合 Pandas 清理與 SQLite3 資料庫查詢"""
    def __init__(self, db_path="data/spending_analysis.db"):
        self.db_path = db_path

    def clean_ptt_data(self, df_ptt):
        """清理 PTT 資料，並使用 lambda 轉換推文數與標記消費類別"""
        df = df_ptt.drop_duplicates(subset=["title"]).copy()

        # Lambda 運算式 1：將「爆」轉為 100，非數字轉為 0
        df["push_num"] = df["push_count"].apply(
            lambda x: 100 if x == "爆" else (int(x) if str(x).isdigit() else 0)
        )

        # Lambda 運算式 2：依照標題關鍵字自動分類討論主題
        def classify(title):
            if any(k in title for k in ["餐", "便當", "麥當勞", "肯德基", "超商", "咖啡", "飲料"]):
                return "餐飲飲品"
            elif any(k in title for k in ["蝦皮", "網購", "momo", "PChome", "折價", "券"]):
                return "網購優惠"
            elif any(k in title for k in ["衛生紙", "日用", "洗髮", "牙膏", "全聯"]):
                return "生活日用"
            return "其他省錢情報"

        df["topic"] = df["title"].apply(lambda t: classify(str(t)))
        return df

    def save_to_sqlite(self, df_ptt_clean, df_spending):
        """加分項目：將兩份資料表存入 SQLite3 資料庫"""
        conn = sqlite3.connect(self.db_path)
        df_ptt_clean.to_sql("ptt_articles", conn, if_exists="replace", index=False)
        df_spending.to_sql("student_spending", conn, if_exists="replace", index=False)
        conn.close()
        print(f"[成功] 資料已寫入 SQLite3 資料庫：{self.db_path}")

    def query_summary_from_db(self):
        """使用 SQL 查詢各主題的文章數與平均推文熱度"""
        conn = sqlite3.connect(self.db_path)
        sql_query = """
            SELECT topic AS 主題分類,
                   COUNT(*) AS 討論篇數,
                   ROUND(AVG(push_num), 1) AS 平均推文數
            FROM ptt_articles
            GROUP BY topic
            ORDER BY 討論篇數 DESC
        """
        summary_df = pd.read_sql_query(sql_query, conn)
        conn.close()
        return summary_df