ENTRIES = [
    {
        "id": "datetime",
        "title": "datetime 日期与时间",
        "subtitle": "from datetime import datetime, timedelta",
        "category": "标准库",
        "kind": "示例",
        "level": "基础",
        "summary": "创建、格式化、解析和计算日期时间。",
        "syntax": "datetime.now() · strftime() · strptime() · timedelta()",
        "description": [
            "datetime 模块提供日期、时间、时间差等类型。datetime 对象同时包含日期和时间，date 只包含日期。",
            "strftime() 把日期格式化成字符串，strptime() 按格式解析字符串，timedelta 用于日期加减。",
        ],
        "code": """\
from datetime import datetime, timedelta

now = datetime(2026, 11, 26, 12, 30)
print(now)
print(now.strftime("%Y-%m-%d %H:%M"))

tomorrow = now + timedelta(days=1)
print(tomorrow.date())

parsed = datetime.strptime("2026-11-26", "%Y-%m-%d")
print(parsed.year, parsed.month, parsed.day)
""",
        "output": """\
2026-11-26 12:30:00
2026-11-26 12:30
2026-11-27
2026 11 26
""",
        "notes": [
            "不带时区的 datetime 是“naive”的；跨时区业务应使用带时区的 aware datetime。",
            "格式化用 strftime，解析用 strptime，两者的格式字符串方向相反。",
        ],
        "tags": ["datetime", "日期", "时间", "strftime", "timedelta"],
        "aliases": ["date", "time", "时间日期"],
        "related": ["import", "open-file", "json"],
    },
    {
        "id": "random",
        "title": "random 随机数",
        "subtitle": "import random",
        "category": "标准库",
        "kind": "示例",
        "level": "基础",
        "summary": "生成随机数、随机选择和打乱序列。",
        "syntax": "random.randint(a, b) · random.choice(seq) · random.shuffle(seq)",
        "description": [
            "random 模块用于模拟、游戏和抽样。randint(a, b) 包含两端，choice() 随机选一个元素，shuffle() 原地打乱列表。",
            "它使用伪随机算法，seed 相同则序列可复现；不适合生成密码、令牌等安全敏感数据。",
        ],
        "code": """\
import random

random.seed(42)

print(random.randint(1, 6))
print(random.choice(["rock", "paper", "scissors"]))

items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(items)
""",
        "output": """\
6
rock
[2, 4, 5, 3, 1]
""",
        "notes": [
            "安全场景（密码、验证码、令牌）应使用 secrets 模块，而不是 random。",
            "shuffle() 原地修改列表并返回 None；需要新列表时先复制。",
        ],
        "tags": ["random", "随机数", "choice", "shuffle", "seed"],
        "aliases": ["随机", "randint", "抽样"],
        "related": ["import", "list-methods"],
    },
    {
        "id": "counter",
        "title": "Counter 计数",
        "subtitle": "from collections import Counter",
        "category": "标准库",
        "kind": "示例",
        "level": "基础",
        "summary": "统计元素出现次数，并快速取出最高频项。",
        "syntax": "Counter(iterable) · counts.most_common(n)",
        "description": [
            "Counter 是 dict 的子类，把元素映射到出现次数。传入字符串、列表等可迭代对象即可完成计数。",
            "访问不存在的键返回 0，而不是抛出 KeyError；most_common(n) 返回出现次数最多的 n 项。",
        ],
        "code": """\
from collections import Counter

votes = ["python", "go", "python", "rust", "python", "go"]
counts = Counter(votes)

print(counts)
print(counts.most_common(2))
print(counts["python"])
print(counts["java"])
""",
        "output": """\
Counter({'python': 3, 'go': 2, 'rust': 1})
[('python', 3), ('go', 2)]
3
0
""",
        "notes": [
            "Counter 可以做加法、减法和交集，例如合并两个计数结果。",
            "统计大量数据时，Counter 比手写字典计数更简洁。",
        ],
        "tags": ["Counter", "计数", "collections", "most_common"],
        "aliases": ["计数", "词频", "collections"],
        "related": ["dict", "dict-methods", "import"],
    },
]
