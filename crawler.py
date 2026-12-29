import os
import requests
from bs4 import BeautifulSoup
import pandas as pd

class DataCollector:
    """資料擷取類別：負責爬取 PTT 省錢板與讀取公開消費資料"""
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.headers = {"User-Agent": "Mozilla/5.0"}

    def crawl_ptt_lifeismoney(self, pages=3):
        """爬取 PTT 省錢板文章標題與推文數"""
        url = "https://www.ptt.cc/bbs/Lifeismoney/index.html"
        articles = []

        for _ in range(pages):
            res = requests.get(url, headers=self.headers, cookies={"over18": "1"})
            if res.status_code != 200:
                break
            soup = BeautifulSoup(res.text, "html.parser")

            for item in soup.select("div.r-ent"):
                title_tag = item.select_one("div.title a")
                if not title_tag:
                    continue
                nrec_tag = item.select_one("div.nrec span")
                date_tag = item.select_one("div.date")

                articles.append({
                    "title": title_tag.text.strip(),
                    "push_count": nrec_tag.text.strip() if nrec_tag else "0",
                    "date": date_tag.text.strip() if date_tag else "",
                    "link": "https://www.ptt.cc" + title_tag["href"]
                })

            # 尋找上一頁連結
            prev_btn = soup.select("div.btn-group-paging a")[1]
            url = "https://www.ptt.cc" + prev_btn["href"]

        df = pd.DataFrame(articles)
        output_path = os.path.join(self.data_dir, "ptt_lifeismoney.csv")
        df.to_csv(output_path, index=False, encoding="utf-8-sig")
        print(f"[成功] 已爬取 {len(df)} 筆 PTT 資料，儲存至 {output_path}")
        return df

    def load_or_create_student_spending(self):
        """讀取大學生月消費公開資料集（若無外部檔案則先建立模擬資料供測試）"""
        file_path = os.path.join(self.data_dir, "student_spending.csv")
        if os.path.exists(file_path):
            print(f"[成功] 讀取現有資料集：{file_path}")
            return pd.read_csv(file_path)

        # 範例預設資料（可替換為 data.gov.tw 下載的真實 CSV）
        sample_data = [
            {"category": "外食與餐飲", "monthly_avg": 5800, "cpi_growth": 3.2},
            {"category": "手搖飲與零食", "monthly_avg": 1500, "cpi_growth": 4.5},
            {"category": "交通與通勤", "monthly_avg": 1200, "cpi_growth": 1.1},
            {"category": "網購與服飾", "monthly_avg": 2100, "cpi_growth": 2.0},
            {"category": "休閒娛樂與訂閱", "monthly_avg": 900, "cpi_growth": 1.8},
            {"category": "生活日用品", "monthly_avg": 1100, "cpi_growth": 2.4},
        ]
        df = pd.DataFrame(sample_data)
        df.to_csv(file_path, index=False, encoding="utf-8-sig")
        print(f"[提示] 已建立範例消費資料集：{file_path}")
        return df