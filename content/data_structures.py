ENTRIES = [
    {
        "id": "list",
        "title": "列表 list",
        "subtitle": "[1, 2, 3]",
        "category": "数据结构",
        "kind": "结构",
        "level": "基础",
        "summary": "有序、可变、可重复的容器，适合按位置保存一组元素。",
        "syntax": "items = [value1, value2, value3]",
        "description": [
            "列表用方括号创建，元素之间有顺序，可以通过从 0 开始的索引访问。列表是可变对象，可以追加、删除和修改元素。",
            "负数索引从末尾开始计数，-1 表示最后一个元素。切片可以一次取出多个元素。",
        ],
        "code": """\
fruits = ["apple", "banana", "cherry"]

print(fruits[0])
print(fruits[-1])
print(fruits[1:3])

fruits.append("orange")
fruits[0] = "pear"
print(fruits)
print(len(fruits))
""",
        "output": """\
apple
cherry
['banana', 'cherry']
['pear', 'banana', 'cherry', 'orange']
4
""",
        "notes": [
            "索引从 0 开始，越界会抛出 IndexError。",
            "列表是可变对象，b = a 会让两个变量指向同一个列表；需要副本时用 a.copy() 或 list(a)。",
        ],
        "tags": ["list", "列表", "容器", "索引"],
        "aliases": ["list", "数组", "array"],
        "related": ["list-methods", "slicing", "list-comprehension"],
    },
    {
        "id": "tuple",
        "title": "元组 tuple",
        "subtitle": "(1, 2, 3)",
        "category": "数据结构",
        "kind": "结构",
        "level": "基础",
        "summary": "有序、不可变的容器，适合表示固定结构的数据。",
        "syntax": "point = (x, y)",
        "description": [
            "元组和列表很像，但创建后不能修改。它适合表示不会变的记录，例如坐标、RGB 颜色或数据库中的一行。",
            "元组可以解包成多个变量，也可以作为字典的键，前提是元组中的每个元素都可哈希。",
        ],
        "code": """\
point = (3, 5)
x, y = point

print(point[0])
print(x, y)
print(point + (7,))
print(len(point))

single = (42,)
print(type(single).__name__, single)
""",
        "output": """\
3
3 5
(3, 5, 7)
2
tuple (42,)
""",
        "notes": [
            "单元素元组必须带逗号：(42,) 是元组，(42) 只是整数。",
            "元组不可变指的是不能替换元素；如果元素本身是列表，列表内容仍然可以修改。",
        ],
        "tags": ["tuple", "元组", "不可变", "解包"],
        "aliases": ["tuple", "固定列表"],
        "related": ["unpacking", "dict", "list"],
    },
    {
        "id": "dict",
        "title": "字典 dict",
        "subtitle": '{"name": "Ada", "age": 36}',
        "category": "数据结构",
        "kind": "结构",
        "level": "基础",
        "summary": "键值对集合，通过键快速查找值。",
        "syntax": 'data = {"key": value}',
        "description": [
            "字典保存键到值的映射，键必须唯一且可哈希，通常使用字符串或数字。Python 3.7+ 会保持键的插入顺序。",
            "用 data[key] 读取不存在的键会抛出 KeyError；不确定键是否存在时，使用 get() 并提供默认值。",
        ],
        "code": """\
user = {"name": "Ada", "age": 36}

print(user["name"])
print(user.get("email"))
print(user.get("email", "未填写"))

user["city"] = "London"
print(user)

for key, value in user.items():
    print(key, "=", value)
""",
        "output": """\
Ada
None
未填写
{'name': 'Ada', 'age': 36, 'city': 'London'}
name = Ada
age = 36
city = London
""",
        "notes": [
            "键必须可哈希；列表不能作为键，元组可以（元素也必须可哈希）。",
            "字典是可变对象，in 判断的是键，不是值。",
        ],
        "tags": ["dict", "字典", "键值对", "映射"],
        "aliases": ["dictionary", "map", "哈希表"],
        "related": ["dict-methods", "dict-comprehension", "set"],
    },
    {
        "id": "set",
        "title": "集合 set",
        "subtitle": "{1, 2, 3}",
        "category": "数据结构",
        "kind": "结构",
        "level": "基础",
        "summary": "无序、不重复的容器，适合去重和集合运算。",
        "syntax": "items = {1, 2, 3}",
        "description": [
            "集合会自动去除重复元素，成员判断通常比列表更快。它支持并集、交集、差集等数学运算。",
            "集合是无序的，不能通过索引访问。元素必须是可哈希的，因此列表不能直接放进集合。",
        ],
        "code": """\
numbers = [1, 2, 2, 3, 4, 4]
unique = set(numbers)

print(sorted(unique))
print(len(unique))

a = {1, 2, 3}
b = {3, 4}

print(sorted(a | b))  # 并集
print(sorted(a & b))  # 交集
print(sorted(a - b))  # 差集
""",
        "output": """\
[1, 2, 3, 4]
4
[1, 2, 3, 4]
[3]
[1, 2]
""",
        "notes": [
            "空集合必须写成 set()，{} 创建的是空字典。",
            "集合适合去重和成员判断，但不要依赖它的遍历顺序。",
        ],
        "tags": ["set", "集合", "去重", "交集", "并集"],
        "aliases": ["set", "哈希集合"],
        "related": ["list", "dict", "truthiness"],
    },
    {
        "id": "string",
        "title": "字符串常用操作",
        "subtitle": "strip · split · join · replace",
        "category": "数据结构",
        "kind": "结构",
        "level": "基础",
        "summary": "字符串不可变，常用方法都会返回新字符串。",
        "syntax": 'text.strip() · text.split(",") · "-".join(items)',
        "description": [
            "字符串是不可变序列，支持索引、切片和大量方法。调用 strip()、replace() 等方法不会修改原字符串，而是返回新字符串。",
            "split() 按分隔符切分成列表，join() 则把字符串列表连接起来。处理文件或用户输入时，strip() 常用于去掉首尾空白。",
        ],
        "code": """\
text = "  Python is fun  "

print(text.strip())
print(text.strip().lower())
print("a,b,c".split(","))
print("-".join(["2026", "11", "26"]))
print("hello".replace("l", "L"))
print("Python".startswith("Py"))
""",
        "output": """\
Python is fun
python is fun
['a', 'b', 'c']
2026-11-26
heLLo
True
""",
        "notes": [
            "字符串不可变，每次“修改”都会创建新对象。",
            "多行字符串用三引号；原始字符串 r\"\\n\" 不会把反斜杠转义。",
        ],
        "tags": ["字符串", "str", "split", "join", "strip", "replace"],
        "aliases": ["string", "文本", "str"],
        "related": ["f-string", "slicing", "type-conversion"],
    },
    {
        "id": "slicing",
        "title": "切片",
        "subtitle": "seq[start:stop:step]",
        "category": "数据结构",
        "kind": "语法",
        "level": "基础",
        "summary": "用切片从序列中取子序列，范围是左闭右开。",
        "syntax": "seq[start:stop:step]",
        "description": [
            "切片适用于列表、字符串、元组等序列。start 包含，stop 不包含，step 是步长。省略 start 表示从头开始，省略 stop 表示到末尾。",
            "切片会创建新的浅拷贝，不会修改原序列。步长为负数时可以从后往前取。",
        ],
        "code": """\
numbers = [0, 1, 2, 3, 4, 5]

print(numbers[1:4])
print(numbers[:3])
print(numbers[3:])
print(numbers[::2])
print(numbers[::-1])

text = "Python"
print(text[1:4])
""",
        "output": """\
[1, 2, 3]
[0, 1, 2]
[3, 4, 5]
[0, 2, 4]
[5, 4, 3, 2, 1, 0]
yth
""",
        "notes": [
            "切片越界不会报错，只会返回能取到的部分。",
            "切片是浅拷贝；嵌套列表中的子列表仍然与原列表共享。",
        ],
        "tags": ["切片", "slice", "索引", "序列"],
        "aliases": ["slice", "slicing", "子序列"],
        "related": ["list", "tuple", "string"],
    },
    {
        "id": "list-methods",
        "title": "列表常用方法",
        "subtitle": "append · extend · insert · remove · pop · sort",
        "category": "数据结构",
        "kind": "函数",
        "level": "基础",
        "summary": "掌握增删改查和排序，就能完成大多数列表操作。",
        "syntax": "items.append(value) · items.pop(index)",
        "description": [
            "append() 追加一个元素，extend() 展开另一个可迭代对象，insert() 在指定位置插入。remove() 按值删除，pop() 按索引删除并返回该元素。",
            "sort() 原地排序并返回 None；sorted() 返回新列表。需要保留原顺序时使用 sorted()。",
        ],
        "code": """\
items = ["b", "a"]
items.append("c")
items.extend(["d", "e"])
items.insert(0, "z")
items.remove("b")
last = items.pop()
items.sort()

print(items)
print(last)
""",
        "output": """\
['a', 'c', 'd', 'z']
e
""",
        "notes": [
            "append 和 extend 的区别：前者加一个元素，后者展开一个可迭代对象。",
            "remove 找不到值会抛出 ValueError；pop 索引越界会抛出 IndexError。",
        ],
        "tags": ["list", "append", "extend", "pop", "sort", "列表方法"],
        "aliases": ["list methods", "列表操作"],
        "related": ["list", "sorted", "list-comprehension"],
    },
    {
        "id": "dict-methods",
        "title": "字典常用方法",
        "subtitle": "get · keys · values · items · update",
        "category": "数据结构",
        "kind": "函数",
        "level": "基础",
        "summary": "安全取值、遍历和更新字典的常用方法。",
        "syntax": "data.get(key, default) · data.items()",
        "description": [
            "get() 在键不存在时返回 None 或指定的默认值，不会抛出 KeyError。keys()、values()、items() 返回可迭代的视图对象，适合遍历。",
            "update() 批量更新键值，pop() 删除并返回指定键的值。",
        ],
        "code": """\
user = {"name": "Ada", "age": 36}

print(user.get("name"))
print(user.get("email", "未填写"))
print(list(user.keys()))
print(list(user.values()))
print(list(user.items()))

user.update({"age": 37, "city": "London"})
print(user)
print(user.pop("city"))
""",
        "output": """\
Ada
未填写
['name', 'age']
['Ada', 36]
[('name', 'Ada'), ('age', 36)]
{'name': 'Ada', 'age': 37, 'city': 'London'}
London
""",
        "notes": [
            "data[key] 在键不存在时抛出 KeyError；不确定时用 get。",
            "遍历字典时不要同时增删键，需要修改时先遍历 list(data.items()) 的副本。",
        ],
        "tags": ["dict", "get", "items", "update", "字典方法"],
        "aliases": ["dict methods", "字典操作"],
        "related": ["dict", "for-loop", "dict-comprehension"],
    },
    {
        "id": "list-comprehension",
        "title": "列表推导式",
        "subtitle": "[表达式 for 项 in 可迭代对象 if 条件]",
        "category": "数据结构",
        "kind": "示例",
        "level": "基础",
        "summary": "用一行代码生成列表，替代简单的 for + append。",
        "syntax": "[表达式 for 项 in 可迭代对象 if 条件]",
        "description": [
            "列表推导式会遍历可迭代对象，对每个元素计算表达式，把结果收集成一个新列表。加上 if 子句可以只保留满足条件的元素。",
            "多层 for 的顺序与嵌套循环一致，先写外层循环，再写内层循环。",
        ],
        "code": """\
numbers = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in numbers]
even_squares = [n * n for n in numbers if n % 2 == 0]

print(squares)
print(even_squares)

matrix = [[1, 2], [3, 4]]
flat = [n for row in matrix for n in row]
print(flat)
""",
        "output": """\
[1, 4, 9, 16, 25, 36]
[4, 16, 36]
[1, 2, 3, 4]
""",
        "notes": [
            "推导式适合“转换 + 筛选”的简单场景；逻辑复杂时优先用普通 for 循环。",
            "数据量特别大时，生成器表达式 (n * n for n in numbers) 更省内存。",
        ],
        "tags": ["list", "comprehension", "推导式", "一行代码"],
        "aliases": ["list comprehension", "列表生成式"],
        "related": ["for-loop", "dict-comprehension", "generator"],
    },
    {
        "id": "dict-comprehension",
        "title": "字典推导式",
        "subtitle": "{键: 值 for 项 in 可迭代对象}",
        "category": "数据结构",
        "kind": "示例",
        "level": "基础",
        "summary": "从可迭代对象直接构造字典，并可同时筛选。",
        "syntax": "{键表达式: 值表达式 for 项 in 可迭代对象 if 条件}",
        "description": [
            "字典推导式用花括号和冒号构造键值对。它适合把列表转换成字典，或对已有字典的键值做变换。",
            "如果多个项生成同一个键，后面的值会覆盖前面的值。",
        ],
        "code": """\
words = ["apple", "banana", "cherry"]
lengths = {word: len(word) for word in words}
print(lengths)

scores = {"Ada": 92, "Bob": 58, "Cara": 76}
passed = {name: score for name, score in scores.items() if score >= 60}
print(passed)

swapped = {score: name for name, score in scores.items()}
print(swapped)
""",
        "output": """\
{'apple': 5, 'banana': 6, 'cherry': 6}
{'Ada': 92, 'Cara': 76}
{92: 'Ada', 58: 'Bob', 76: 'Cara'}
""",
        "notes": [
            "键必须是可哈希的；列表和字典不能直接作为键。",
            "键重复时后写入的值覆盖先写入的值，必要时先聚合。",
        ],
        "tags": ["dict", "comprehension", "字典推导式"],
        "aliases": ["dict comprehension", "字典生成式"],
        "related": ["dict", "dict-methods", "list-comprehension"],
    },
    {
        "id": "unpacking",
        "title": "序列解包",
        "subtitle": "a, b = values / first, *rest = values",
        "category": "数据结构",
        "kind": "语法",
        "level": "基础",
        "summary": "把序列或字典中的元素一次赋给多个变量。",
        "syntax": "a, b = values · first, *rest = values · f(**data)",
        "description": [
            "等号左边的变量数量与右边元素数量一致时，Python 会自动解包。星号变量会收集剩余元素，得到列表。",
            "在函数调用中，* 可以展开位置参数，** 可以展开关键字参数。",
        ],
        "code": """\
point = (3, 5)
x, y = point
print(x, y)

first, *middle, last = [1, 2, 3, 4, 5]
print(first)
print(middle)
print(last)

def show(name, age):
    print(f"{name} is {age}")

person = {"name": "Ada", "age": 36}
show(**person)
""",
        "output": """\
3 5
1
[2, 3, 4]
5
Ada is 36
""",
        "notes": [
            "变量数量不匹配会抛出 ValueError，除非使用星号收集剩余元素。",
            "* 收集的结果总是列表，即使没有剩余元素也是 []。",
        ],
        "tags": ["解包", "unpacking", "星号", "参数展开"],
        "aliases": ["unpack", "解构", "星号表达式"],
        "related": ["tuple", "args-kwargs", "variables"],
    },
    {
        "id": "generator",
        "title": "生成器表达式",
        "subtitle": "(表达式 for 项 in 可迭代对象)",
        "category": "数据结构",
        "kind": "示例",
        "level": "进阶",
        "summary": "按需生成值，不一次性把所有结果放进内存。",
        "syntax": "(表达式 for 项 in 可迭代对象 if 条件)",
        "description": [
            "把列表推导式的方括号换成圆括号，就得到生成器表达式。它不会立刻计算所有结果，而是在迭代时逐个产生值。",
            "生成器只能遍历一次。适合处理大文件、大数据流，或把结果直接传给 sum()、max() 等函数。",
        ],
        "code": """\
squares = (n * n for n in range(1, 6))

print(next(squares))
print(next(squares))
print(list(squares))
print(sum(n * n for n in range(1, 6)))
""",
        "output": """\
1
4
[9, 16, 25]
55
""",
        "notes": [
            "生成器耗尽后不能重新开始，需要重新创建。",
            "需要反复访问或查看长度时，用 list() 转成列表。",
        ],
        "tags": ["generator", "生成器", "惰性求值", "内存"],
        "aliases": ["generator expression", "生成器"],
        "related": ["list-comprehension", "for-loop", "sum-min-max"],
    },
]
