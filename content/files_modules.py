ENTRIES = [
    {
        "id": "open-file",
        "title": "with open 文件读写",
        "subtitle": "with open(path, mode, encoding=\"utf-8\") as f:",
        "category": "文件与模块",
        "kind": "示例",
        "level": "基础",
        "summary": "用 with 打开文件，离开代码块时自动关闭。",
        "syntax": 'with open("file.txt", "r", encoding="utf-8") as file:\n    ...',
        "description": [
            "open() 的第二个参数是模式：r 读取、w 覆盖写入、a 追加、x 仅在文件不存在时创建。处理文本时建议显式指定 encoding=\"utf-8\"。",
            "with 语句会在代码块结束时自动关闭文件，即使中途发生异常也不会泄漏文件句柄。",
        ],
        "code": r"""\
from pathlib import Path

path = Path("notes.txt")

with path.open("w", encoding="utf-8") as file:
    file.write("第一行\n")
    file.write("第二行\n")

with path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())
""",
        "output": """\
第一行
第二行
""",
        "notes": [
            "w 模式会清空原文件；需要保留原内容时用 a 追加。",
            "小文件可以直接用 Path.read_text() / Path.write_text()，更简洁。",
        ],
        "tags": ["文件", "open", "with", "encoding", "读写"],
        "aliases": ["file io", "文件读写", "open"],
        "related": ["pathlib", "json", "else-finally"],
    },
    {
        "id": "json",
        "title": "JSON 读写",
        "subtitle": "json.dumps / json.loads",
        "category": "文件与模块",
        "kind": "示例",
        "level": "基础",
        "summary": "用标准库 json 在 Python 对象和 JSON 文本之间转换。",
        "syntax": "json.dumps(obj) · json.loads(text)",
        "description": [
            "json.dumps() 把 Python 对象编码成 JSON 字符串，json.loads() 把 JSON 字符串解析回 Python 对象。带 s 的版本处理字符串，不带 s 的 dump/load 处理文件对象。",
            "JSON 的键必须是字符串，支持的对象是字典、列表、字符串、数字、布尔值和 null。",
        ],
        "code": """\
import json
from pathlib import Path

data = {"name": "Ada", "skills": ["Python", "SQL"], "active": True}
path = Path("user.json")

path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
loaded = json.loads(path.read_text(encoding="utf-8"))

print(loaded["name"])
print(loaded["skills"])
""",
        "output": """\
Ada
['Python', 'SQL']
""",
        "notes": [
            "ensure_ascii=False 可以让中文直接显示，而不是转成 \\uXXXX。",
            "JSON 没有元组和集合；元组会被编码成数组，集合会报 TypeError。",
        ],
        "tags": ["json", "序列化", "文件", "ensure_ascii"],
        "aliases": ["JSON", "dumps", "loads", "序列化"],
        "related": ["open-file", "pathlib", "dict"],
    },
    {
        "id": "pathlib",
        "title": "pathlib 路径操作",
        "subtitle": "from pathlib import Path",
        "category": "文件与模块",
        "kind": "示例",
        "level": "基础",
        "summary": "用面向对象的方式拼接、检查和操作文件路径。",
        "syntax": "Path(\"dir\") / \"file.txt\"",
        "description": [
            "Path 把路径封装成对象，用 / 运算符拼接子路径，跨平台且不需要手动处理斜杠。",
            "它提供 exists()、mkdir()、glob()、read_text()、write_text() 等常用方法，比传统的 os.path 字符串操作更直观。",
        ],
        "code": """\
from pathlib import Path

base = Path("data")
base.mkdir(exist_ok=True)

file = base / "demo.txt"
file.write_text("hello", encoding="utf-8")

print(file.exists())
print(file.suffix)
print(file.stem)
print(file.read_text(encoding="utf-8"))

for path in base.iterdir():
    print(path.name)
""",
        "output": """\
True
.txt
demo
hello
demo.txt
""",
        "notes": [
            "路径拼接优先用 /，不要用字符串加号。",
            "需要绝对路径时用 path.resolve()；遍历匹配文件用 base.glob(\"*.txt\")。",
        ],
        "tags": ["pathlib", "Path", "路径", "文件", "目录"],
        "aliases": ["path", "路径操作", "os.path"],
        "related": ["open-file", "json"],
    },
    {
        "id": "import",
        "title": "import 导入",
        "subtitle": "import module / from module import name",
        "category": "文件与模块",
        "kind": "语法",
        "level": "基础",
        "summary": "把标准库、第三方包或自己写的模块引入当前文件。",
        "syntax": "import 模块\nfrom 模块 import 名称\nimport 模块 as 别名",
        "description": [
            "import 会执行模块顶层代码，并把模块对象绑定到当前命名空间。from ... import ... 直接导入模块中的名称。",
            "标准库随 Python 一起安装，不需要 pip。第三方包需要用 pip 安装到当前虚拟环境。",
        ],
        "code": """\
import math
from datetime import date
from collections import Counter
import json as json_module

print(math.sqrt(16))
print(date(2026, 11, 26))
print(Counter("hello").most_common(2))
print(json_module.dumps({"ok": True}))
""",
        "output": """\
4.0
2026-11-26
[('l', 2), ('h', 1)]
{"ok": true}
""",
        "notes": [
            "避免 from module import *，它会让名字来源不清晰并可能覆盖现有变量。",
            "不要给自己的文件起名为 json.py、random.py 等标准库同名文件，否则会遮蔽标准库。",
        ],
        "tags": ["import", "模块", "标准库", "from", "as"],
        "aliases": ["module", "导入", "包"],
        "related": ["main-guard", "datetime"],
    },
    {
        "id": "main-guard",
        "title": "if __name__ == \"__main__\"",
        "subtitle": "脚本入口判断",
        "category": "文件与模块",
        "kind": "结构",
        "level": "基础",
        "summary": "让文件既能直接运行，也能被其他模块安全导入。",
        "syntax": 'if __name__ == "__main__":\n    main()',
        "description": [
            "直接运行文件时，Python 会把 __name__ 设为 \"__main__\"；被其他文件 import 时，__name__ 是模块名。",
            "把主逻辑放进 main()，再用这个判断调用，可以避免导入模块时意外执行程序。",
        ],
        "code": """\
def main():
    print("程序开始运行")

if __name__ == "__main__":
    main()
""",
        "output": """\
程序开始运行
""",
        "notes": [
            "这不是强制要求，但写可复用脚本时是很好的习惯。",
            "测试时可以 import 模块并调用其中的函数，而不会触发 main()。",
        ],
        "tags": ["__main__", "入口", "脚本", "模块"],
        "aliases": ["main guard", "脚本入口", "__name__"],
        "related": ["import", "def"],
    },
]
