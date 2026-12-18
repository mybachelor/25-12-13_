import time
import pandas as pd
from playwright.sync_api import sync_playwright
#first
KEYWORD = "新莊地政事務所 國家賠償"
MAX_PAGES = 3  # 先抓前 3 頁測試；想抓全部可改成 None
OUTPUT_FILE = "xinzhuang_judgments.csv"

def scrape_judicial_judgments():
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        print("正在開啟司法院裁判書系統...")
        page.goto("https://judgment.judicial.gov.tw/FJUD/default.aspx", wait_until="networkidle")

        page.fill("#txtKW", KEYWORD)
        page.click("#btnSimpleQry")
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        iframe = page.frame_locator("#iframe-data")

        current_page = 1
        while True:
            print(f"\n=== 正在抓取第 {current_page} 頁 ===")
            iframe.locator("table#jud tbody tr").first.wait_for(timeout=15000)
            rows = iframe.locator("table#jud tbody tr").all()

            for row in rows:
                title_link = row.locator("a#hlTitle")
                if title_link.count() == 0:
                    continue

                cells = row.locator("td").all()
                if len(cells) < 4:
                    continue

                case_title = title_link.inner_text().strip()
                case_date = cells[2].inner_text().strip()
                case_reason = cells[3].inner_text().strip()
                href = title_link.get_attribute("href")
                full_url = f"https://judgment.judicial.gov.tw/FJUD/{href}"

                # 開啟新分頁抓取判決書全文
                detail_page = context.new_page()
                full_text = ""
                try:
                    # 修正 3：逾時時間拉長至 30 秒
                    detail_page.goto(full_url, wait_until="domcontentloaded", timeout=30000)
                    # 修正 1：加上 .first 明確指定抓第一個 .text-pre（判決內文）
                    content_locator = detail_page.locator(".text-pre").first
                    if content_locator.count() > 0:
                        full_text = content_locator.inner_text().strip()
                    else:
                        full_text = detail_page.locator("body").inner_text().strip()
                except Exception as e:
                    print(f"  [錯誤] 無法讀取 {case_title}: {e}")
                finally:
                    detail_page.close()

                results.append({
                    "裁判字號": case_title,
                    "裁判日期": case_date,
                    "裁判案由": case_reason,
                    "網址": full_url,
                    "判決全文": full_text,
                })
                status = f"全文 {len(full_text)} 字" if full_text else "全文空白"
                print(f"  已抓取：{case_title} ({case_date}) - {status}")

                time.sleep(1.5)

            # 每抓完一頁就存檔一次，避免中途失敗白跑
            df = pd.DataFrame(results)
            df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
            print(f"已暫存目前共 {len(results)} 筆資料至 {OUTPUT_FILE}")

            if MAX_PAGES and current_page >= MAX_PAGES:
                break

            # 修正 2：加上 .first 指定點選第一個「下一頁」按鈕
            next_btn = iframe.locator("a#hlNext").first
            if next_btn.count() > 0 and next_btn.is_visible():
                next_btn.click()
                time.sleep(3)
                current_page += 1
            else:
                print("已達最後一頁。")
                break

        browser.close()

    print(f"\n全部完成！共抓取 {len(results)} 筆判決書，已儲存至 {OUTPUT_FILE}")

if __name__ == "__main__":
    scrape_judicial_judgments()