# 本機＋Google Drive 快速入門

- Version：1
- Last Update：2026-12-10
- Purpose：讓有 Drive 讀取權限的雲端助理查閱指定的 Markdown 副本。

## 先手動試一份

1. 複製[虛構摘要](../examples/google-drive/shared-summary.md)到本機獨立資料夾。在自己的 Google Drive 建立空的專用資料夾，將 shared-summary.md 以上傳檔案方式放入，保留原始 Markdown 格式。
2. 檢查資料夾與檔案的一般存取權皆為「受限制」。只將這一份檔案分享給助理實際連接的帳號，角色選「檢視者」。複製檔案連結。
3. 將以下文字加到助理的長期指令。使用 OpenAI Dots 時，可放在助理的行為自訂指令，有 AGENTS.md 的環境可加到既有指令末尾。將占位文字換成自己的檔案連結。

> 問到讀書會時，請用已連接的 Google Drive 開啟〈紙風車閱讀清單〉：〈貼上檔案連結〉。依當次檔案回答，附上版本與來源。若無法讀取，說明原因。只讀取已分享的文件。

開新對話，問「下次聚會的主題是什麼？請附版本與來源」。第一次應答「雨天的聲音」、demo-01，並指向剛才分享的檔案。

## 由 Mac 更新同一份副本

安裝 rclone，執行 rclone config，用自己的 Google 帳號建立有寫入權限的 Google Drive remote。以下假設名稱為 mydrive、目的資料夾為 SharedMemoryDemo。憑證保存在本機。請先確認該路徑只有一個同名資料夾。

從 repo 根目錄執行；把第一個參數換成保存分享摘要的本機資料夾。

```sh
./scripts/share_drive_summary.sh "$HOME/reading-demo" "mydrive:SharedMemoryDemo"
```

腳本只選取 shared-summary.md，寫入後重新下載並逐位元組比對。其他文件、備份與日誌留在本機。助理端只需檢視權；更新使用 Mac 自己的寫入帳號。若有重名檔案或下載比對失敗，先核對 remote、目標資料夾和原本分享的連結。

若希望自動執行，執行 crontab -e 並加入下列一行，將 PATH 與兩個絕對路徑換成自己的設定。用 command -v rclone 確認其所在目錄有列入 PATH。Mac 必須開機且使用者能讀取 rclone 設定。移除這一行即可停用。

```cron
*/5 * * * * PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin "/absolute/path/to/shared-agent-template/scripts/share_drive_summary.sh" "/absolute/path/to/reading-demo" "mydrive:SharedMemoryDemo"
```

## 用一次改版驗收

只修改本機摘要：將版號改成 demo-02，自選一個未曾告訴助理的新主題。執行同步後，以檢視者帳號打開第一次複製的連結，核對新內容和檢視權限。再開全新對話重問同一題，不給網址、主題或版號。新版號、新主題、原連結三項都相符，再加入自己的去識別資料。
