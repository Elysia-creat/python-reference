ENTRIES = [
    {
        "id": "try-except",
        "title": "try / except",
        "subtitle": "捕获并处理异常",
        "category": "异常处理",
        "kind": "语法",
        "level": "基础",
        "summary": "把可能出错的代码放进 try，用 except 处理指定异常。",
        "syntax": "try:\n    ...\nexcept 异常类型 as error:\n    ...",
        "description": [
            "try 中的代码抛出异常时，Python 会跳过剩余部分，寻找匹配的 except 分支。捕获后程序可以继续运行。",
            "尽量捕获具体的异常类型，例如 ValueError、FileNotFoundError。裸 except 会连 KeyboardInterrupt 之类的问题一起吞掉，难以排查。",
        ],
        "code": """\
try:
    number = int("abc")
except ValueError as error:
    print("转换失败:", error)

try:
    result = 10 / 0
except ZeroDivisionError:
    print("不能除以 0")
""",
        "output": """\
转换失败: invalid literal for int() with base 10: 'abc'
不能除以 0
""",
        "notes": [
            "捕获异常后要决定：恢复、重试、记录日志，还是重新抛出。不要静默 pass。",
            "多个 except 从上到下匹配，子类异常要放在父类异常前面。",
        ],
        "tags": ["try", "except", "异常", "ValueError"],
        "aliases": ["exception", "try except", "错误处理"],
        "related": ["type-conversion", "else-finally", "raise"],
    },
    {
        "id": "else-finally",
        "title": "else 与 finally",
        "subtitle": "try / except / else / finally",
        "category": "异常处理",
        "kind": "语法",
        "level": "基础",
        "summary": "else 只在没有异常时执行，finally 无论成败都会执行。",
        "syntax": "try:\n    ...\nexcept ...:\n    ...\nelse:\n    ...\nfinally:\n    ...",
        "description": [
            "else 放在所有 except 之后，只有 try 中没有异常时才执行，适合放“成功后的后续操作”。",
            "finally 无论是否发生异常都会执行，常用于释放资源、关闭连接或写日志。",
        ],
        "code": """\
def parse(text):
    try:
        number = int(text)
    except ValueError:
        print("输入不是整数")
    else:
        print("转换成功:", number)
    finally:
        print("解析结束")

parse("42")
parse("abc")
""",
        "output": """\
转换成功: 42
解析结束
输入不是整数
解析结束
""",
        "notes": [
            "不要在 finally 中写 return，它会覆盖 try 中的返回值，导致难以理解的行为。",
            "使用 with 语句管理文件、锁等资源，通常比手写 finally 更简洁。",
        ],
        "tags": ["else", "finally", "异常", "资源释放"],
        "aliases": ["try else finally", "finally"],
        "related": ["try-except", "open-file"],
    },
    {
        "id": "raise",
        "title": "抛出异常",
        "subtitle": "raise ValueError(\"...\")",
        "category": "异常处理",
        "kind": "语法",
        "level": "基础",
        "summary": "用 raise 主动报告错误，让调用方决定怎么处理。",
        "syntax": "raise 异常类型(\"错误信息\")",
        "description": [
            "当函数收到不合法的参数或进入不可能的状态时，可以用 raise 立即失败，避免错误数据继续传播。",
            "异常信息应说明出了什么问题。需要保留原始异常链时使用 raise NewError(...) from error。",
        ],
        "code": """\
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age 必须是整数")
    if age < 0:
        raise ValueError("age 不能为负数")
    return age

try:
    set_age(-1)
except ValueError as error:
    print("错误:", error)
""",
        "output": """\
错误: age 不能为负数
""",
        "notes": [
            "不要用 raise Exception(\"出错了\")，应选择具体的内置异常或自定义异常。",
            "在 except 中重新抛出时用 raise，不要 raise error，后者会丢失部分上下文。",
        ],
        "tags": ["raise", "抛出异常", "ValueError", "TypeError"],
        "aliases": ["throw", "主动异常", "错误"],
        "related": ["try-except", "custom-exception", "isinstance"],
    },
    {
        "id": "custom-exception",
        "title": "自定义异常",
        "subtitle": "class MyError(Exception): ...",
        "category": "异常处理",
        "kind": "示例",
        "level": "进阶",
        "summary": "为业务错误定义专门的异常类型，便于精确捕获。",
        "syntax": "class 错误名(Exception):\n    ...",
        "description": [
            "自定义异常通常继承 Exception。类名以 Error 结尾，方便调用方区分业务错误和系统错误。",
            "可以在异常对象里携带额外数据，例如错误码、余额或字段名，让上层处理更有依据。",
        ],
        "code": """\
class InsufficientBalanceError(Exception):
    \"\"\"余额不足时抛出。\"\"\"

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(
            f"余额 {balance}，无法取出 {amount}"
        )
    return balance - amount

try:
    withdraw(100, 150)
except InsufficientBalanceError as error:
    print(error)
""",
        "output": """\
余额 100，无法取出 150
""",
        "notes": [
            "自定义异常应继承 Exception，而不是 BaseException。",
            "如果只是包装底层错误，优先复用内置异常，不要为每个函数都造一个新类型。",
        ],
        "tags": ["自定义异常", "Exception", "业务错误"],
        "aliases": ["custom exception", "异常类"],
        "related": ["raise", "try-except", "class"],
    },
]
