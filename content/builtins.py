ENTRIES = [
    {
        "id": "print",
        "title": "print() / input()",
        "subtitle": "输出到控制台 / 读取一行输入",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "最基础的程序输入输出方式，适合脚本和命令行工具。",
        "syntax": 'print(*objects, sep=" ", end="\\n") · input(prompt)',
        "description": [
            "print() 把值转换成文本输出到控制台，可以用 sep 指定分隔符、end 指定结尾。input() 显示提示并读取一行，返回值永远是字符串。",
            "从 input() 拿到数字后，需要用 int() 或 float() 转换；转换前最好校验输入。",
        ],
        "code": """\
print("Hello")
print("a", "b", sep="-")
print("没有换行", end=" ")
print("继续")

name = input("请输入名字：")
print("你好，", name)
""",
        "output": """\
Hello
a-b
没有换行 继续
请输入名字：Ada
你好， Ada
""",
        "notes": [
            "input() 的结果永远是 str，哪怕用户输入的是 42。",
            "print() 默认在末尾加换行；不需要换行时传 end=\"\"。",
        ],
        "tags": ["print", "input", "输出", "输入", "控制台"],
        "aliases": ["输出", "输入", "console"],
        "related": ["f-string", "type-conversion", "try-except"],
    },
    {
        "id": "len",
        "title": "len()",
        "subtitle": "返回长度或元素个数",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "获取字符串、列表、字典、集合等对象的长度。",
        "syntax": "len(obj)",
        "description": [
            "len() 返回对象的元素个数：字符串返回字符数，列表返回元素个数，字典返回键值对数量，集合返回不重复元素个数。",
            "对象需要实现 __len__ 方法。对内置容器来说，len() 通常是常数时间。",
        ],
        "code": """\
print(len("Python"))
print(len([1, 2, 3]))
print(len({"a": 1, "b": 2}))
print(len({1, 2, 2}))
""",
        "output": """\
6
3
2
2
""",
        "notes": [
            "len() 返回整数，不适用于没有长度的对象，例如整数和生成器。",
            "判断容器是否为空时，直接写 if items: 比 if len(items) == 0: 更简洁。",
        ],
        "tags": ["len", "长度", "内置函数"],
        "aliases": ["length", "长度"],
        "related": ["list", "string", "dunder"],
    },
    {
        "id": "sum-min-max",
        "title": "sum / min / max",
        "subtitle": "求和、最小值、最大值",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "对一组值求和，或按指定规则找最小值和最大值。",
        "syntax": "sum(iterable, start=0) · min(iterable, key=...) · max(iterable, key=...)",
        "description": [
            "sum() 对数字序列求和，可以指定起始值。min() 和 max() 返回序列中的最小值和最大值。",
            "它们都接受 key 参数，用函数计算比较依据。例如按字符串长度找最短单词。",
        ],
        "code": """\
numbers = [4, 1, 9, 3]

print(sum(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers, start=10))

words = ["apple", "fig", "banana"]
print(min(words, key=len))
print(max(words, key=len))
""",
        "output": """\
17
1
9
27
fig
banana
""",
        "notes": [
            "sum() 不能直接拼接字符串，字符串连接用 \"\".join(items)。",
            "对空序列调用 min() / max() 会抛出 ValueError，可以提供 default 参数。",
        ],
        "tags": ["sum", "min", "max", "求和", "最值"],
        "aliases": ["sum", "min", "max", "求和"],
        "related": ["sorted", "list", "for-loop"],
    },
    {
        "id": "sorted",
        "title": "sorted()",
        "subtitle": "返回排序后的新列表",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "对任意可迭代对象排序，支持 key 和 reverse。",
        "syntax": "sorted(iterable, key=None, reverse=False)",
        "description": [
            "sorted() 返回一个新列表，不修改原对象。列表自己的 sort() 方法则会原地排序。",
            "key 接收一个函数，用它的返回值作为排序依据。排序是稳定的：相同 key 的元素保持原相对顺序。",
        ],
        "code": """\
numbers = [3, 1, 4, 1, 5]
print(sorted(numbers))
print(sorted(numbers, reverse=True))
print(numbers)

people = [{"name": "Ada", "age": 36}, {"name": "Bob", "age": 28}]
by_age = sorted(people, key=lambda person: person["age"])
print([person["name"] for person in by_age])
""",
        "output": """\
[1, 1, 3, 4, 5]
[5, 4, 3, 1, 1]
[3, 1, 4, 1, 5]
['Bob', 'Ada']
""",
        "notes": [
            "sorted() 不修改原列表；需要原地排序时用 numbers.sort()。",
            "不同类型混在一起排序可能抛出 TypeError，先用 key 转成统一类型。",
        ],
        "tags": ["sorted", "排序", "key", "reverse"],
        "aliases": ["sort", "排序"],
        "related": ["list-methods", "lambda", "sum-min-max"],
    },
    {
        "id": "enumerate",
        "title": "enumerate()",
        "subtitle": "同时获得索引和元素",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "遍历序列时同时拿到位置索引和元素，避免 range(len())。",
        "syntax": "enumerate(iterable, start=0)",
        "description": [
            "enumerate() 返回一个迭代器，每次产生 (索引, 元素) 元组。默认索引从 0 开始，可以用 start 调整。",
            "它比 for i in range(len(items)) 更清晰，也更适合任意可迭代对象。",
        ],
        "code": """\
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")
""",
        "output": """\
0 apple
1 banana
2 cherry
1. apple
2. banana
3. cherry
""",
        "notes": [
            "需要列表形式时写 list(enumerate(fruits))。",
            "start 只影响编号，不改变遍历顺序或跳过元素。",
        ],
        "tags": ["enumerate", "索引", "遍历", "for"],
        "aliases": ["枚举", "索引遍历"],
        "related": ["for-loop", "zip", "range"],
    },
    {
        "id": "zip",
        "title": "zip()",
        "subtitle": "并行遍历多个序列",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "把多个可迭代对象的元素按位置配对。",
        "syntax": "zip(iterable1, iterable2, ...)",
        "description": [
            "zip() 每次从每个序列各取一个元素，组成元组。最短的序列耗尽时停止。",
            "它适合同时遍历姓名和分数、键和值等成对数据。Python 3.10+ 可以加 strict=True，长度不一致时直接报错。",
        ],
        "code": """\
names = ["Ada", "Bob", "Cara"]
scores = [92, 58, 76]

for name, score in zip(names, scores):
    print(name, score)

print(list(zip(names, scores)))
""",
        "output": """\
Ada 92
Bob 58
Cara 76
[('Ada', 92), ('Bob', 58), ('Cara', 76)]
""",
        "notes": [
            "zip 默认按最短序列截断；不希望静默丢失数据时用 strict=True。",
            "dict(zip(keys, values)) 可以从两个序列快速构造字典。",
        ],
        "tags": ["zip", "配对", "并行遍历", "dict"],
        "aliases": ["压缩", "并行遍历"],
        "related": ["enumerate", "dict", "unpacking"],
    },
    {
        "id": "range",
        "title": "range()",
        "subtitle": "生成整数序列",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "生成左闭右开的整数序列，常用于固定次数循环。",
        "syntax": "range(stop) · range(start, stop) · range(start, stop, step)",
        "description": [
            "range() 产生从 start 开始、到 stop 之前结束的整数。只传一个参数时，默认从 0 开始。",
            "range 返回的是惰性序列对象，不会一次性生成所有数字；需要列表时用 list(range(...))。",
        ],
        "code": """\
print(list(range(5)))
print(list(range(2, 8)))
print(list(range(0, 10, 2)))
print(list(range(5, 0, -1)))
""",
        "output": """\
[0, 1, 2, 3, 4]
[2, 3, 4, 5, 6, 7]
[0, 2, 4, 6, 8]
[5, 4, 3, 2, 1]
""",
        "notes": [
            "stop 不包含在结果中，range(5) 产生 0 到 4。",
            "range 只接受整数参数，需要小数步长时用 numpy.arange 或自行计算。",
        ],
        "tags": ["range", "整数序列", "循环", "步长"],
        "aliases": ["区间", "序列"],
        "related": ["for-loop", "enumerate"],
    },
    {
        "id": "any-all",
        "title": "any() / all()",
        "subtitle": "是否存在真值 / 是否全部为真",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "对一组条件做“任意一个”或“全部”判断。",
        "syntax": "any(iterable) · all(iterable)",
        "description": [
            "any() 在任意一个元素为真时返回 True；all() 只有所有元素都为真时才返回 True。两者都会短路，找到结果就停止。",
            "它们常和生成器表达式一起使用，避免先构造完整列表。",
        ],
        "code": """\
numbers = [2, 4, 6, 8]
print(any(n > 5 for n in numbers))
print(all(n % 2 == 0 for n in numbers))

print(any([0, "", 3]))
print(all([1, "a", True]))
print(any([]), all([]))
""",
        "output": """\
True
True
True
True
False True
""",
        "notes": [
            "空序列的 any() 是 False，all() 是 True（没有反例）。",
            "any() / all() 接收的是可迭代对象，不要漏掉生成器表达式两边的括号。",
        ],
        "tags": ["any", "all", "布尔", "短路"],
        "aliases": ["任意", "全部"],
        "related": ["truthiness", "map-filter"],
    },
    {
        "id": "map-filter",
        "title": "map() / filter()",
        "subtitle": "映射与筛选",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "对每个元素应用函数，或只保留满足条件的元素。",
        "syntax": "map(function, iterable) · filter(function, iterable)",
        "description": [
            "map() 对每个元素调用函数并返回结果；filter() 只保留函数返回真值的元素。两者都返回惰性迭代器。",
            "很多场景下，列表推导式比 map/filter 更易读，尤其是同时需要转换和筛选时。",
        ],
        "code": """\
numbers = [1, 2, 3, 4, 5, 6]

squared = list(map(lambda n: n * n, numbers))
evens = list(filter(lambda n: n % 2 == 0, numbers))

print(squared)
print(evens)

print([n * n for n in numbers if n % 2 == 0])
""",
        "output": """\
[1, 4, 9, 16, 25, 36]
[2, 4, 6]
[4, 16, 36]
""",
        "notes": [
            "map/filter 返回迭代器，需要列表时用 list() 转换。",
            "需要多个输入序列时可以用 map(func, list1, list2)。",
        ],
        "tags": ["map", "filter", "映射", "筛选", "lambda"],
        "aliases": ["映射", "过滤"],
        "related": ["list-comprehension", "lambda", "any-all"],
    },
    {
        "id": "isinstance",
        "title": "isinstance()",
        "subtitle": "判断对象是否为指定类型",
        "category": "内置函数",
        "kind": "函数",
        "level": "基础",
        "summary": "检查对象是否属于某个类型，或类型元组中的任意一种。",
        "syntax": "isinstance(obj, type_or_tuple)",
        "description": [
            "isinstance() 会考虑继承关系：子类实例对父类也返回 True。第二个参数可以是类型元组，表示“任意一种”。",
            "与 type(obj) is SomeType 相比，isinstance() 更支持多态和子类。",
        ],
        "code": """\
print(isinstance(42, int))
print(isinstance(True, int))
print(isinstance("abc", (str, bytes)))
print(isinstance(3.14, (int, float)))

class Dog:
    pass

dog = Dog()
print(isinstance(dog, Dog))
""",
        "output": """\
True
True
True
True
True
""",
        "notes": [
            "bool 是 int 的子类，所以 isinstance(True, int) 为 True。",
            "需要精确类型而不是“是不是某种类型”时，才使用 type(obj) is SomeType。",
        ],
        "tags": ["isinstance", "类型判断", "继承", "type"],
        "aliases": ["type check", "类型检查"],
        "related": ["data-types", "class", "type-conversion"],
    },
]
