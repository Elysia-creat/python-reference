ENTRIES = [
    {
        "id": "if-else",
        "title": "if / elif / else",
        "subtitle": "if condition: ... elif ... else: ...",
        "category": "控制流",
        "kind": "语法",
        "level": "基础",
        "summary": "根据条件选择执行不同的代码块。",
        "syntax": "if 条件:\n    ...\nelif 另一个条件:\n    ...\nelse:\n    ...",
        "description": [
            "if 后面的条件为真时执行对应代码块。否则依次检查 elif；全部不满足时执行 else。条件从上到下判断，命中一个分支后其余分支会被跳过。",
            "Python 用缩进表示代码块，通常使用 4 个空格。不要混用 Tab 和空格。",
        ],
        "code": """\
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "D"

print(grade)
""",
        "output": "B\n",
        "notes": [
            "条件后面的冒号不能省略，代码块必须统一缩进。",
            "不要写 if value == True:，直接写 if value: 即可。",
        ],
        "tags": ["if", "elif", "else", "条件", "分支"],
        "aliases": ["条件判断", "分支", "if else"],
        "related": ["truthiness", "ternary", "match-case"],
    },
    {
        "id": "for-loop",
        "title": "for 循环",
        "subtitle": "for 项 in 可迭代对象:",
        "category": "控制流",
        "kind": "语法",
        "level": "基础",
        "summary": "遍历列表、字符串、字典、range 等可迭代对象。",
        "syntax": "for 项 in 可迭代对象:\n    ...",
        "description": [
            "Python 的 for 是 foreach 风格：直接取出可迭代对象中的元素，而不是像 C 那样维护计数器。",
            "需要索引时使用 enumerate()；需要同时遍历多个序列时使用 zip()。",
        ],
        "code": """\
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

for char in "Py":
    print(char)
""",
        "output": """\
apple
banana
cherry
1 apple
2 banana
3 cherry
P
y
""",
        "notes": [
            "遍历列表时不要同时增删元素，需要修改时遍历 list(items) 的副本。",
            "只需要循环固定次数时，用 for _ in range(n)。",
        ],
        "tags": ["for", "循环", "遍历", "enumerate"],
        "aliases": ["for loop", "foreach", "循环"],
        "related": ["range", "enumerate", "while-loop", "list-comprehension"],
    },
    {
        "id": "while-loop",
        "title": "while 循环",
        "subtitle": "while condition: ...",
        "category": "控制流",
        "kind": "语法",
        "level": "基础",
        "summary": "条件为真时反复执行代码块，适合次数不确定的循环。",
        "syntax": "while 条件:\n    ...",
        "description": [
            "while 在每次迭代前检查条件，为真就继续执行。条件一开始就是假时，循环体一次也不会执行。",
            "使用 while 时要确保循环条件最终会变为假，否则会形成死循环。",
        ],
        "code": """\
count = 3

while count > 0:
    print(count)
    count -= 1

print("发射！")
""",
        "output": """\
3
2
1
发射！
""",
        "notes": [
            "忘记更新条件变量是常见的死循环原因。",
            "读取直到满足某个条件时，while True + break 也很常用。",
        ],
        "tags": ["while", "循环", "死循环"],
        "aliases": ["while loop", "条件循环"],
        "related": ["for-loop", "break-continue"],
    },
    {
        "id": "break-continue",
        "title": "break 与 continue",
        "subtitle": "提前结束循环 / 跳过本次迭代",
        "category": "控制流",
        "kind": "语法",
        "level": "基础",
        "summary": "break 立即退出循环，continue 直接进入下一次迭代。",
        "syntax": "break · continue",
        "description": [
            "break 会终止当前所在的最近一层循环，continue 会跳过本次循环剩余的语句，直接开始下一次判断。",
            "在嵌套循环中，break 只退出内层循环；需要退出多层时可以使用标志变量、函数 return 或异常。",
        ],
        "code": """\
for number in range(1, 8):
    if number == 3:
        continue
    if number == 6:
        break
    print(number)
""",
        "output": """\
1
2
4
5
""",
        "notes": [
            "break 和 continue 只影响当前这一层循环。",
            "滥用 break 会降低可读性；能用一个清晰条件表达时优先用条件。",
        ],
        "tags": ["break", "continue", "循环控制"],
        "aliases": ["跳出循环", "跳过", "break continue"],
        "related": ["for-loop", "while-loop"],
    },
    {
        "id": "ternary",
        "title": "条件表达式",
        "subtitle": "a if condition else b",
        "category": "控制流",
        "kind": "语法",
        "level": "基础",
        "summary": "在一行内根据条件选择两个值之一。",
        "syntax": "结果1 if 条件 else 结果2",
        "description": [
            "条件表达式（也常叫三元表达式）会先计算条件，为真返回前面的值，否则返回后面的值。",
            "它适合简单的二选一。分支逻辑复杂时，普通 if/else 更清楚。",
        ],
        "code": """\
age = 20

status = "成年" if age >= 18 else "未成年"
print(status)

scores = [58, 92, 77]
labels = ["通过" if s >= 60 else "不及格" for s in scores]
print(labels)
""",
        "output": """\
成年
['不及格', '通过', '通过']
""",
        "notes": [
            "条件表达式必须有 if 和 else 两部分，不能只写一半。",
            "嵌套条件表达式可读性差，超过一层就改用 if/elif/else。",
        ],
        "tags": ["三元表达式", "条件表达式", "ternary"],
        "aliases": ["ternary", "三元运算", "条件运算"],
        "related": ["if-else", "list-comprehension"],
    },
    {
        "id": "match-case",
        "title": "match / case 模式匹配",
        "subtitle": "match value: case pattern:",
        "category": "控制流",
        "kind": "语法",
        "level": "进阶",
        "summary": "Python 3.10+ 的结构化模式匹配，按值的形状分支。",
        "syntax": "match 值:\n    case 模式:\n        ...\n    case _:\n        ...",
        "description": [
            "match 会依次尝试 case 中的模式。模式可以匹配字面量、序列、字典结构，也可以绑定变量。下划线 _ 是通配模式，匹配任何值。",
            "它比简单 switch 更强大，适合处理命令、消息或树形结构；普通范围判断仍然用 if/elif 更直接。",
        ],
        "code": """\
def describe(command):
    match command.split():
        case ["go", direction]:
            return f"向 {direction} 前进"
        case ["look"]:
            return "观察四周"
        case ["pick", *items]:
            return f"拾取: {', '.join(items)}"
        case _:
            return "无法理解"

print(describe("go north"))
print(describe("look"))
print(describe("pick apple book"))
print(describe("dance"))
""",
        "output": """\
向 north 前进
观察四周
拾取: apple, book
无法理解
""",
        "notes": [
            "match/case 需要 Python 3.10 或更高版本。",
            "case 中的变量名会捕获值，不要把变量名误写成想要比较的常量。",
        ],
        "tags": ["match", "case", "模式匹配", "Python 3.10"],
        "aliases": ["pattern matching", "模式匹配", "switch"],
        "related": ["if-else", "unpacking"],
    },
]
