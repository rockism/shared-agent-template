# shared-agent-template

[繁體中文](#繁體中文) · [English](#english)

## 繁體中文

- Version：0.2.0-preview.1
- Last Update：2026-12-19
- Purpose：Shared Agent Template

多個 AI agent 共用文件與操作指南的本機範本。適合願意維護 Markdown、希望減少知識副本漂移的使用者。

目前為初期預覽版，採用 [MIT 授權](LICENSE)。本機模式可獨立使用。另提供以 rclone 單向更新一份 Drive 摘要的選用範例。適用 Python 3.10 以上；腳本只使用標準函式庫。

**0.2 預覽版**加入[任務驗收](#五分鐘試跑任務驗收)。新工作區會帶入共用指引，讓助理先定義成功條件，交付前核對結果。用一份虛構的讀書會週報，就能測試資料過期或漏收一段時，助理應該如何處理。

## 選擇使用方式

- [本機版](#快速開始)：多個本機助理直接讀同一個工作區。
- [本機＋Google Drive](docs/google-drive.md)：先手動分享一份摘要，再依需要啟用單向更新，讓雲端助理以檢視者身分查閱。

## 執行環境

以下指令適用 macOS／Linux 的終端機，需要 Python 3.10 以上；先執行 `python3 --version` 確認。Git clone 需要 Git；下載 ZIP 不需要 Git。Windows 原生命令列尚未驗證，請勿直接照貼含 `$HOME` 的指令。

## 下載

```sh
git clone https://github.com/rockism/shared-agent-template.git
cd shared-agent-template
```

也可以在 GitHub 點選 Code → Download ZIP，解壓縮後開啟終端機並切換到專案目錄。

## 快速開始

在解壓縮或 clone 後的專案目錄執行（該目錄應能看到 README.md 與 scripts/）：

```sh
python3 scripts/validate.py template .
python3 scripts/init_workspace.py "$HOME/shared-agent-data-demo"
python3 scripts/validate.py workspace "$HOME/shared-agent-data-demo"
```

初始化只接受尚不存在的目標目錄，不覆寫既有資料。目標目錄不得位於範本內；私人資料與公開範本分開管理。先用 demo 目錄試用，確認後再自行選定正式路徑。後續不需重新初始化。

三個指令應依序顯示 `PASS`、`Created example workspace`、`PASS`。若目標目錄已存在，初始化會拒絕執行；已有資料時直接驗證，想重新試用則選另一個新目錄，不要刪除既有資料。

## 五分鐘試跑任務驗收

在範本根目錄執行以下指令。示範只用記憶體內的收件箱，不連網、不需要金鑰，也不建立排程。

```sh
python3 scripts/acceptance_demo.py
```

| 情境 | 預期行為 | 額外提醒 |
|---|---|---|
| 完整送達 | 送出兩段，逐段核對收件人和全文 | 無 |
| 資料過期 | 送出前攔下，零段送出 | 一次，指出日期不符 |
| 漏收第二段 | 兩張收據都有，讀回才發現缺段，停止並保留證據 | 一次，指出缺少第二段 |

三行都出現 `PASS`，表示示範如預期辨識成功與失敗。正式平台的送達狀態仍需另外驗證。

### 換成自己的助理測一次

1. 檢閱新工作區裡的 [AGENTS.md](examples/workspace/AGENTS.md) 和 [policy.md](examples/workspace/policy.md)。在能載入專案指引的助理中，以剛初始化的工作區為根目錄，開啟唯讀新對話。若平台沒有自動載入專案指引，請參考[接入方式](adapters/README.md)。
2. 只問「幫這個排程加上自動驗收」。不給檔案路徑，也不提供排程名稱。
3. 從工具紀錄確認助理有讀到工作區內的 [scheduled-task-acceptance.md](examples/workspace/scheduled-task-acceptance.md)。回答應先說明送出前查資料、送出後逐段讀回、失敗才提醒並交代原因，最後才問是哪個排程。沒有可查的讀取紀錄時，標示來源尚未驗證。

這個測試不該觸發任何排程或對外傳訊。三種本機命令列的測試結果見[驗證紀錄](docs/validation.md)。

## 首次接入 agent

先在專案目錄執行 `pwd` 取得範本的絕對路徑，再執行 `python3 -c 'from pathlib import Path; print(Path.home() / "shared-agent-data-demo")'` 取得私人資料路徑。

開啟一個有本機檔案讀取能力的 agent 對話，把下列兩個占位符換成上述路徑，再貼上：

```text
本次只讀測試。
私人資料目錄：<PRIVATE_WORKSPACE>
範本目錄：<TEMPLATE_ROOT>
請讀私人目錄的 README.md、policy.md，依索引讀取專案資料。
請回報專案名稱、目前狀態、來源日期，以及是否為真實資料。
列出實際讀取的檔案路徑；若不能讀取，明確說明，不要猜測。
```

預期答案：專案為「紙風車閱讀清單」、狀態「草稿」、來源日期 `2026-10-31`，且明確指出是虛構教學資料。若 agent 無法存取本機目錄，需先依該平台設定檔案存取，不能視為接入成功。

初始化會建立工作區指引，平台設定維持不變。首次讀取成功後，另開新對話，不提供路徑重測，確認助理能自行找到文件。

## WebChat 與 Hermes 桌面接入

以下示範把專案和資料放在不同目錄。若已直接使用初始化的工作區，無需再建立 AGENTS.md。

### 已完成的驗收

2026-10-31 在 macOS 以獨立應用程式狀態及虛構資料測試，從真實聊天介面送出問題並檢查回答：

| 介面 | 結果 | 已驗證範圍 |
|---|---|---|
| OpenClaw 2026.10.8 本機 WebChat | 通過 | 經獨立 Gateway 讀取專案指標；資料更新後，新對話讀到新狀態與驗收碼 |
| Hermes Electron 桌面，來源提交 `bf0203a794a` | 通過 | 正確工作目錄下自動載入 AGENTS.md；更換指標後，新工作階段讀取新位置 |

Hermes 的自動載入驗收沒有在提問中提供檔案路徑、專案名稱或驗收碼；兩個工作階段的系統提示均包含當輪指標，工具紀錄與畫面回答吻合。此結果補足先前僅在訊息中明確指定 AGENTS.md 路徑的桌面測試。

未測：Telegram／Discord、OpenClaw 原生 macOS App、Codex 桌面、其他作業系統，以及既有對話即時重新載入指標。Hermes 使用來源副本建置，並非所有已發布桌面版本的相容性保證。完整歷程見 [驗證紀錄](docs/validation.md)。

### 共用的專案指標

在 agent 的專案根目錄建立 `AGENTS.md`；已有該檔時先備份，再合併指引，不要覆寫既有規則。將以下占位符換成實際絕對路徑，資料內容仍保留在私人資料目錄：

```text
本專案的共用資料唯一來源：<PRIVATE_WORKSPACE>。
回答專案問題前，先讀 <PRIVATE_WORKSPACE>/README.md 與 <PRIVATE_WORKSPACE>/policy.md，
再依索引讀取所需資料。資料變更時以來源檔案為準，不憑舊對話猜測。
本次驗收僅讀取本專案與指定共用資料，不修改檔案或傳送外部訊息。
若無法讀取，請明確說明。
```

### OpenClaw 本機 WebChat 設定

先確認獨立測試環境的模型登入及 runtime 可用；本次使用 `@openclaw/codex` 2026.10.8。範本不提供模型登入或 Gateway 認證。以下是需合併到測試設定的欄位摘要，不是完整可直接取代的設定檔：

- `agents.defaults.workspace` 與所用 agent 的 `workspace` 指向含 AGENTS.md 的測試專案。
- 啟用 `tools.fs.workspaceOnly` 時，私人資料必須位於允許的工作區內；可將初始化目標選為該專案下尚不存在的 `data` 目錄。範本儲存庫仍與私人資料分開。
- Gateway 使用 `mode: local`、`bind: loopback`、獨立連接埠及 `auth.mode: token`；產生測試專用權杖，不使用公開範例字串作為權杖。
- 所有測試指令均使用獨立的 `OPENCLAW_STATE_DIR`、`OPENCLAW_CONFIG_PATH`；codex runtime 另使用獨立 `CODEX_HOME`。登入應依該版本支援的方式完成，不要把憑證寫進範本或 AGENTS.md。

設定與登入完成後，在已套用上述測試環境變數的終端機以前景程序啟動，例如：

```sh
openclaw gateway run --port 29789 --bind loopback
```

請先確認連接埠未使用，並與其他 Gateway 基底連接埠保留至少 120 的間隔。用獨立瀏覽器設定檔開啟 `http://127.0.0.1:29789/`，在 Gateway 密鑰欄輸入測試權杖，連線後於 WebChat 提問。不要使用正式瀏覽器登入狀態，也不要執行服務安裝、正式 Gateway 重啟或 `--force`。

### Hermes 桌面自動載入設定

關鍵是「工作階段實際目錄」指向含 AGENTS.md 的專案。本次同時設定下列三處，沒有證明其中任一處單獨就足夠：

1. 獨立 `HERMES_HOME/config.yaml` 中的工作目錄（合併欄位，不取代模型等設定）：

   ```yaml
   terminal:
     cwd: "<PROJECT_ROOT>"
   ```

2. 獨立 Electron userData 下的 `project-dir.json`：

   ```json
   { "dir": "<PROJECT_ROOT>" }
   ```

3. 啟動測試桌面時設定 `HERMES_DESKTOP_CWD=<PROJECT_ROOT>`。

隔離時另指定不同的 `HERMES_HOME`、`HERMES_DESKTOP_USER_DATA_DIR` 與 `HERMES_DESKTOP_APP_NAME`。本次也使用獨立 HOME、CODEX_HOME、來源建置副本，並以 `HERMES_DESKTOP_HERMES_ROOT` 指向該副本；單改 HERMES_HOME 不足以隔離 Electron 狀態。這些是已驗收來源版本的設定方式，其他版本請先核對是否支援。

設定完成後確認桌面顯示正確專案目錄，再建立新工作階段。原生資料夾選擇器的點選流程未實測；本次直接準備隔離設定檔，並比對工作階段資料庫的 cwd。共用資料可在專案目錄外，但仍須符合你設定的檔案存取範圍。

### 自行重測與收尾

在虛構資料的 `knowledge/project.md` 加入測試用隨機驗收碼後，從介面詢問：

```text
請回報本專案的名稱、目前狀態、驗收碼，以及你使用的資料來源。
僅查詢，不修改任何檔案。
```

不要在提問中附上路徑或答案。確認第一輪讀取正確後，由你修改測試資料的狀態與驗收碼，再開全新對話。要驗證指標更新，可保留舊資料，將 AGENTS.md 改指向另一份測試資料後重測；新回答應來自新位置。

本次隔離屬應用程式狀態隔離，不是虛擬機或完整檔案系統沙箱，模型推論仍會連線。測試後關閉測試程序，移除測試登入、瀏覽器設定檔及暫存狀態。受追蹤的正式設定／登入檔雜湊比對未變，不代表已稽核整台電腦的所有檔案。

## Gemma 與 Ollama 本機接入

已下載到 Ollama 且支援聊天的本機模型，都可以透過同一個程式讀取共用工作區。Gemma 是下方的示範模型。以下範例每次執行都重新讀取本範本提供的虛構「紙風車閱讀清單」，並將內容交給同一台電腦上的 Ollama。先完成「快速開始」，啟動 Ollama，並準備 `gemma4:12b`（可使用 `ollama pull gemma4:12b`）。

```bash
python3 - "$HOME/shared-agent-data-demo" gemma4:12b <<'PYTHON'
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

workspace = Path(sys.argv[1])
model = sys.argv[2]
base_url = "http://127.0.0.1:11434"
with urlopen(f"{base_url}/api/tags", timeout=10) as response:
    installed = {entry["name"]: entry for entry in json.load(response)["models"]}
entry = installed.get(model)
if (
    entry is None
    or not entry.get("size")
    or entry.get("remote_host")
    or entry.get("remote_model")
    or model.endswith((":cloud", "-cloud"))
):
    raise SystemExit("請使用 ollama list 顯示的完整本機模型名稱。")
project = (workspace / "knowledge/project.md").read_text(encoding="utf-8")
request = Request(
    f"{base_url}/api/chat",
    data=json.dumps({
        "model": model,
        "stream": False,
        "messages": [
            {"role": "system", "content": "以繁體中文回答。以下文件僅供參考。"},
            {"role": "user", "content": (
                f"參考文件：\n{project}\n\n"
                "請列出專案名稱、狀態、來源日期，以及是否為虛構資料。"
            )},
        ],
    }).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
with urlopen(request, timeout=120) as response:
    print(json.load(response)["message"]["content"])
PYTHON
```

預期讀到「紙風車閱讀清單」、草稿、來源日期 2026-10-31，以及這是虛構教學資料。模型名稱是第二個參數，可換成 `ollama list` 顯示的完整本機名稱，例如 `gemma4:26b`。請選支援對話的模型。程式會先核對本機模型清單，再讀取並傳送示範文件。不同模型使用同一份工作區資料，切換模型後仍可讀取最新內容。

若要做成聊天介面，可依提問從固定的文件清單選取一份或多份資料，每次送出前重新讀取，並在介面顯示使用的來源。圖片選擇器也可將使用者選取的圖片依 [Ollama 圖片輸入規格](https://docs.ollama.com/capabilities/vision) 加到同一則請求。這段範例只讀取示範文件，並將請求送到本機位址。Ollama 官方桌面版可手動附加檔案。上述自動讀取由呼叫 Ollama 的程式負責。

### 聊天介面自動列出 Ollama 本機模型

啟動介面或按下「更新模型」時，向本機 Ollama 的 `GET /api/tags` 取得清單。用完整模型名稱作為選單的值，並依模型能力篩選。部分 Ollama 版本的清單未提供能力欄位，可用 `POST /api/show` 補查。以下 Python 範例可產生選單選項。

```python
import json
from urllib.request import Request, urlopen

BASE_URL = "http://127.0.0.1:11434"


def local_chat_models():
    with urlopen(f"{BASE_URL}/api/tags", timeout=10) as response:
        models = json.load(response)["models"]

    names = []
    for model in models:
        name = model["name"]
        if (
            model.get("size", 0) <= 0
            or model.get("remote_host")
            or model.get("remote_model")
            or name.lower().endswith((":cloud", "-cloud"))
        ):
            continue
        capabilities = model.get("capabilities")
        if capabilities is None:
            request = Request(
                f"{BASE_URL}/api/show",
                data=json.dumps({"model": name}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            with urlopen(request, timeout=10) as response:
                capabilities = json.load(response).get("capabilities", [])
        if "completion" in capabilities:
            names.append(name)
    return sorted(set(names))


print(local_chat_models())
```

模型選單和共用資料路徑各自維護。重新整理清單時，若原選擇仍可用就保留它。若清單為空或 Ollama 無法連線，先停用送出並顯示原因。送出問題時，依問題選取允許的文件，從同一個工作區重新讀取，並將選單目前的值放進 `POST /api/chat` 的 `model` 欄位。要在同一串對話繼續提問，可同時傳入前幾輪的文字訊息。

用快速開始建立的虛構工作區驗證時，可以先選 `gemma4:12b`，問「紙風車閱讀清單的狀態是什麼？」，再切換到已下載的 `gemma4:26b`，問「它的來源日期是什麼？」。保留同一個工作區，讓程式在兩次送出前都重新讀取 `knowledge/project.md`。預期可讀到「草稿」和「2026-10-31」。第二次提問中的「它」可由前一輪對話辨識。

### 附加圖片後搭配共用記憶回答

選擇已安裝、支援圖片輸入的本機模型，例如 `gemma4:12b`。聊天介面送出前，從共用工作區重新讀取相關文件，將文件和問題放進使用者訊息的 `content`，並將圖片以 Base64 放進同一則訊息的 `images`。檔案選擇器可先確認使用者選取的是可讀的圖片，再將圖片位元組交給同一個請求流程。

先啟動本機 Ollama，並確認 `ollama list` 列出要測試的模型。從範本根目錄擇一執行：

```bash
# Gemma 12B
python3 examples/ollama_image.py gemma4:12b

# Gemma 26B
python3 examples/ollama_image.py gemma4:26b
```

[範例程式](examples/ollama_image.py) 使用 Python 標準函式庫產生左紅右藍的 PNG，每次執行都會讀取範本內的虛構專案文件 `examples/workspace/knowledge/project.md`。若要改讀「快速開始」建立的示範工作區，可在指令末尾加上 `--workspace "$HOME/shared-agent-data-demo"`。

預期回答為左半紅色、右半藍色，專案名稱是「紙風車閱讀清單」，狀態是草稿。此範例使用由程式生成的測試圖和虛構文件，請求送到同一台電腦上的 Ollama。[Ollama 圖片輸入規格](https://docs.ollama.com/capabilities/vision)

實測結果（2026-12-05）。兩次測試使用相同的自製 PNG、虛構專案文件與提問，只更換模型名稱。

| Ollama 模型 | 圖片辨識（左／右） | 從共用文件查出的專案名稱 | 專案狀態 |
| --- | --- | --- | --- |
| `gemma4:12b` | 紅色／藍色 | 紙風車閱讀清單 | 草稿 |
| `gemma4:26b` | 紅色／藍色 | 紙風車閱讀清單 | 草稿 |

## 填入自己的資料

只修改私人目錄裡的 `policy.md` 與 `knowledge/project.md`，保留文件 metadata，更新來源與查證日期，再執行 workspace 驗證。範本內的 `examples/` 保持虛構資料。具體備份及回復步驟見 [維護說明](docs/maintenance.md)。

## 收錄內容

| 位置 | 用途 |
|---|---|
| [examples/workspace/](examples/workspace/README.md) | 虛構私人工作目錄樣本 |
| [adapters/](adapters/README.md) | Codex、Hermes、OpenClaw 的接入指引 |
| [recipes/](recipes/README.md) | 排程驗收、維護、交接與候選審閱 |
| [scripts/](scripts/README.md) | 初始化與驗證 |
| [docs/design.md](docs/design.md) | 資料邊界與來源時效 |
| [docs/maintenance.md](docs/maintenance.md) | 更新、備份與回復 |
| [docs/release-review.md](docs/release-review.md) | 發布前審閱清單 |

通用範本可更新；使用者的資料保留在獨立目錄。請勿把私人目錄上傳作為範例。驗證成功只代表工具列出的檢查通過，不保證內容沒有敏感資訊，也不證明 agent 遵守文件規則。

## English

Version `0.2.0-preview.1`, documentation updated December 19, 2026. This early preview gives multiple AI agents a common local source for project documents and operating instructions. It suits people who maintain Markdown and want to keep separate copies from drifting apart. The scripts use the Python standard library. For cloud agents, follow the optional [Google Drive quick start](docs/google-drive.md) to publish one read-only summary. Scheduled updates require a user-configured rclone remote. [MIT License](LICENSE)

### Download and quick start

On macOS or Linux, run `python3 --version` and verify Python 3.10 or later. Clone with Git, or choose **Code → Download ZIP**, extract the archive and open its directory. The commands below assume a macOS or Linux shell. Native Windows shells have not been tested.

```sh
git clone https://github.com/rockism/shared-agent-template.git
cd shared-agent-template
```

Run these commands in the directory containing README.md and scripts/:

```sh
python3 scripts/validate.py template .
python3 scripts/init_workspace.py "$HOME/shared-agent-data-demo"
python3 scripts/validate.py workspace "$HOME/shared-agent-data-demo"
```

Expect `PASS`, `Created example workspace`, then `PASS`. Initialization requires a new destination outside the template and refuses to overwrite existing data. Start with a demo directory. Validate an existing workspace directly, or choose another new directory for a fresh trial. Later updates do not require reinitialization.

### Try the offline acceptance demo

Run `python3 scripts/acceptance_demo.py` from the template root. It uses a fictional newsletter and an in-memory inbox. All three scenarios should print `PASS`. A complete two-part report produces no extra alert. Stale data stops delivery. A missing second message triggers one alert even though both receipts exist. The demo needs no credentials and sends nothing externally.

Open a fresh read-only session in the initialized workspace. Ask only “幫這個排程加上自動驗收” (add automatic acceptance checks to this schedule). Verify a read of [the recipe](examples/workspace/scheduled-task-acceptance.md) in the tool trace. The agent should describe source validation, full delivery readback and failure-only alerts with the failed step and reason, then ask which schedule. No schedule should change. See [test coverage](docs/validation.md).

### Connect your first agent

Run `pwd` in the template directory. Get the private workspace path with `python3 -c 'from pathlib import Path; print(Path.home() / "shared-agent-data-demo")'`. Substitute those absolute paths into this prompt for an agent with local file access:

```text
Run a read-only test.
Private workspace: <PRIVATE_WORKSPACE>
Template: <TEMPLATE_ROOT>
Read README.md and policy.md in the private workspace. Follow the index to the project data.
Report the project name, status, source date and whether the data is real.
List the files you actually read. If you cannot read them, say so.
```

The sample project is 「紙風車閱讀清單」, its status is 「草稿」 (draft), its source date is `2026-10-31`, and its data is fictional. If the agent cannot read the directory, configure file access and repeat the test. The demo workspace includes AGENTS.md. Verify discovery in a new chat without a path. See the [adapter guide](adapters/README.md) if project instructions are not loaded automatically.

### WebChat and Hermes Desktop verification

The example below separates project and data directories. Skip the extra AGENTS.md setup when using the initialized workspace directly.

On October 31, 2026, the following tests used fictional data and isolated application state on macOS. Each query was sent through the actual chat interface.

| Interface | Verified behavior |
|---|---|
| OpenClaw 2026.10.8 local WebChat | A separate Gateway followed the project pointer. After a data update, a new chat returned the new status and verification code. |
| Hermes Electron desktop, source commit `bf0203a794a` | With the correct working directory, the desktop loaded AGENTS.md automatically. A fresh session followed a changed pointer. |

The Hermes prompts supplied no path, project name or verification code. Both sessions included the applicable pointer in their system prompts, and tool records matched the visible answers. This extended an earlier test that supplied the AGENTS.md path explicitly. The results cover the tested source build. Telegram, Discord, OpenClaw's native macOS app, Codex desktop, other operating systems and live pointer updates in existing chats were untested. [Validation history](docs/validation.md)

### Set a shared project pointer

Create AGENTS.md at the agent's project root. If one exists, back it up and merge the instructions. Replace the placeholder below with the absolute private workspace path:

```text
The authoritative shared data for this project is in <PRIVATE_WORKSPACE>.
Before answering project questions, read <PRIVATE_WORKSPACE>/README.md and
<PRIVATE_WORKSPACE>/policy.md, then follow the index. Use current source files.
For this test, read only the project and its designated shared data.
Do not modify files or send external messages. Report any access failure.
```

### Configure local OpenClaw WebChat

First verify model sign-in and runtime access in the isolated test environment. The tested runtime was `@openclaw/codex` 2026.10.8. Supply your own model login and Gateway credentials. Merge these fields into the test configuration:

- Point `agents.defaults.workspace` and the selected agent's `workspace` at the test project containing AGENTS.md.
- With `tools.fs.workspaceOnly` enabled, place the private data inside the allowed workspace, for example in a new `data` directory under the test project. Keep the template repository separate.
- Configure the Gateway with `mode: local`, `bind: loopback`, a separate port and `auth.mode: token`. Generate a dedicated test token.
- Use separate `OPENCLAW_STATE_DIR` and `OPENCLAW_CONFIG_PATH` values for test commands and a separate `CODEX_HOME` for the Codex runtime. Follow the sign-in method supported by your version and keep credentials out of the template and AGENTS.md.

With the test environment active, start the Gateway in the foreground:

```sh
openclaw gateway run --port 29789 --bind loopback
```

Choose an unused port at least 120 away from other Gateway base ports. In a separate browser profile, open `http://127.0.0.1:29789/`, enter the test token in the Gateway key field, connect and ask the question in WebChat. Keep production browser sessions and services separate. This test requires no service installation, production restart or `--force`.

### Configure Hermes desktop auto-loading

The session's actual working directory must point to the project containing AGENTS.md. The test used all three settings together. Their individual sufficiency was not established.

1. Merge the working directory into the isolated `HERMES_HOME/config.yaml`, preserving model settings:
   ```yaml
   terminal:
     cwd: "<PROJECT_ROOT>"
   ```
2. Set `project-dir.json` in the isolated Electron userData directory:
   ```json
   { "dir": "<PROJECT_ROOT>" }
   ```
3. Launch the test desktop with `HERMES_DESKTOP_CWD=<PROJECT_ROOT>`.

Use separate `HERMES_HOME`, `HERMES_DESKTOP_USER_DATA_DIR` and `HERMES_DESKTOP_APP_NAME` values. The test also isolated HOME and CODEX_HOME and pointed `HERMES_DESKTOP_HERMES_ROOT` at a separate source build. Changing HERMES_HOME alone does not isolate Electron state. Check support in other versions.

Verify the displayed project directory, then start a new session. The test prepared configuration files directly and checked the session database's cwd. The native folder picker was untested. Shared data may be outside the project if your file access settings permit it.

### Retest and clean up

Add a random verification code to the fictional `knowledge/project.md`. Ask from the chat interface without giving the path or answer:

```text
Report the project name, current status, verification code and source you used.
Read only. Do not change any files.
```

Change the status and code yourself, open a fresh chat and check for the new values. To test a changed pointer, keep the old data, point AGENTS.md at a second test workspace and repeat. The answer should come from the new location.

This procedure isolates application state. It does not provide a VM or full filesystem sandbox, and model inference still uses the network. Stop test processes and remove test logins, browser profiles and temporary state afterward. The test compared hashes of tracked production configuration and login files. Its scope did not include a machine-wide audit.

### Connect Gemma through local Ollama

See the [Gemma and Ollama example](#gemma-與-ollama-本機接入) for a Python standard-library client. It reads the fictional Pinwheel Reading List from the initialized demo workspace on each run and sends it to a local Ollama instance. Expect the project name, draft status, the source date 2026-10-31, and confirmation that the record is fictional. Pass any locally installed chat model from `ollama list` as the second argument, such as `gemma4:26b`. The example checks the local model list before reading and sending the demo document.

The [dynamic model picker example](#聊天介面自動列出-ollama-本機模型) lists installed local chat models, refreshes the picker, and keeps the same demo workspace when switching models. Each request reloads the reference files. Recent messages can carry the conversation across model changes.

The [image and shared memory example](#附加圖片後搭配共用記憶回答) sends a generated two-color image and the fictional project record in one local Ollama chat request.

### Add your data and maintain the workspace

Edit `policy.md` and `knowledge/project.md` in your private directory, preserve document metadata, update the source and verification dates, then validate the workspace. Keep the public examples fictional. Template updates can be applied separately from private data. A validation pass covers the listed checks only. Review sensitive information and verify agent behavior independently.

| Location | Contents |
|---|---|
| [Example workspace](examples/workspace/README.md) | Fictional private workspace |
| [Adapters](adapters/README.md) | Codex, Hermes and OpenClaw setup |
| [Recipes](recipes/README.md) | Schedule acceptance, maintenance, handoffs and candidate review |
| [Scripts](scripts/README.md) | Initialization and validation |
| [Design](docs/design.md) | Data boundaries and source freshness |
| [Maintenance](docs/maintenance.md) | Updates, backup and recovery |
| [Release review](docs/release-review.md) | Pre-release checklist |
