# AI 自傳修飾小幫手

貼上一段自傳或申請動機、選擇語氣，系統請 Groq 改寫成更通順的版本，並給 3 條修改建議。

## 執行

1. `py -m pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `py app.py`（沒有 key：`py app.py --fake`）

## 測試

`py -m pytest -q`（不需要 key）

## 分工表

| 成員 | 姓名 | GitHub 帳號 |
|---|---|---|
| 成員 1（組長） | 黃建鴻 | Josh0814 |
| 成員 2 | 蕭安均 | Anjun1210 |
| 成員 3 | 賴期騰 | 0213Evan |
| 成員 4 | 朱晉呈 | JinC1102 |

## 系統架構

| 檔案 | 職責 |
|---|---|
| `app.py` | 應用程式進入點，負責介面呈現與使用者操作流程（支援 `--fake` 模式） |
| `service.py` | 核心業務邏輯，負責輸入驗證（字數檢查、空白檢查）、呼叫 AI 服務並組裝回傳結果 |
| `ai_client.py` | AI API 串接模組，負責組裝提示詞、呼叫 Groq API 與解析回覆內容 |
| `config.py` | 系統設定檔，集中管理可選語氣（`TONES`）與字數上下限（`MIN_CHARS`、`MAX_CHARS`） |
| `requirements.txt` | 專案相依套件清單 |
| `.env.example` | 環境變數範本（供本機複製為 `.env` 填入 Groq API key） |
| `tests/` | 單元測試與整合測試目錄（使用假 AI 進行驗證，不需 API key） |