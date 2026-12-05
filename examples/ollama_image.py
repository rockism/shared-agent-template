import argparse
import base64
import json
import struct
import zlib
from pathlib import Path
from urllib.request import Request, urlopen


def png_chunk(kind, data):
    checksum = zlib.crc32(kind + data)
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", checksum)


parser = argparse.ArgumentParser(description="使用自製測試圖與虛構專案文件測試本機 Ollama。")
parser.add_argument("model", choices=("gemma4:12b", "gemma4:26b"))
parser.add_argument("--workspace", type=Path, default=Path(__file__).resolve().parent / "workspace",
                    help="含有 knowledge/project.md 的工作區，預設使用範本的虛構資料。")
args = parser.parse_args()

width, height = 120, 120
red = bytes((255, 0, 0))
blue = bytes((0, 0, 255))
row = bytes((0,)) + red * (width // 2) + blue * (width // 2)
header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
test_image = (
    bytes((137, 80, 78, 71, 13, 10, 26, 10))
    + png_chunk(b"IHDR", header)
    + png_chunk(b"IDAT", zlib.compress(row * height))
    + png_chunk(b"IEND", b"")
)

project = (args.workspace / "knowledge/project.md").read_text(encoding="utf-8")
question = "圖片左半和右半各是什麼顏色？依共用文件，專案名稱和狀態為何？"
request = Request(
    "http://127.0.0.1:11434/api/chat",
    data=json.dumps({
        "model": args.model,
        "stream": False,
        "messages": [
            {"role": "system", "content": "請用繁體中文回答。"},
            {"role": "user", "content": f"共用文件：\n{project}\n\n問題：{question}",
             "images": [base64.b64encode(test_image).decode("ascii")]},
        ],
    }).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
with urlopen(request, timeout=180) as response:
    print(json.load(response)["message"]["content"])
