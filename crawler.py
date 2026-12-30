
import os
import requests
from bs4 import BeautifulSoup
import pandas as pd
import xml.etree.ElementTree as ET


class DataCollector:
    """資料擷取類別：爬取PTT省錢板與讀取官方CPI資料"""

    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.headers = {"User-Agent": "Mozilla/5.0"}

    def crawl_ptt_lifeismoney(self, pages=3):
        """爬取PTT省錢板文章標題與推文數"""

        url = "https://www.ptt.cc/bbs/Lifeismoney/index.html"
        articles = []

        for _ in range(pages):
            res = requests.get(
                url,
                headers=self.headers,
                cookies={"over18": "1"},
                timeout=30
            )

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
            paging = soup.select("div.btn-group-paging a")

            if len(paging) < 2:
                break

            prev_btn = paging[1]
            url = "https://www.ptt.cc" + prev_btn["href"]

        df = pd.DataFrame(
            articles,
            columns=["title", "push_count", "date", "link"]
        )

        output_path = os.path.join(
            self.data_dir, "ptt_lifeismoney.csv"
        )

        df.to_csv(
            output_path,
            index=False,
            encoding="utf-8-sig"
        )

        print(f"[成功] 已爬取 {len(df)} 筆 PTT 資料，儲存至 {output_path}")

        return df

    def load_or_create_student_spending(self):
        """整合模擬大學生消費金額與官方CPI資料"""

        # 1. 讀取政府公開XML資料
        xml_path = os.path.join(
            self.data_dir, "pr0101a3m.xml"
        )

        if not os.path.exists(xml_path):
            raise FileNotFoundError(
                f"找不到CPI資料檔案：{xml_path}"
            )

        root = ET.parse(xml_path).getroot()

        # 2. 設定模擬消費金額與對應CPI項目
        categories = {
            "外食與餐飲": (5800, "17.外食費"),
            "手搖飲與零食": (1500, "161在外點用之咖啡、飲料"),
            "交通與通勤": (1200, "四.交通及通訊類"),
            "網購與服飾": (2100, "二.衣著類"),
            "休閒娛樂與訂閱": (900, "(2)娛樂服務"),
            "生活日用品": (1100, "3.家庭用品")
        }

        records = {}
        items = [v[1] for v in categories.values()]

        # 3. 擷取XML中的CPI年增率
        for obs in root.findall("Obs"):

            if obs.findtext("TYPE") != "年增率(%)":
                continue

            if obs.findtext("FREQ") != "M":
                continue

            item = obs.findtext("Item").split("(指數基期：")[0]
            period = obs.findtext("TIME_PERIOD")

            if item not in items:
                continue

            try:
                value = float(obs.findtext("Item_VALUE"))
            except (ValueError, TypeError):
                continue

            records.setdefault(period, {})[item] = value

        # 4. 取得六個項目皆有完整資料的最新月份
        latest = max(
            p for p, values in records.items()
            if all(item in values for item in items)
        )

        # 5. 整合消費金額與CPI資料
        data = []

        for category, (amount, item) in categories.items():
            data.append({
                "category": category,
                "monthly_avg": amount,
                "cpi_growth": records[latest][item],
                "cpi_item": item,
                "cpi_period": latest,
                "spending_source": "模擬資料"
            })

        df = pd.DataFrame(data)

        # 6. 將整合後的資料儲存成CSV
        file_path = os.path.join(
            self.data_dir, "student_spending.csv"
        )

        df.to_csv(
            file_path,
            index=False,
            encoding="utf-8-sig"
        )

        print(f"[成功] 已整合學生消費與 {latest} CPI 資料")
        print(f"[成功] 資料已儲存至 {file_path}")

        return df
