# PyRef · Python 基础速查

一个可以直接搜索的 Python 基础网页：输入函数名、语法关键词或中文概念，马上找到对应解释、代码示例和运行输出。

项目使用 **Flask + Jinja2 + Pygments**，内容以 Python 数据的形式维护，不依赖数据库和前端框架。

此外还提供一份**不需要启动服务器的离线版**：双击项目根目录的 `PyRef.html` 即可打开，搜索、筛选、详情和复制代码都能正常使用。

## 最省事的打开方式

直接双击：

- `PyRef.html`：推荐，离线版，不需要 Python 或服务器
- `打开PyRef.bat`：启动 Flask 开发服务器并打开浏览器

在浏览器里也可以直接访问离线版：

```text
file:///D:/Documents/deepseek-harness/default-workspace/python-reference/docs/index.html
```

## 功能

- **全文搜索**：匹配标题、别名、标签、说明、语法和代码
- **分类浏览**：基础语法、数据结构、控制流、函数、面向对象、异常处理、文件与模块、内置函数、标准库
- **类型筛选**：语法 / 函数 / 结构 / 示例
- **结果高亮**：标题和摘要中的搜索词会高亮
- **详情页**：语法、带高亮的代码、运行输出、说明、注意事项
- **复制代码**：一键复制示例代码
- **相关条目**：详情页提供同主题的延伸阅读
- **随机一条**：不知道看什么时，随机打开一个条目
- **快捷键**：按 `/` 聚焦搜索框
- **响应式布局**：手机和桌面都能用
- **共 63 条内容**，所有示例代码都通过编译，非交互示例的实际输出与页面展示一致

## 运行 Flask 开发版

如果只是查看网页，优先使用上面的离线版，不需要启动服务。

**最简方式：双击项目里的 `打开PyRef.bat`。** 它会检查服务是否已经启动，然后自动打开浏览器。

如果服务还没启动，它会在一个新窗口里运行 Flask；关闭那个标题为 `PyRef Server` 的窗口即可停止网站。

也可以手动运行。要求 Python 3.9+，本项目使用 Python 3.10。

项目内已经创建好 `.venv` 并安装依赖，直接运行：

```powershell
cd python-reference
.\.venv\Scripts\Activate.ps1
python app.py
```

浏览器打开：

```text
http://127.0.0.1:5000
```

如果换一台电脑，从零安装：

```powershell
cd python-reference
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

> PowerShell 提示“禁止运行脚本”时，先执行：
> `Set-ExecutionPolicy -Scope Process Bypass`

停止服务器：在运行 `python app.py` 的终端按 `Ctrl + C`。

## 重新生成离线版

修改 `content/` 里的内容或页面模板后，执行：

```powershell
.\.venv\Scripts\python.exe build_static.py
```

脚本会重新生成 `docs/`，并检查所有本地链接是否存在。离线版是纯 HTML/CSS/JavaScript，不依赖 Flask 服务。

## 上传到 GitHub 并发布在线版

这个项目的离线站已经生成在 `docs/`，符合 GitHub Pages 的目录约定，可以直接发布成公网网页：

```text
https://<你的用户名>.github.io/<仓库名>/
```

### 准备工作

- 一个 GitHub 账号
- 建议把仓库设为 **Public**（免费账号的 GitHub Pages 通常需要公开仓库）
- 安装 **GitHub Desktop**（最简单，自带 Git）或 **Git for Windows**

### 方法一：GitHub Desktop（推荐新手）

1. 打开 GitHub Desktop，登录 GitHub 账号。
2. 菜单 `File` → `Add local repository...`。
3. 选择项目目录：

   ```text
   D:\Documents\deepseek-harness\default-workspace\python-reference
   ```

4. 如果提示这不是 Git 仓库，点击 `create a repository`，创建一个本地仓库。
5. 在左下角填写提交信息，例如 `Initial commit`，点击 `Commit to main`。
6. 点击顶部的 `Publish repository`：
   - Name 填 `python-reference`
   - 取消勾选 `Keep this code private`
   - 点击 `Publish repository`
7. 打开 GitHub 网页上的仓库，进入 `Settings` → `Pages`。
8. 在 `Build and deployment` 中：
   - Source 选择 `Deploy from a branch`
   - Branch 选择 `main`
   - 文件夹选择 `/docs`
   - 点击 `Save`
9. 等待 1～3 分钟，访问：

   ```text
   https://<你的用户名>.github.io/python-reference/
   ```

### 方法二：命令行

先安装 Git for Windows，然后在项目目录打开 PowerShell：

```powershell
cd D:\Documents\deepseek-harness\default-workspace\python-reference

git init
git add .
git commit -m "Initial commit"
git branch -M main
```

在 GitHub 网页上新建一个**空仓库**（不要勾选 README、.gitignore 或 License），然后执行：

```powershell
git remote add origin https://github.com/<你的用户名>/python-reference.git
git push -u origin main
```

第一次 push 时，Git Credential Manager 会弹出浏览器让你登录 GitHub。

推送完成后，按上面的步骤在 `Settings` → `Pages` 中选择 `main` 分支和 `/docs` 文件夹。

### 以后更新网页

修改内容后，先生成最新离线站：

```powershell
.\.venv\Scripts\python.exe build_static.py
```

再提交并推送：

```powershell
git add .
git commit -m "Update Python reference"
git push
```

GitHub Pages 会自动重新发布。

### 常见问题

**打开是 404**

确认仓库里存在 `docs/index.html`，并且 Pages 的 Branch 是 `main`、文件夹是 `/docs`。刚保存后等 1～3 分钟再刷新。

**页面没有样式**

确认 `docs/static/style.css` 已经提交。离线站使用相对路径，放在仓库子路径下也能正常加载。

**`git` 不是可识别的命令**

安装 Git for Windows 或 GitHub Desktop，然后重新打开终端。

**push 被拒绝**

先同步远端：

```powershell
git pull --rebase origin main
git push
```

**不要把 `.venv` 提交上去**

项目的 `.gitignore` 已经排除了 `.venv/`、缓存和 `server.log`，正常执行 `git add .` 不会提交虚拟环境。

## 项目结构

```text
python-reference/
├── PyRef.html              # 离线版入口，双击即可打开
├── app.py                  # Flask 路由、分类统计、代码高亮
├── build_static.py         # 导出离线静态站
├── 打开PyRef.bat           # 双击启动 Flask 并打开浏览器
├── search.py               # 搜索排序、HTML 安全高亮、代码预览
├── content/                # 速查内容，按分类拆分
│   ├── __init__.py         # 汇总全部 ENTRIES
│   ├── basics.py
│   ├── data_structures.py
│   ├── control_flow.py
│   ├── functions.py
│   ├── oop.py
│   ├── exceptions.py
│   ├── files_modules.py
│   ├── builtins.py
│   └── stdlib.py
├── templates/
│   ├── base.html           # 公共页头、页脚
│   ├── index.html          # 搜索与浏览首页
│   ├── detail.html         # 条目详情
│   └── 404.html
├── static/
│   ├── style.css
│   ├── app.js              # Flask 版快捷键、复制代码
│   ├── static.js           # 离线版搜索、筛选、复制
│   └── favicon.svg
├── docs/                   # build_static.py 生成的离线站，也是 GitHub Pages 目录
│   ├── index.html
│   ├── random.html
│   ├── entry/              # 63 个详情页
│   └── static/
├── tests/
│   └── test_app.py         # 内容、搜索、路由测试
├── requirements.txt
└── README.md
```

## 搜索是怎么做的

`search.py` 中的 `search_entries()` 会给不同字段设置权重：

```text
标题 > 副标题 / 别名 / 标签 > 摘要 / 语法 / 说明 > 代码 / 分类 / 类型
```

- 多个关键词用空格分隔时，**每个关键词都必须命中**
- 标题完全匹配会获得额外加分
- 中文按子串匹配，英文函数名不区分大小写
- 搜索在 Python 服务端完成，刷新页面即可复现结果
- 搜索词会先做 HTML 转义再高亮，避免把用户输入当成 HTML

例如：

```text
列表推导式  → 列表推导式条目排第一
enumerate   → enumerate() 条目排第一
try except  → try / except 条目排在前列
```

## 怎么添加一条内容

在 `content/` 里对应的分类文件中追加一个字典即可，例如：

```python
{
    "id": "while-else",
    "title": "while ... else",
    "subtitle": "循环正常结束后执行 else",
    "category": "控制流",
    "kind": "语法",
    "level": "进阶",
    "summary": "一句话说明这个知识点。",
    "syntax": "while 条件:\n    ...\nelse:\n    ...",
    "description": [
        "第一段说明。",
        "第二段说明。",
    ],
    "code": """\
while False:
    pass
else:
    print("执行了 else")
""",
    "output": "执行了 else\n",
    "notes": [
        "循环被 break 中断时，不会执行 else。",
    ],
    "tags": ["while", "else", "循环"],
    "aliases": ["while else"],
    "related": ["while-loop", "break-continue"],
}
```

注意：

- `id` 必须唯一，建议用英文短横线命名
- `category` 必须是 `app.py` 中 `CATEGORIES` 里的值
- `kind` 必须是 `语法`、`函数`、`结构`、`示例` 之一
- `related` 里只能写已经存在的 `id`
- 代码字符串建议使用 `r"""..."""` 保留反斜杠
- 新增后运行测试，确保代码能编译、关联条目存在

## 运行测试

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

测试覆盖：

- 内容字段完整、id 唯一、分类合法
- 关联条目都存在
- **所有示例代码都能通过 Python 编译**
- 中文搜索、英文函数名搜索、多关键词搜索
- 分类 / 类型筛选
- HTML 转义与高亮安全
- 首页、搜索页、详情页、404、随机跳转

## 自定义

**改主题色**：编辑 `static/style.css` 顶部的 CSS 变量，例如 `--yellow`、`--navy`、`--blue`。

**改首页文案**：编辑 `templates/index.html` 的 hero 区域。

**改每页条数**：当前一次展示全部匹配结果。数据量变大后，可以在 `app.py` 的 `index()` 中加分页。

**部署到公网**：

1. 关闭 `debug`，不要直接用 `app.run()` 对外服务
2. 用 Waitress（Windows）或 Gunicorn（Linux）运行
3. 前面放 Nginx，配置 HTTPS
4. 如果以后加入用户提交内容，需要加 CSRF 防护、输入校验和权限控制

## 数据与依赖

- 不依赖外部 CDN，离线可用
- 代码高亮由 Pygments 在服务端生成
- 内容目前是静态 Python 数据，没有数据库；适合速查站和知识库原型
