# Python 语言规范与惯用法

> 本文件是 language-conventions skill 的 Python 参考。编写或审查 Python 代码前通读本文件；规则提炼自下列已验证的权威文档。

面向 AI 编码代理的"经验开发者默认遵守、AI 生成代码常违反"的规则汇编。规则均来自下列已验证来源。

## 权威文档

| 文档 | URL | 状态说明 |
|---|---|---|
| PEP 8 Style Guide | https://peps.python.org/pep-0008/ | 官方风格指南，Status: Active |
| PEP 20 Zen of Python | https://peps.python.org/pep-0020/ | 官方设计箴言，Active；`import this` 即此文 |
| PEP 257 Docstring Conventions | https://peps.python.org/pep-0257/ | 官方 docstring 约定，Active |
| PEP 484 Type Hints | https://peps.python.org/pep-0484/ | 类型注解基石，Final |
| PEP 604 Union 语法 `X \| Y` | https://peps.python.org/pep-0604/ | Python 3.10+，Final |
| Google Python Style Guide | https://google.github.io/styleguide/pyguide.html | Google 官方现行指南，含大量 PEP 8 未覆盖的决策（重点参考） |
| pyproject.toml 规范 | https://packaging.python.org/en/latest/specifications/pyproject-toml/ | PyPA 官方打包规范 |

## 命名规范

- 模块/包：`lower_with_under`，短、全小写；包名尽量不带下划线。文件名必须 `.py` 且**禁止连字符**（Google 3.16.3：带 `-` 的文件无法被 import/测试）。
- 类/异常：`CapWords`；异常是错误时以 `Error` 结尾，且不得与模块名重复（Google 2.4：`foo.FooError` 是 stutter，✗）。
- 函数/变量/方法/参数：`lower_with_under`；常量 `CAPS_WITH_UNDER`。
- 非公开：单前导下划线 `_helper`。Google 3.16.2 明确**劝阻** `__dunder` 名称改写（影响可读性与可测试性，且并非真私有）；仅为避免子类意外撞名时才用（PEP 8）。
- `self`/`cls` 固定为实例方法/类方法首参名；参数撞关键字用尾下划线 `class_`，不拼写扭曲（PEP 8）。
- 禁用单字符 `l`/`O`/`I`（PEP 8）；Google 3.16.1 进一步限制单字符名仅允许 `i,j,k,v` 迭代计数、`e` 异常、`f` 文件句柄、无约束 TypeVar、论文公式对齐五种场景。

```python
# ✓
MAX_RETRIES = 3
class HttpServerError(Exception): ...
def fetch_user(user_id: int) -> User: ...
class Config:
    def _validate(self) -> None: ...

# ✗
MaxRetries = 3                     # 常量应全大写
class HttpServer(Exception): ...   # 异常缺 Error 后缀
def fetchUser(userId): ...         # mixedCase 仅历史兼容代码可用
class config:
    def __validate(self): ...      # Google 劝阻 name mangling
def process(l): ...                # 禁用单字符 l
```

## 错误处理惯用法

- 捕获必须具体：`except KeyError:` 而非裸 `except:`；裸 except 会吞掉 `SystemExit`/`KeyboardInterrupt`（PEP 8）。要兜一切用 `except Exception:` 且仅在重抛或记录日志的隔离点使用（Google 2.4）。
- 自定义异常继承 `Exception`，绝不继承 `BaseException`（PEP 8）。
- `try` 块体最小化，避免误捕获非预期行抛出的同名异常：

```python
# ✓
try:
    value = collection[key]
except KeyError:
    return key_not_found(key)
else:
    return handle_value(value)

# ✗ try 体过大，handle_value 里的 KeyError 也会被吞
try:
    return handle_value(collection[key])
except KeyError:
    return key_not_found(key)
```

- 异常链：替换异常用 `raise X from Y`；故意抹掉上下文用 `raise X from None`，但须把关键信息（属性名、原始消息）转入新异常（PEP 8）。
- 资源释放用 `with`（上下文管理器），`finally` 只做清理；`finally` 里禁止 `return/break/continue`（会静默取消传播中的异常，PEP 8）。
- **不得用 `assert` 做参数校验或业务逻辑**（Google 2.4：`-O` 下 assert 被剥离；litmus test 是删掉 assert 代码仍正确）。校验前置条件抛 `ValueError`：

```python
# ✓
if minimum < 1024:
    raise ValueError(f'Min. port must be at least 1024, not {minimum}.')
# ✗
assert minimum >= 1024, 'Minimum port must be at least 1024.'
```

- EAFP 优先于 LBYL：直接操作并捕获具体异常，而非预先 `if os.path.exists(...)` 检查（存在 TOCTOU 竞态）。
- 错误消息三原则（Google 3.10.2）：精确匹配实际错误条件、插值部分清晰可辨、可被 grep；用 `%r`/`{p=}` 让值带引号/名字。
- logging 用惰性 `%s` 占位而非 f-string（Google 3.10.1）：未启用的日志级别不付格式化成本，pattern 可被聚合查询。`logger.info('User %s', uid)` ✓ / `logger.info(f'User {uid}')` ✗。

## API/类型设计惯用法

- **可变默认参数陷阱**（Google 2.12，AI 最常犯错误之一）：默认值在函数定义时只求值一次。

```python
# ✓
def foo(a, b: Sequence | None = None):
    if b is None:
        b = []
def foo(a, b: Sequence = ()):  # 不可变空 tuple 允许

# ✗
def foo(a, b=[]): ...               # 跨调用共享同一 list
def foo(a, b=time.time()): ...      # 模块加载即固化
def foo(a, b: Mapping = {}): ...    # 有注解也不行
```

- `None` 判断永远用 `is`/`is not None`；但警惕把 `if x` 当 `if x is not None`——`0`/`[]`/`''` 也是假值（PEP 8）。
- 空序列用隐式假值：`if not seq:` ✓ / `if len(seq) == 0:` ✗；布尔不与 `True` 比较：`if greeting:` ✓ / `if greeting == True:` ✗（PEP 8 / Google 2.14）。
- 类型检查用 `isinstance(obj, int)` ✓ / `type(obj) is type(1)` ✗（PEP 8）。
- 前缀判断用 `s.startswith('bar')` ✓ / `s[:3] == 'bar'` ✗（PEP 8）。
- 返回一致性：函数内要么所有 `return` 都带表达式，要么都不带；否则显式写 `return None`（PEP 8）。
- 公共 API 用 `__all__` 显式声明；内部接口加 `_` 前缀；导入的名字默认是实现细节，外部不得依赖（PEP 8）。
- 优先属性而非 getter/setter；需要计算时改 `@property` 即可保持调用方语法不变。property 必须廉价、无副作用感（Google 2.13/PEP 8）。
- 迭代用默认迭代器：`for key in adict:` ✓ / `for key in adict.keys():` ✗；`for line in afile:` ✓ / `.readlines()` ✗（Google 2.8）。迭代中不得增删容器元素。
- 推导式只许单层 `for`（Google 2.7）：`[(x, y) for x in r1 for y in r2 if ...]` ✗，嵌套循环就写普通 for。
- `lambda` 赋值给变量 ✗，用 `def`（PEP 8）；超过一行或 60-80 字符就写嵌套 def（Google 2.10）；乘法等用 `operator.mul` 替代 lambda。
- 现代类型写法（PEP 484/604/585，Google 3.19）：
  - `int | str`、`str | None` 替代 `Union[...]`/`Optional[...]`（3.10+；旧版本 `from __future__ import annotations`）。
  - 内置泛型 `list[int]`/`dict[str, int]` 替代 `typing.List`/`typing.Dict`。
  - 入参类型用抽象容器 `collections.abc.Sequence`/`Mapping` 而非具体 `list`（Google 3.19.12）。
  - 至少给公共 API 加注解；`self`/`cls` 不注解；`__init__` 返回不注解；可 None 必须显式 `X | None`，禁止隐式 `a: str = None`。
  - 类型别名 CapWords 命名：`ComplexMap: TypeAlias = Mapping[str, Tensor]`。

## 项目布局约定

- 现代项目以 `pyproject.toml` 为唯一配置中心（构建系统、工具配置、元数据）；`src` 布局防"碰巧从仓库根 import 成功"：

```
project/
├── pyproject.toml          # [project] 元数据 + [tool.*] 配置
├── README.md
├── src/
│   └── mypackage/
│       ├── __init__.py     # 公共 API：__all__ 与重导出
│       ├── core.py
│       └── _internal.py    # 下划线模块 = 包内私有
└── tests/
    └── test_core.py        # 测试文件命名 test_*.py，方法 test_<被测>_<状态>
```

- import 组织（PEP 8）：文件顶部；分三组（标准库 / 第三方 / 本地），组间空行；每组一行一个 `import os`（禁止 `import os, sys`）；禁止 `from x import *`。
- Google 2.2/2.3 更严格：只 import 包和模块（`from x import y` 中 y 必须是模块），用**全路径包名**，禁止相对导入；`typing`/`collections.abc` 的符号例外可直接 import。
- 模块级 dunder（`__all__`/`__version__`）放在 docstring 之后、其他 import 之前（`from __future__` 除外，必须最前）（PEP 8）。
- 入口保护：`if __name__ == '__main__':`（Google 3.17：main 逻辑放 `main()` 函数里）；可执行主文件才有 shebang `#!/usr/bin/env python3`。
- 避免可变全局状态；必须用时模块级 `_name` 私有 + 公开函数访问（Google 2.5）。

## AI 常见反模式

1. **可变默认参数**（见上节，Google 2.12 明令禁止；ruff B006 可机检）。
2. **裸 except / 过宽 except**：

```python
# ✗
try:
    process()
except:            # 吞掉 KeyboardInterrupt、拼写错误等一切
    pass
# ✓
try:
    process()
except ProcessError:
    logger.exception('process failed')
    raise
```

3. **用 `==` 比较 None 或布尔**：`if x == None:` ✗ → `if x is None:` ✓；`if flag == True:` ✗ → `if flag:` ✓。
4. **`assert` 做输入校验**（见上节，Google 2.4）。
5. **getter/setter 泛滥**（Java 习气）：`get_name()`/`set_name()` ✗ → 直接公开属性，需要时 `@property` ✓（PEP 8/Google 2.13/3.15）。
6. **无谓嵌套类/私有类藏实现**：Google 2.6——不要为隐藏而嵌套，模块级 `_` 前缀即可，保证可测试。
7. **f-string 进 logging**（见上节，ruff G004 可机检）。
8. **循环内字符串 `+=` 拼接**：依赖 CPython 细节且非线性，用 `''.join(parts)`（PEP 8）。
9. **重复造轮**：`keys = [k for k in d.keys()]` → `list(d)`；`open()` 不配对 `close()` → 一律 `with open(...) as f:`（Google 3.11：文件/套接字等有状态资源必须 `with`）。
10. **过度"power features"**：动态 `getattr` 分派、元类、`__del__` 清理——Google 2.19 明令避免，用直白代码。
11. **docstring 复读签名**：`"""function(a, b) -> list"""` ✗（PEP 257：签名可自省，docstring 写行为）；单行 docstring 用命令式动词结尾加句点 `"""Return the pathname."""` ✓。
12. **`# type: ignore` 无码滥用**：应带具体错误码 `plt.plot()  # type: ignore[arg-type]`，并可定位到行；Google 要求压制告警必须可搜索、必要时附原因。
13. **隐式 Optional**：`def f(a: str = None)` ✗ → `def f(a: str | None = None)` ✓（Google 3.19.5）。
14. **LBYL 防御式检查**：先 `os.path.exists` 再 open ✗ → 直接 open 并捕获 `OSError` 具体子类（FileNotFoundError 等，PEP 8 推荐 3.3+ 层级）。

## Lint 工具链

| 工具 | 强制内容（一行） | 文档 |
|---|---|---|
| ruff | 超快 linter+formatter，一站替代 flake8/isort/pydocstyle/pyupgrade 等 | https://docs.astral.sh/ruff/ （配置：https://docs.astral.sh/ruff/configuration/） |
| black | 无争议格式化器（88 列默认）；Google 指南亦推荐 Black/Pyink | https://black.readthedocs.io/en/stable/ |
| isort | import 排序分组（ruff `I` 规则已覆盖） | https://pycqa.github.io/isort/ |
| mypy | 参考实现静态类型检查器 | https://mypy.readthedocs.io/en/stable/ |
| pyright | 微软类型检查器，速度快、pylance 同源 | https://microsoft.github.io/pyright/ |
| pylint | 深度 linter，Google 内部指定（配官方 pylintrc） | https://pylint.readthedocs.io/en/stable/ |
| bandit | 安全审计（硬编码密码、shell 注入、assert 残留等） | https://bandit.readthedocs.io/en/latest/ |

最小可用 `pyproject.toml`（ruff 一家覆盖 lint+format+isort）：

```toml
[tool.ruff]
line-length = 100          # PEP 8 允许团队放宽至 99+；Google 为 80
target-version = "py311"   # 缺省时 ruff 从 requires-python 推断

[tool.ruff.lint]
select = [
  "E", "W",   # pycodestyle
  "F",        # pyflakes
  "B",        # flake8-bugbear：B006 可变默认参数、B008 函数调用默认值
  "I",        # isort 分组排序
  "UP",       # pyupgrade：强制 X | Y、list[int] 等现代写法
  "G",        # logging-format：G004 禁 f-string 进 logging
  "S",        # bandit 安全规则：S101 assert 残留等
  "D",        # pydocstyle（可选开启，团队需 docstring 纪律时）
]
ignore = ["D1"]  # 视团队情况裁剪

[tool.ruff.lint.per-file-ignores]
"tests/*" = ["S101"]  # pytest 中 assert 是预期用法

[tool.mypy]
python_version = "3.11"
strict = true
```

CI 命令（全部只读检查，适合流水线）：

```bash
ruff check .            # lint（加 --fix 本地自动修）
ruff format --check .   # 格式一致性（等价 black --check .）
mypy src/               # 或 pyright src/
bandit -r src/ -c pyproject.toml
```
