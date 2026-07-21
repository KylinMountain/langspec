# langspec

各语言「超越语法」的编码规范与惯用法知识库，做成 AI 编码代理可直接加载的 skill（同样适合人类查阅）。

语法正确 ≠ 地道。每种语言都有一套资深开发者心照不宣、但 AI 生成代码经常违反的约定：命名不 stutter、错误处理用本语言惯用法、布局遵守社区标准……本仓库把这些约定系统化，每门语言一份带 ✓/✗ 示例的规范，外加 lint/format 工具链的最小配置——**能机械检查的规则全部交给 CI，文档只承载工具覆盖不了的 taste**。

覆盖语言：**Go · Python · Rust · TypeScript · Java**

## 为什么做这个

- AI 生成的代码语法总是对的，但经常产出 `TransitRouterBandwidthPackageForDescribeTransitRouterBandwidthPackagesOutput` 这种把全限定名塞进类名的"翻译腔"代码（真实案例：[volcengine-python-sdk#54](https://github.com/volcengine/volcengine-python-sdk/issues/54)）
- OpenAI 的 [Harness engineering](https://openai.com/index/harness-engineering/) 一文给出了方法论：把规范"机械执行"——linter 能管的写成 lint 配置，人/agent 只维护 linter 管不到的部分

## 内容长这样

每条规则具体可检查，附正反例。摘几条感受一下：

```go
// ✗ stuttering：包名重复进标识符
type IOReader interface { ... }        // io.IOReader
// ✓
type Reader interface { ... }          // io.Reader
```

```python
# ✗ 可变默认参数（AI 最常犯的错误之一）
def f(xs=[]):
    ...
# ✓
def f(xs=None):
    xs = xs or []
```

```rust
// ✗ 参数类型过具体（clippy::ptr_arg）
fn greet(name: &String) { ... }
// ✓
fn greet(name: &str) { ... }
```

每门语言一个文件，固定 7 节：

1. **权威文档**——规则出处，带已验证的官方链接（Effective Go、PEP 8、Rust API Guidelines、Google TS/Java Style Guide 等）
2. **命名规范**
3. **错误处理惯用法**
4. **API/类型设计惯用法**
5. **项目布局约定**
6. **AI 常见反模式**——按出现频率排序的"翻译腔"清单
7. **Lint 工具链**——ruff / clippy / golangci-lint / eslint / checkstyle 等的最小可用配置 + CI 命令

## 安装

### Claude Code（plugin marketplace，推荐）

```bash
# 在 Claude Code 会话内
/plugin marketplace add evilkylin/langspec
/plugin install language-conventions@langspec

# 或在终端
claude plugin marketplace add https://github.com/evilkylin/langspec
claude plugin install language-conventions@langspec
```

### Kimi Code

```bash
# 全局（所有项目可用）
cp -r .kimi-code/skills/language-conventions ~/.kimi-code/skills/

# 或项目级：把 .kimi-code/skills/language-conventions 复制到目标项目的 .kimi-code/skills/ 下
```

### 其他 agent 工具 / 手动

skill 主体是标准 Agent Skills 格式（YAML frontmatter + markdown 的 `SKILL.md`），兼容该规范的工具均可直接使用：

```bash
# Claude Code 手动安装（不用 marketplace 时）
cp -r .kimi-code/skills/language-conventions ~/.claude/skills/
```

纯人工查阅：直接读 `.kimi-code/skills/language-conventions/` 下的文件即可。

## 使用方式

- **写代码前**：读对应语言的 `references/<lang>.md`，照规则与 ✓/✗ 示例写
- **审查代码**：对照该语言「AI 常见反模式」节逐条检查
- **配置工具链**：从「Lint 工具链」节复制最小配置与 CI 命令，把机械规则交给工具

## 仓库结构

```
├── .claude-plugin/marketplace.json          # Claude Code marketplace 清单
├── .kimi-code/skills/language-conventions/  # skill 单一来源（Kimi Code project skill 布局）
│   ├── SKILL.md                             # 入口：跨语言通则 + 各语言速览 + lint 速查表
│   └── references/                          # 各语言详细规范（7 节结构）
│       ├── go.md  python.md  rust.md  typescript.md  java.md
├── research/                                # 联网调研原始资料（规则的全部来源）
└── docs/superpowers/                        # 设计规格与实现计划
```

## 规则来源

全部规则提炼自各语言权威文档，链接均实际验证过：Effective Go、Go Code Review Comments、Uber Go Style Guide、PEP 8/20/257、Google Python Style Guide、Rust API Guidelines、Rust Style Guide、Clippy lint 列表、Google TypeScript Style Guide、TypeScript Handbook、typescript-eslint、Google Java Style Guide、Effective Java。调研过程见 `research/`。

## License

待定（发布前补充，建议 MIT 或 Apache-2.0）。
