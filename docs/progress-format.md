# 六 App 共用進度匯入格式 LearnBridge Progress Format v1.0

六個學習 App（倉頡及速成小特工、小小歷史探索家、快樂小商場、聖經小精靈冒險島、
快樂時鐘樂園、奇幻數字探險樂園）匯出進度時用同一格式，學伴橋後台一鍵匯入。

## 單一紀錄

```json
{
  "format": "learnbridge-progress",
  "schemaVersion": "1.0",
  "app": "numbers",
  "exportedAt": "2026-12-19T10:00:00+08:00",
  "child": { "pseudonym": "星星01", "level": "P1" },
  "progress": {
    "mastery": 60,
    "stars": 15,
    "weekStars": 3,
    "minutes": 40,
    "lastPractice": "2026-12-19",
    "reviewDue": "2026-12-20"
  },
  "source": { "appName": "Magic Number Park", "appVersion": "2.0.0" }
}
```

- `app` 只可係：`cangjie`、`history`、`mall`、`bible`、`clock`、`numbers`。
- `child.pseudonym` 必填，只用化名／編號；**唔好**放全名、身份證、相片、聯絡資料、錄音或日記內容。
- `mastery` 0–100；`stars`／`weekStars`／`minutes` 為累積值，唔可以係負數。
- 日期用 `YYYY-MM-DD`。

## 批量

```json
{
  "format": "learnbridge-progress-batch",
  "schemaVersion": "1.0",
  "exportedAt": "2026-12-19T10:00:00+08:00",
  "records": [ { "format": "learnbridge-progress", "...": "同上" } ]
}
```

## 後台匯入規則（保護小朋友）

1. 先預覽、老師確認先套用；格式唔啱成批唔匯入。
2. 用化名對照現有班級；對照唔到預設跳過，老師勾選先自動加入。
3. 合併永不倒退：`mastery`、`stars`、`weekStars`、`minutes` 取較大值（星星只升不跌），
   `lastPractice` 取較新日期。
4. 未知欄位忽略，唔儲存；匯入唔會上傳任何資料。

JSON Schema 見 `docs/learnbridge-progress.schema.json`，範例見 `samples/`。
