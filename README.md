# 英國彼倫物業顧問 Promised Land Property UK：重新設計概念網站

UX CIRCLES 為英國彼倫物業顧問（Promised Land Property Consultancy Ltd）製作的**非官方**概念網站。每頁頂部都有「概念」標示，頁尾亦有 UX CIRCLES 註明；全站設定 `noindex` 及 `robots.txt` 禁止搜尋器收錄，不會與官方渠道競爭。

- 繁體中文（香港用語）：`/`
- English：`/en/`
- 純 HTML／CSS／JS，無框架；GitHub Pages 預計網址 `https://uxcircles.github.io/promisedland/`

## 頁面

| 頁面 | 內容 |
| --- | --- |
| `index.html` | 首頁：印花稅估算（首屏工具）、三個城市、申命記經文、六項服務、L8 Studio 放租、三條印花稅規則、Baltic Creative 地圖 |
| `stamp-duty.html` | 印花稅完整計算（逐個稅階）、稅率表、香港物業／非居民／首次置業說明 |
| `contact.html` | 電話、WhatsApp、Messenger、查詢表格（開啟 WhatsApp 並填好內容）、地圖 |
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
- **標誌（簡化版）：** 保留原有標誌的屋頂三筆及「PLP」，去掉金色外框及中英文字行，改為 SVG，從 favicon 到頁首都清晰。名稱文字改在標誌旁以網站字型排出。原標誌來自 Facebook 專頁頭像。
- **顏色（取自標誌）：** 屋頂綠 `#c3d483`／`#95b155`／`#657a49`、PLP 橙 `#d9804a`（文字用加深的 `#a8501f`）、外框金 `#f4cc72`、深綠墨 `#1e2a22`、米紙 `#f7f3ea`。
- **名字的由來：** 專頁引用申命記 26:9「他……將我們領進這地方，把這流奶與蜜之地賜給我們。」，放在首頁相片橫幅上。
- **與同類網站的分別：** JoyHome（藍＋金）、UKPM（青綠）、Withyou（Fraunces）都是文字＋圖片的首屏；本站首屏是可操作的工具，色溫轉暖，不用拱形相框或浮動標籤。
- **首頁字數：** 中文約 220 詞單位／英文約 300 字，首屏少於 45 字；首頁 8 張圖片，佔版面約 48%。

## 資料來源

| 資料 | 來源 |
| --- | --- |
| 名稱「英國彼倫物業顧問 Promised Land Property UK」、服務城市 Liverpool / Manchester / London | Facebook 專頁標題 facebook.com/plpcluk |
| 類別 Property management company；地址 46B Jamaica Street, Baltic Creative, Liverpool；電話及 WhatsApp +44 7491 138281 | Facebook 專頁資料（業主截圖） |
| 六項服務、「香港人互助」、申命記 26:9 經文、L8 Studio 放租（£725／月連車位、不包 Bills、1 月 20 日起租、Zoopla 69039028） | Facebook 帖文，2026 年 12 月 7 日 |
| 標誌 | Facebook 專頁頭像 |
| Promised Land Property Consultancy Ltd，公司編號 11963158，2019 年 4 月 25 日成立，註冊辦事處 46B Jamaica Street, Liverpool L1 0AF，SIC 68310 地產代理 | Companies House |
| 印花稅稅率（2025 年 4 月 1 日起）、首次置業寬減、5% 較高稅率、2% 非居民附加稅 | GOV.UK（連結見 stamp-duty.html） |
| 步行時間（Liverpool Central 20 分鐘、Lime Street 25 分鐘） | routing.openstreetmap.de 路線 |

## 需要業主確認

1. **電郵、營業時間**：未有資料。
2. **L8 Studio 放租**：帖文日期 12 月 7 日，租出後請更換或移除此區。
3. **Propertymark 會籍**：未能核實，網站沒有提及。
4. **簡化標誌**：屬概念建議，業主可選擇沿用原標誌。

## 圖片來源

`flat-*.webp`（L8 Studio 五張）來自業主 2026 年 12 月 7 日的 Facebook 帖文，屬業主相片。其餘來自 Unsplash，Unsplash License（可免費商用），並非業主相片。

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
