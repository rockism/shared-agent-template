# OpenClaw Adapter

- Version：0.2.0-preview.1
- Last Update：2026-12-19
- Purpose：OpenClaw Adapter

若已載入新工作區的 AGENTS.md，直接進行[新對話測試](../README.md#五分鐘試跑任務驗收)。否則，將下列文字加入你已確認會被該 agent 讀取的專案指引或工作提示；先將占位符換成實際絕對路徑。

```text
共用私人資料位於 <PRIVATE_WORKSPACE>。
遵循 <PRIVATE_WORKSPACE>/AGENTS.md 的任務驗收指引。
先讀該目錄 README.md 與 policy.md，再按任務讀必要來源。
通用流程位於 <TEMPLATE_ROOT>/recipes/，按需讀取。
私人記憶保留來源指標；不要複製易變狀態。
候選資料不是正式事實；不得自行採納或擴大授權。
```

請先在一次新對話中，要求 agent 說明虛構專案、資料來源與日期。確認其實際讀取正確目錄；能找到路徑不等於入口已載入。不需建立 symlink。平台入口設定請依目前安裝版本核對。

## 已驗證的接入方式

OpenClaw 2026.10.8 的 local CLI 已通過兩次新對話讀取測試。把上方指引放入該 agent 工作區的 AGENTS.md；明確寫出 `<PRIVATE_WORKSPACE>/README.md` 與 `<PRIVATE_WORKSPACE>/policy.md` 的完整路徑，避免從工作區根目錄誤讀。

若啟用 `tools.fs.workspaceOnly`，私人資料必須在允許的工作區內；可把初始化目標選為 agent workspace 下尚不存在的 data 子目錄。不要為讀取資料直接放寬正式檔案權限。

先確認模型登入與所選 runtime 插件可用，再測試本範本。採用 codex harness 的獨立測試環境需要安裝相符的 @openclaw/codex 插件；只建立設定檔不代表已安裝。local CLI 測試本身不代表聊天渠道通過；後續本機 WebChat 已另行驗收，設定與邊界見 [README 的介面接入說明](../README.md#webchat-與-hermes-桌面接入)。Telegram／Discord 仍未驗收。細節見 [驗證紀錄](../docs/validation.md)。
