ENTRIES = [
    {
        "id": "class",
        "title": "类与对象",
        "subtitle": "class Dog: ...",
        "category": "面向对象",
        "kind": "结构",
        "level": "基础",
        "summary": "类描述一类对象的属性和行为，对象是类的实例。",
        "syntax": "class 类名:\n    def __init__(self, ...):\n        ...",
        "description": [
            "class 定义一个类。类里可以放属性（数据）和方法（函数）。创建对象时，Python 会调用 __init__ 初始化实例。",
            "实例方法的第一个参数是 self，指向当前对象。通过 self 可以访问和修改实例属性。",
        ],
        "code": """\
class Dog:
    species = "Canis familiaris"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} 汪汪叫"

dog = Dog("旺财", 3)
print(dog.name)
print(dog.bark())
print(dog.species)
""",
        "output": """\
旺财
旺财 汪汪叫
Canis familiaris
""",
        "notes": [
            "类名使用 PascalCase，例如 BankAccount。",
            "species 是类属性，被所有实例共享；name 和 age 是实例属性，各自独立。",
        ],
        "tags": ["class", "类", "对象", "self", "属性", "方法"],
        "aliases": ["class", "object", "面向对象", "OOP"],
        "related": ["init", "inheritance", "dataclass"],
    },
    {
        "id": "init",
        "title": "__init__ 构造方法",
        "subtitle": "def __init__(self, ...):",
        "category": "面向对象",
        "kind": "函数",
        "level": "基础",
        "summary": "创建对象时自动调用，用来初始化实例属性。",
        "syntax": "def __init__(self, 参数):\n    self.属性 = 值",
        "description": [
            "__init__ 在实例创建后自动执行，负责把对象初始化到可用状态。它不应该返回任何值，返回值必须是 None。",
            "初始化参数可以带默认值，也可以在方法里校验，不合法时抛出异常。",
        ],
        "code": """\
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("金额必须大于 0")
        self.balance += amount
        return self.balance

account = BankAccount("Ada", 100)
print(account.deposit(50))
print(account.balance)
""",
        "output": """\
150
150
""",
        "notes": [
            "不要写 return 值；__init__ 的返回值会被 Python 忽略或报错。",
            "简单数据类可以用 @dataclass 自动生成 __init__、__repr__ 和 __eq__。",
        ],
        "tags": ["__init__", "构造方法", "初始化", "self"],
        "aliases": ["constructor", "构造函数", "初始化"],
        "related": ["class", "raise", "dataclass"],
    },
    {
        "id": "inheritance",
        "title": "继承",
        "subtitle": "class Child(Parent):",
        "category": "面向对象",
        "kind": "结构",
        "level": "基础",
        "summary": "子类复用父类的属性和方法，并可以重写或扩展。",
        "syntax": "class 子类(父类):\n    ...",
        "description": [
            "子类在类名后的括号里写父类，就继承了父类的属性和方法。子类可以重写同名方法，也可以用 super() 调用父类实现。",
            "继承表达“is-a”关系。若两个对象只是组合使用，优先用组合而不是继承。",
        ],
        "code": """\
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return f"{self.name}: 汪汪"

class Cat(Animal):
    def speak(self):
        return f"{self.name}: 喵喵"

for animal in [Dog("旺财"), Cat("咪咪")]:
    print(animal.speak())
""",
        "output": """\
旺财: 汪汪
咪咪: 喵喵
""",
        "notes": [
            "重写 __init__ 时，通常要先调用 super().__init__(...)。",
            "多层继承会增加复杂度，能用组合解决时不要滥用继承。",
        ],
        "tags": ["继承", "inheritance", "super", "多态"],
        "aliases": ["inherit", "父类", "子类", "多态"],
        "related": ["class", "init", "isinstance"],
    },
    {
        "id": "dataclass",
        "title": "dataclass",
        "subtitle": "@dataclass",
        "category": "面向对象",
        "kind": "示例",
        "level": "进阶",
        "summary": "自动生成 __init__、__repr__、__eq__ 的数据类。",
        "syntax": "@dataclass\nclass Data:\n    字段: 类型",
        "description": [
            "@dataclass 适合主要用来保存数据的类。它会根据字段注解自动生成初始化方法、可读的打印形式和相等比较。",
            "可变默认值必须使用 field(default_factory=...)，否则所有实例会共享同一个列表或字典。",
        ],
        "code": """\
from dataclasses import dataclass, field

@dataclass
class Task:
    title: str
    done: bool = False
    tags: list[str] = field(default_factory=list)

    def finish(self):
        self.done = True

task = Task("写周报")
task.tags.append("工作")
task.finish()
print(task)
""",
        "output": """\
Task(title='写周报', done=True, tags=['工作'])
""",
        "notes": [
            "可变默认值不能直接写 tags: list[str] = []，要用 field(default_factory=list)。",
            "frozen=True 可以创建不可变数据类，slots=True 可以减少内存占用。",
        ],
        "tags": ["dataclass", "数据类", "field", "Python 3.7"],
        "aliases": ["data class", "数据类"],
        "related": ["class", "init", "type-hints"],
    },
    {
        "id": "dunder",
        "title": "魔术方法",
        "subtitle": "__str__ · __len__ · __getitem__",
        "category": "面向对象",
        "kind": "结构",
        "level": "进阶",
        "summary": "用双下划线方法让自定义对象支持内置操作。",
        "syntax": "def __len__(self):\n    ...",
        "description": [
            "魔术方法（dunder methods）以双下划线开头和结尾，Python 在特定操作时会自动调用它们。例如 len(obj) 会调用 __len__，obj[key] 会调用 __getitem__。",
            "实现这些方法可以让自定义对象像内置容器一样工作，但不要为了炫技而实现不需要的协议。",
        ],
        "code": """\
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, index):
        return self.songs[index]

    def __str__(self):
        return f"Playlist({len(self)} 首)"

playlist = Playlist(["A", "B", "C"])
print(len(playlist))
print(playlist[1])
print(playlist)
""",
        "output": """\
3
B
Playlist(3 首)
""",
        "notes": [
            "__repr__ 面向开发者调试，__str__ 面向用户展示；只实现一个时通常优先 __repr__。",
            "__getitem__ 让对象可索引，也常常让 for 循环变得可用。",
        ],
        "tags": ["魔术方法", "dunder", "__str__", "__len__", "__getitem__"],
        "aliases": ["magic methods", "双下划线方法", "特殊方法"],
        "related": ["class", "init", "len"],
    },
]
