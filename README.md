# 學伴橋 LearnBridge Hub

SEN／兒童學習機構後台：老師派功課、全班進度、家長週報，配合六個學習 App
（倉頡及速成小特工、小小歷史探索家、快樂小商場、聖經小精靈冒險島、快樂時鐘樂園、奇幻數字探險樂園）。

- **本機優先、零收集**：班級資料只存裝置瀏覽器（localStorage），無後端、無追蹤、無分析。
- **兒童永不賣廣告**：全站無廣告、無廣告位、無付費去廣告開關。
- **唔排名、唔扣星**：星星只升不跌；「值得多陪伴」按重溫到期溫和提示，唔係成績排名。
- **雙模式**：一般模式（大字大掣、三步派功課）／進階模式（AI 分析、班級管理、備份匯入匯出、產品比較）。
- **三語**：繁體中文（香港用字，預設）／简体中文／English，即時切換並記住選擇。
- **不同人士**：字體三檔、高對比、減少動畫、低刺激、鍵盤與螢幕閱讀器標籤、廣東話朗讀（視裝置語音）。
- **AI 分析只喺家長／老師進階區**：無 Key 本機規則分析零上傳；可選自帶最多 5 個 Agent，
  本地免費（Ollama／LM Studio／Jan／GPT4All／llama.cpp）→雲端免費額度（Groq／OpenRouter free）→付費可選明示。
  Key 只存裝置（預設工作階段）、匯出剔除、送出前預覽匿名彙總（唔含姓名／化名），額度用完降級本機、唔彈付費升級。
- **PWA**：首次開啟需要網絡，之後核心功能可離線使用；可加入主畫面。

## 名稱與圖示（工作名）

候選：① **學伴橋 LearnBridge Hub（推薦，現用）** ② 班伴通 ClassMate Care Hub ③ 小步學堂後台 Little Steps Hub。
圖示：深青底＋橙色橋拱＋白橋柱＋星星，寓意老師、家長、小朋友三方連接；已生成 SVG＋192／512 PNG。
正式公開品牌前必須查商標／域名／社交帳號；未註冊任何域名或帳號。

## 私隱界線（誠實限制）

- 請只用化名／編號，唔好輸入兒童全名、身份證、相片或聯絡資料。
- 目前無雲同步、無多老師即時協作；換裝置靠匯出／匯入備份 JSON（剔除 Key）。
- 六個學習 App 進度可用共用格式（learnbridge-progress v1.0）匯入／匯出，先預覽後確認、星星永不減少；未有自動同步 API。
- 真 AI 連線需用家自己嘅本地服務或 Key，未驗證所有供應商 CORS／額度。

## 文件

- `docs/product-comparison.md` — 產品比較、定位、缺口與優化排期
- `docs/platform-and-privacy.md` — 平台建議（只上 GitHub＋Pages）、變現與私隱
- `docs/user-guide.md` — 三語使用指南
- `docs/progress-format.md` — 六 App 共用進度格式（連 JSON Schema 同 `samples/` 範例）
- `tests/test_app.py` — 自動測試（`python3 tests/test_app.py`）

## 版本

v1.1.0（2026-12-19）：六 App 共用進度匯入格式＋多班管理（切換／新增／改名／封存／刪除、學期）；v1.0.0 首版試點。

---

# LearnBridge Hub (English summary)

A local-first dashboard for SEN / children's learning centres: assign homework across six
learning apps, view class progress without ranking, and generate gentle parent weekly reports.
Zero collection, never any ads, pseudonyms only, trilingual (Traditional / Simplified Chinese,
English), simple + advanced modes, optional bring-your-own AI agents (free/local first, keys
stay on device, anonymous aggregate preview before sending). First open needs network; core
features then work offline (PWA).

# 学伴桥（简体摘要）

SEN／儿童学习机构后台：老师派功课、全班进度、家长周报，配合六个学习 App。本机优先、
零收集、永不卖广告、只用化名、不排名不扣星；繁／简／英三语，一般／进阶双模式；
AI 分析只在家长／老师区，免费与本地优先，Key 只存装置。首次开启需要网络，之后可离线。

## 授權

MIT License 開源，冇廣告版、免費、任何人都可以用。見 [LICENSE](LICENSE)。
