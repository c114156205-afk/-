
from crawler import DataCollector
from analyzer import SpendingAnalyzer
from visualizer import plot_ptt_topic_distribution, plot_student_spending


def main():
    print("=== 啟動：大學生消費大數據分析系統 ===")

    # 1. 資料擷取
    collector = DataCollector(data_dir="data")
    raw_ptt = collector.crawl_ptt_lifeismoney(pages=3)
    df_spending = collector.load_or_create_student_spending()

    # 2. 資料清理與SQLite3整合
    analyzer = SpendingAnalyzer(
        db_path="data/spending_analysis.db"
    )

    clean_ptt = analyzer.clean_ptt_data(raw_ptt)
    analyzer.save_to_sqlite(clean_ptt, df_spending)

    # 3. SQL查詢統計
    summary_df = analyzer.query_summary_from_db()

    print("\n--- SQL查詢分析結果 ---")
    print(summary_df)

    # 4. 儲存PTT分析結果
    summary_df.to_csv(
        "data/ptt_summary.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 5. CPI物價年增率分析
    cpi_summary = df_spending[
        ["category", "cpi_item", "cpi_period", "cpi_growth"]
    ].sort_values(
        "cpi_growth",
        ascending=False
    )

    print("\n--- 各消費類別CPI年增率分析 ---")
    print(cpi_summary.to_string(index=False))

    # 6. 儲存CPI分析結果
    cpi_summary.to_csv(
        "data/cpi_summary.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 7. 視覺化圖表輸出
    plot_ptt_topic_distribution(
        summary_df,
        output_dir="output"
    )

    plot_student_spending(
        df_spending,
        output_dir="output"
    )

    print("\n=== 所有分析流程執行完畢！請查看 data/ 與 output/ 資料夾 ===")


if __name__ == "__main__":
    main()
