# 英國彼倫物業顧問 Promised Land Property UK：重新設計概念網站

UX CIRCLES 為英國彼倫物業顧問（Promised Land Property Consultancy Ltd）製作的**非官方**概念網站。每頁頂部都有「概念」標示，頁尾亦有 UX CIRCLES 註明；全站設定 `noindex` 及 `robots.txt` 禁止搜尋器收錄，不會與官方渠道競爭。

- 繁體中文（香港用語）：`/`
- English：`/en/`
- 純 HTML／CSS／JS，無框架；GitHub Pages 預計網址 `https://uxcircles.github.io/promisedland/`

## 頁面

| 頁面 | 內容 |
| --- | --- |
| `index.html` | 首頁：印花稅估算（首屏工具）、三個城市、服務流程、三條印花稅規則、Jamaica Street 地圖 |
| `stamp-duty.html` | 印花稅完整計算（逐個稅階）、稅率表、香港物業／非居民／首次置業說明 |
| `contact.html` | Messenger 及 Facebook、查詢表格（複製內容後開啟 Messenger）、地圖 |
| `privacy.html`、`accessibility.html` | 私隱聲明（草稿，需業主審閱）、無障礙聲明 |
| `404.html` | 「這一站不存在」 |

## 如何修改

```bash
python3 _build/pages.py     # 重建所有 HTML（中英文字並排寫成 L(english, 中文)）
python3 _build/fonts.py     # 修改中文字後重新子集化字型
```

改 CSS／JS 後請把 `_build/pages.py` 內的 `V` 加一（快取）。地圖顏色在 `assets/map.js` 頂部的 `C`；步行路線來自 routing.openstreetmap.de，存於 `_build/routes.json`。

## 設計概念

- **招牌元素：路線圖 HKG → LIV · MAN · LDN。** 取自 Facebook 專頁名稱中的三個城市（Liverpool Manchester London），加上客人出發的香港。出現在頁首標誌、首屏、頁尾、favicon、地圖圖釘、內頁標題及 404 頁。
- **首屏類型：`tool-first`。** 香港買家最常見的問題是印花稅：仍持有香港物業會觸發 5% 較高稅率（GOV.UK：「anywhere in the world」），未住滿 183 日再加 2%。標題直接說出這一點，下面就是計算機。
- **字型：** Familjen Grotesk（標題，似機場指示牌）、Albert Sans（內文）、DM Mono（數字及城市代碼）、Chiron Sung HK（中文標題，香港字形）、Noto Sans TC（中文內文）。以上字型在作品集中均未用過。
- **顏色：** 磚紅 `#9a3b24`（Jamaica Street／Baltic Triangle 倉庫紅磚）、墨藍 `#17222a`（默西河）、琥珀 `#f2b33d`（航班顯示板）、米紙 `#f4efe6`。
- **與同類網站的分別：** JoyHome（藍＋金）、UKPM（青綠）、Withyou（Fraunces）都是文字＋圖片的首屏；本站首屏是可操作的工具，色溫轉暖，不用拱形相框或浮動標籤。
- **首頁字數：** 中文約 220 詞單位／英文約 300 字，首屏少於 45 字；首頁 8 張圖片，佔版面約 48%。

## 資料來源

| 資料 | 來源 |
| --- | --- |
| 名稱「英國彼倫物業顧問 Promised Land Property UK」、服務城市 Liverpool / Manchester / London | Facebook 專頁標題 facebook.com/plpcluk |
| Promised Land Property Consultancy Ltd，公司編號 11963158，2019 年 4 月 25 日成立，註冊辦事處 46B Jamaica Street, Liverpool L1 0AF，SIC 68310 地產代理 | Companies House |
| 印花稅稅率（2025 年 4 月 1 日起）、首次置業寬減、5% 較高稅率、2% 非居民附加稅 | GOV.UK（連結見 stamp-duty.html） |
| 步行時間（Liverpool Central 20 分鐘、Lime Street 25 分鐘） | routing.openstreetmap.de 路線 |

## 需要業主確認

Facebook 專頁需登入才能瀏覽，因此以下內容未能核實：

1. **電話、WhatsApp、電郵、營業時間**：網站暫時只用 Messenger（m.me/plpcluk）及 Facebook。
2. **服務流程**（揀區睇樓、視像睇樓、出價及文件、廣東話、出租管理）：屬物業顧問的一般工作，需按實際服務修改。
3. **46B Jamaica Street** 是註冊辦事處；OpenStreetMap 顯示 46 號地下為小食店，請確認客人是否到此會面。
4. **Propertymark 會籍**：有搜尋結果引述專頁提及，但未能獨立核實，故網站沒有提及。
5. 公司標誌及自家相片：暫時沒有，網站使用以下的城市相片。

## 圖片來源

全部來自 Unsplash，Unsplash License（可免費商用），**並非業主自家相片**。

| 檔案 | 內容 | 攝影師 | 來源 |
| --- | --- | --- | --- |
| `albert-dock.webp` | Albert Dock 及皇家利物大廈 | Gavin Allanwood | unsplash.com/photos/S9EJKHgCmWA |
| `liver-bird.webp` | 利物鳥 | Sreekumar Pillai | unsplash.com/photos/k4Xf8C8oJWs |
| `castlefield.webp` | 曼徹斯特 Castlefield | Chris Curry | unsplash.com/photos/8FXfFLJ0n0k |
| `manchester-street.webp` | 曼徹斯特紅磚街道 | Merve Selcuk Simsek | unsplash.com/photos/iADofJwUuXE |
| `keys.webp` | 新居鎖匙 | Jakub Żerdzicki | unsplash.com/photos/Ebj87ehFNNU |
| `stanley-dock.webp` | Stanley Dock 煙草倉庫 | James Giddins | unsplash.com/photos/AJvGic0DDb4 |
| `port-of-liverpool.webp` | 利物浦港口大樓 | megan (@meganleeming) | unsplash.com/photos/q2ot5CZT_NU |

地圖：MapLibre GL JS（BSD）＋ OpenFreeMap，地圖資料 © OpenStreetMap contributors。
