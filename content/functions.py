ENTRIES = [
    {
        "id": "def",
        "title": "定义函数",
        "subtitle": "def name(parameters): ...",
        "category": "函数",
        "kind": "函数",
        "level": "基础",
        "summary": "把一段可复用的逻辑封装成有名字的函数。",
        "syntax": "def 函数名(参数):\n    ...\n    return 结果",
        "description": [
            "def 用来定义函数。函数名后面是参数列表，冒号后是缩进的函数体。调用函数时把实际参数传进去，函数执行完后可以返回值。",
            "函数让代码可以复用、测试和分层。一个函数最好只做一件事，名字用动词或动宾短语。",
        ],
        "code": """\
def greet(name):
    return f"Hello, {name}!"

message = greet("Ada")
print(message)
print(greet("Bob"))
""",
        "output": """\
Hello, Ada!
Hello, Bob!
""",
        "notes": [
            "函数名使用 snake_case，例如 calculate_total。",
            "函数必须先定义后调用；定义本身不会执行函数体。",
        ],
        "tags": ["def", "函数", "参数", "复用"],
        "aliases": ["function", "函数定义", "方法"],
        "related": ["return", "default-args", "comments"],
    },
    {
        "id": "return",
        "title": "返回值",
        "subtitle": "return value",
        "category": "函数",
        "kind": "语法",
        "level": "基础",
        "summary": "return 把结果交还给调用者，并立即结束函数。",
        "syntax": "return 值",
        "description": [
            "return 后面的表达式会作为函数调用的结果。执行到 return 时函数立即结束，后面的代码不会运行。",
            "函数没有显式 return，或只写了 return，返回值都是 None。返回多个值时，实际返回的是一个元组。",
        ],
        "code": """\
def divide(a, b):
    if b == 0:
        return None
    return a / b

print(divide(10, 2))
print(divide(10, 0))

def show():
    print("只打印，不返回值")

result = show()
print(result)
""",
        "output": """\
5.0
None
只打印，不返回值
None
""",
        "notes": [
            "return 会立刻结束函数，循环中的 return 也会直接跳出函数。",
            "返回多个值时写 return x, y，调用方可以用 x, y = func() 解包。",
        ],
        "tags": ["return", "返回值", "函数"],
        "aliases": ["return value", "返回"],
        "related": ["def", "none", "tuple"],
    },
    {
        "id": "default-args",
        "title": "默认参数",
        "subtitle": "def f(name, greeting=\"Hello\"):",
        "category": "函数",
        "kind": "函数",
        "level": "基础",
        "summary": "给参数提供默认值，调用时可以省略。",
        "syntax": "def f(参数=默认值): ...",
        "description": [
            "带默认值的参数在调用时可以不传。默认参数必须放在无默认值参数之后。",
            "默认值在函数定义时求值一次。使用列表、字典等可变对象作为默认值，会在多次调用间共享同一个对象，通常应改用 None。",
        ],
        "code": """\
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ada"))
print(greet("Ada", greeting="Hi"))

def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item("a"))
print(add_item("b"))
""",
        "output": """\
Hello, Ada!
Hi, Ada!
['a']
['b']
""",
        "notes": [
            "不要写 def add(item, items=[])，这个列表会在所有调用之间共享。",
            "用 None 作为默认值，再在函数内部创建新的可变对象，是更安全的写法。",
        ],
        "tags": ["默认参数", "default", "参数", "可变对象"],
        "aliases": ["default argument", "默认值"],
        "related": ["def", "none", "args-kwargs"],
    },
    {
        "id": "args-kwargs",
        "title": "*args 与 **kwargs",
        "subtitle": "def f(*args, **kwargs):",
        "category": "函数",
        "kind": "函数",
        "level": "基础",
        "summary": "接收任意数量的位置参数和关键字参数。",
        "syntax": "def f(*args, **kwargs): ...",
        "description": [
            "*args 把多余的位置参数收集成元组，**kwargs 把多余的关键字参数收集成字典。名字可以改，但星号数量不能变。",
            "在调用函数时，* 和 ** 也可以反过来展开序列和字典。",
        ],
        "code": """\
def show(*args, **kwargs):
    print("位置参数:", args)
    print("关键字参数:", kwargs)

show(1, 2, 3, name="Ada", age=36)

def add_all(*numbers):
    return sum(numbers)

print(add_all(1, 2, 3, 4))
""",
        "output": """\
位置参数: (1, 2, 3)
关键字参数: {'name': 'Ada', 'age': 36}
10
""",
        "notes": [
            "参数顺序通常是：普通参数、*args、关键字参数、**kwargs。",
            "接口设计不要滥用 *args 和 **kwargs，否则参数含义会变得不清晰。",
        ],
        "tags": ["args", "kwargs", "可变参数", "星号"],
        "aliases": ["varargs", "kwargs", "可变参数"],
        "related": ["unpacking", "default-args", "def"],
    },
    {
        "id": "lambda",
        "title": "lambda 匿名函数",
        "subtitle": "lambda x: x * 2",
        "category": "函数",
        "kind": "函数",
        "level": "基础",
        "summary": "用一行定义一个没有名字的小函数。",
        "syntax": "lambda 参数: 表达式",
        "description": [
            "lambda 只能包含一个表达式，表达式的结果就是返回值，不需要写 return。它通常作为 key、回调或短小的转换函数直接传给其他函数。",
            "复杂逻辑应该使用 def。把 lambda 赋值给变量也不符合 PEP 8 的风格，直接写 def 更清楚。",
        ],
        "code": """\
numbers = [3, 1, 2]

print(sorted(numbers, key=lambda n: -n))
print((lambda a, b: a + b)(2, 3))

pairs = [("b", 2), ("a", 1)]
pairs.sort(key=lambda pair: pair[0])
print(pairs)
""",
        "output": """\
[3, 2, 1]
5
[('a', 1), ('b', 2)]
""",
        "notes": [
            "lambda 的函数体只能是一个表达式，不能包含语句或代码块。",
            "需要复用、需要文档或逻辑复杂时，用 def 定义普通函数。",
        ],
        "tags": ["lambda", "匿名函数", "key", "回调"],
        "aliases": ["anonymous function", "匿名函数"],
        "related": ["def", "sorted", "map-filter"],
    },
    {
        "id": "scope",
        "title": "作用域",
        "subtitle": "local · enclosing · global · built-in",
        "category": "函数",
        "kind": "语法",
        "level": "进阶",
        "summary": "变量在哪里可见，由 LEGB 规则决定。",
        "syntax": "global 变量名 · nonlocal 变量名",
        "description": [
            "Python 查找变量时按 LEGB 顺序：Local（局部）、Enclosing（外层函数）、Global（模块全局）、Built-in（内置）。",
            "在函数内部给变量赋值会创建局部变量。要修改全局变量需声明 global；要修改外层函数变量需声明 nonlocal。",
        ],
        "code": """\
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)

def outer():
    value = 1

    def inner():
        nonlocal value
        value += 1
        return value

    return inner()

print(outer())
""",
        "output": """\
2
2
""",
        "notes": [
            "尽量少用 global，它会让数据流难以追踪；可以把状态封装进类或通过参数传递。",
            "nonlocal 只能用于嵌套函数，不能跨模块。",
        ],
        "tags": ["作用域", "global", "nonlocal", "LEGB"],
        "aliases": ["scope", "变量作用域", "全局变量"],
        "related": ["closure", "def"],
    },
    {
        "id": "closure",
        "title": "闭包",
        "subtitle": "内部函数记住外部函数的变量",
        "category": "函数",
        "kind": "示例",
        "level": "进阶",
        "summary": "返回的函数可以保留外层函数的状态。",
        "syntax": "def outer():\n    value = ...\n    def inner():\n        ...\n    return inner",
        "description": [
            "内部函数引用了外部函数的变量，并且外部函数返回了内部函数，就形成了闭包。即使外部函数已经执行结束，内部函数仍然可以访问那些变量。",
            "闭包常用于计数器、配置好的函数和装饰器。修改外层变量时需要 nonlocal。",
        ],
        "code": """\
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter

next_id = make_counter()
print(next_id())
print(next_id())
print(next_id())
""",
        "output": """\
1
2
3
""",
        "notes": [
            "每次调用 make_counter() 都会创建一份独立的状态。",
            "循环中创建闭包时注意延迟绑定问题，可以用默认参数捕获当前值。",
        ],
        "tags": ["闭包", "closure", "nonlocal", "状态"],
        "aliases": ["closure", "函数工厂"],
        "related": ["scope", "decorator", "def"],
    },
    {
        "id": "decorator",
        "title": "装饰器",
        "subtitle": "@decorator",
        "category": "函数",
        "kind": "示例",
        "level": "进阶",
        "summary": "在不修改原函数的情况下，为函数增加额外行为。",
        "syntax": "@decorator\ndef function():\n    ...",
        "description": [
            "装饰器本质上是一个接收函数并返回新函数的可调用对象。@decorator 只是把 func = decorator(func) 写得更简洁。",
            "常见用途包括日志、计时、缓存、权限检查和重试。使用 functools.wraps 可以保留原函数的名称和文档。",
        ],
        "code": """\
import functools

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"调用 {func.__name__}")
        return func(*args, **kwargs)

    return wrapper

@log_calls
def add(a, b):
    return a + b

print(add(2, 3))
""",
        "output": """\
调用 add
5
""",
        "notes": [
            "wrapper 必须把参数继续传给原函数，否则原函数收不到参数。",
            "带参数的装饰器需要再多一层函数，结构会变成 decorator(arg) -> decorator(func) -> wrapper。",
        ],
        "tags": ["装饰器", "decorator", "wraps", "闭包"],
        "aliases": ["decorator", "@", "函数包装"],
        "related": ["closure", "args-kwargs", "def"],
    },
    {
        "id": "recursion",
        "title": "递归",
        "subtitle": "函数调用自身",
        "category": "函数",
        "kind": "示例",
        "level": "进阶",
        "summary": "把大问题拆成同类型的更小问题，直到到达终止条件。",
        "syntax": "def f(n):\n    if 终止条件:\n        return ...\n    return f(更小的 n)",
        "description": [
            "递归函数必须有一个终止条件（base case），否则会无限调用自己，最终触发 RecursionError。",
            "递归适合处理树、嵌套结构和分治问题；线性重复计算通常用循环更简单、更省内存。",
        ],
        "code": """\
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

def walk(node):
    print(node["name"])
    for child in node.get("children", []):
        walk(child)

tree = {"name": "root", "children": [{"name": "a"}, {"name": "b"}]}
walk(tree)
""",
        "output": """\
120
root
a
b
""",
        "notes": [
            "Python 默认递归深度约 1000 层，深层递归可能触发 RecursionError。",
            "递归函数要先写终止条件，再写递归调用，避免遗漏边界。",
        ],
        "tags": ["递归", "recursion", "终止条件", "树"],
        "aliases": ["recursive", "递归函数"],
        "related": ["def", "return", "dict-methods"],
    },
    {
        "id": "type-hints",
        "title": "类型注解",
        "subtitle": "def f(name: str) -> str:",
        "category": "函数",
        "kind": "语法",
        "level": "基础",
        "summary": "给参数和返回值加类型提示，提高可读性并支持静态检查。",
        "syntax": "def f(name: str, age: int = 0) -> str: ...",
        "description": [
            "类型注解写在参数名后面和 -> 后面。Python 运行时不会强制检查类型，但编辑器、mypy、pyright 等工具可以据此发现错误。",
            "Python 3.9+ 可以直接写 list[int]、dict[str, int]；Python 3.10+ 可以用 str | None 表示可选类型。",
        ],
        "code": """\
def greet(name: str, times: int = 1) -> str:
    return f"Hello, {name}! " * times

print(greet("Ada", 2))

numbers: list[int] = [1, 2, 3]
scores: dict[str, int] = {"Ada": 92}
print(numbers, scores)
""",
        "output": """\
Hello, Ada! Hello, Ada! 
[1, 2, 3] {'Ada': 92}
""",
        "notes": [
            "类型注解不是运行时校验；需要校验用户输入时仍要写 if 或 try/except。",
            "复杂类型可以从 typing 导入 Optional、Iterable、Callable 等。",
        ],
        "tags": ["类型注解", "type hints", "mypy", "typing"],
        "aliases": ["type hints", "typing", "注解"],
        "related": ["def", "default-args"],
    },
]
