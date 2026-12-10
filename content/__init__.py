"""Python 基础速查的全部条目。

每个条目是一个字典，字段约定见 README。新增内容后重启 Flask 即可生效。
"""

from . import (
    basics,
    builtins,
    control_flow,
    data_structures,
    exceptions,
    files_modules,
    functions,
    oop,
    stdlib,
)

ENTRIES = [
    *basics.ENTRIES,
    *data_structures.ENTRIES,
    *control_flow.ENTRIES,
    *functions.ENTRIES,
    *oop.ENTRIES,
    *exceptions.ENTRIES,
    *files_modules.ENTRIES,
    *builtins.ENTRIES,
    *stdlib.ENTRIES,
]
