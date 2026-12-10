ENTRIES = [
    {
        "id": "variables",
        "title": "变量与赋值",
        "subtitle": "name = value",
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "变量只是名字到对象的引用，不需要提前声明类型。",
        "syntax": "变量名 = 值",
        "description": [
            "Python 是动态类型语言：赋值时才创建变量，变量的类型由它指向的对象决定。同一个变量名可以重新绑定到不同类型的对象。",
            "赋值不会复制对象。两个变量可能指向同一个可变对象，修改其中一个会影响另一个。",
        ],
        "code": """\
name = "Ada"
age = 36
score = 9.5

# 同时赋值
width, height = 3, 4

# 交换两个变量
width, height = height, width

print(name, age, score)
print(width, height)
""",
        "output": """\
Ada 36 9.5
4 3
""",
        "notes": [
            "变量名区分大小写，不能以数字开头，推荐使用 snake_case。",
            "b = a 只复制引用；需要独立副本时，列表用 a.copy()，嵌套结构用 copy.deepcopy()。",
        ],
        "tags": ["变量", "赋值", "动态类型", "交换"],
        "aliases": ["variable", "assignment"],
        "related": ["data-types", "unpacking"],
    },
    {
        "id": "data-types",
        "title": "基本数据类型",
        "subtitle": "int · float · str · bool · None",
        "category": "基础语法",
        "kind": "结构",
        "level": "基础",
        "summary": "Python 最常用的五种基础值类型：整数、浮点数、字符串、布尔值和空值。",
        "syntax": "type(value)",
        "description": [
            "整数 int、浮点数 float、字符串 str、布尔值 bool 和空值 None 是日常代码中最常见的基础类型。type() 可以查看对象的类型。",
            "列表、元组、字典、集合属于容器类型，会在“数据结构”分类中单独介绍。",
        ],
        "code": """\
values = [42, 3.14, "Python", True, None]

for value in values:
    print(value, type(value).__name__)
""",
        "output": """\
42 int
3.14 float
Python str
True bool
None NoneType
""",
        "notes": [
            "bool 是 int 的子类，True == 1、False == 0，但不要依赖这一点做数值运算。",
            "浮点数存在精度误差，金额计算建议使用 decimal.Decimal。",
        ],
        "tags": ["int", "float", "str", "bool", "None", "type"],
        "aliases": ["data types", "数据类型", "类型"],
        "related": ["variables", "type-conversion", "truthiness"],
    },
    {
        "id": "f-string",
        "title": "f-string 格式化",
        "subtitle": 'f"Hello, {name}!"',
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "在字符串前加 f，把变量和表达式直接嵌进字符串。",
        "syntax": 'f"文本 {表达式}"',
        "description": [
            "f-string 是 Python 3.6+ 推荐的字符串格式化方式。花括号里可以放变量、运算、函数调用，甚至格式说明符。",
            "格式说明符写在冒号后面，例如 :.2f 保留两位小数，:, 添加千位分隔符，!r 使用 repr。",
        ],
        "code": """\
name = "Ada"
score = 92.456

print(f"Hello, {name}!")
print(f"得分：{score:.1f}")
print(f"大数字：{1234567:,}")
print(f"表达式：{2 + 3 = }")
""",
        "output": """\
Hello, Ada!
得分：92.5
大数字：1,234,567
表达式：2 + 3 = 5
""",
        "notes": [
            "需要输出字面量花括号时写成 {{ 和 }}。",
            "f-string 在运行时求值，不要用它拼接不可信内容来构造代码或 SQL。",
        ],
        "tags": ["字符串", "格式化", "f-string", "format"],
        "aliases": ["f string", "格式化字符串", "字符串插值"],
        "related": ["string", "print"],
    },
    {
        "id": "operators",
        "title": "常用运算符",
        "subtitle": "+ - * / // % **",
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "算术、比较、逻辑和成员运算符，是写表达式的基础。",
        "syntax": "a + b · a // b · a ** b · a in b",
        "description": [
            "/ 总是得到浮点数，// 是向下取整的整除，% 取余，** 是幂运算。比较运算返回 bool。",
            "and、or、not 是逻辑运算符，并且具有短路行为；in 用来判断成员是否存在。",
        ],
        "code": """\
a, b = 7, 2

print(a + b, a - b, a * b)
print(a / b)   # 3.5
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 49

print(1 < a < 10)
print("Py" in "Python")
""",
        "output": """\
9 5 14
3.5
3
1
49
True
True
""",
        "notes": [
            "== 比较值，is 比较是否是同一个对象；判断 None 用 is None。",
            "链式比较 1 < a < 10 等价于 1 < a and a < 10。",
        ],
        "tags": ["运算符", "算术", "比较", "逻辑", "in"],
        "aliases": ["operators", "arithmetic", "逻辑运算"],
        "related": ["truthiness", "none"],
    },
    {
        "id": "comments",
        "title": "注释与文档字符串",
        "subtitle": "# 注释 / \"\"\"文档字符串\"\"\"",
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "用注释解释为什么，用文档字符串说明函数和模块怎么用。",
        "syntax": "# 注释内容\n\"\"\"文档字符串\"\"\"",
        "description": [
            "# 后面的内容会被解释器忽略，适合写行内说明。函数、类、模块开头的三引号字符串会成为 docstring，可以通过 help() 查看。",
            "好的注释解释“为什么”，而不是重复代码已经说清楚的“做了什么”。",
        ],
        "code": '''\
def average(numbers):
    """返回一组数字的平均值。"""
    return sum(numbers) / len(numbers)

# 这里的空列表需要单独处理
print(average([80, 90, 100]))
help(average)
''',
        "output": """\
90.0
Help on function average in module __main__:

average(numbers)
    返回一组数字的平均值。
""",
        "notes": [
            "三引号字符串只有放在函数、类或模块的第一条语句时才是 docstring。",
            "行内注释与代码至少空两格；块注释的 # 后留一个空格。",
        ],
        "tags": ["注释", "docstring", "文档", "help"],
        "aliases": ["comment", "docstring", "文档字符串"],
        "related": ["def"],
    },
    {
        "id": "type-conversion",
        "title": "类型转换",
        "subtitle": "int() · float() · str() · list()",
        "category": "基础语法",
        "kind": "函数",
        "level": "基础",
        "summary": "用构造函数在基础类型之间转换，转换失败会抛出异常。",
        "syntax": "int(value) · float(value) · str(value)",
        "description": [
            "int()、float()、str()、bool()、list() 等既是类型也是转换函数。字符串转数字时，内容必须合法，否则会抛出 ValueError。",
            "bool() 会把空字符串、0、空容器和 None 转为 False，其余大多数对象为 True。",
        ],
        "code": """\
print(int("42"))
print(float("3.14"))
print(str(2026))
print(list("abc"))
print(bool(""), bool("0"))

try:
    int("hello")
except ValueError as error:
    print("转换失败:", error)
""",
        "output": """\
42
3.14
2026
['a', 'b', 'c']
False True
转换失败: invalid literal for int() with base 10: 'hello'
""",
        "notes": [
            "转整数不会四舍五入，int(3.9) 得到 3。",
            "解析用户输入时先用 try/except 捕获 ValueError，不要假设输入一定合法。",
        ],
        "tags": ["类型转换", "int", "float", "str", "bool"],
        "aliases": ["type conversion", "cast", "转换"],
        "related": ["data-types", "try-except", "print"],
    },
    {
        "id": "truthiness",
        "title": "真值判断",
        "subtitle": "if value:",
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "空值、零和空容器在条件判断中视为 False。",
        "syntax": "if value:\n    ...",
        "description": [
            "Python 不要求条件必须是 bool：if、while、and 等会自动调用对象的真值。空字符串、空列表、空字典、0、None 都是假值。",
            "因此判断容器是否为空可以直接写 if items:，比 if len(items) > 0: 更 Pythonic。",
        ],
        "code": """\
values = ["", [], {}, 0, None, "Python", [1]]

for value in values:
    if value:
        print(repr(value), "-> True")
    else:
        print(repr(value), "-> False")
""",
        "output": """\
'' -> False
[] -> False
{} -> False
0 -> False
None -> False
'Python' -> True
[1] -> True
""",
        "notes": [
            "判断 None 时用 is None，不要用 if not value，因为 0 和空字符串也会被当成假值。",
            "自定义类可以实现 __bool__ 或 __len__ 来控制真值。",
        ],
        "tags": ["真值", "bool", "if", "空值"],
        "aliases": ["truthy", "falsy", "布尔判断"],
        "related": ["if-else", "none", "data-types"],
    },
    {
        "id": "none",
        "title": "None 与 is",
        "subtitle": "value is None",
        "category": "基础语法",
        "kind": "语法",
        "level": "基础",
        "summary": "None 表示“没有值”，判断时使用 is None。",
        "syntax": "value is None",
        "description": [
            "None 是一个单例对象，通常表示缺失、未初始化或函数没有返回值。不要用 == None，应使用 is None。",
            "is 比较对象身份，== 比较值。对 None 来说两者结果通常一样，但 is None 更明确、更快，也不会被自定义的 __eq__ 干扰。",
        ],
        "code": """\
result = None

if result is None:
    print("还没有结果")

def greet(name=None):
    if name is None:
        name = "陌生人"
    return f"你好，{name}"

print(greet())
print(greet("Ada"))
""",
        "output": """\
还没有结果
你好，陌生人
你好，Ada
""",
        "notes": [
            "函数没有显式 return 时，返回值就是 None。",
            "不要把 None 和空字符串、0 混为一谈，它们代表不同的状态。",
        ],
        "tags": ["None", "is", "空值", "默认参数"],
        "aliases": ["null", "none", "is none"],
        "related": ["default-args", "truthiness", "return"],
    },
]
