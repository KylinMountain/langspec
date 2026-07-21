# langspec

各语言「超越语法」的编码规范与惯用法知识库，面向 AI 编码代理（同样适合人类查阅）。

语法正确 ≠ 地道。本仓库回答"这门语言的规范/惯用法是什么"：命名（如 Go 包名不 stutter、类名不堆砌上下文）、错误处理惯用法、API 设计、项目布局、AI 生成代码的常见反模式（带 ✓/✗ 示例），以及各语言 lint/format 工具链的最小配置与 CI 命令——能机械检查的规则全部交给工具。

覆盖语言：**Go、Python、Rust、TypeScript、Java**

## 安装

### Claude Code（plugin marketplace）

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

skill 主体就是标准 SKILL.md 格式（YAML frontmatter + markdown），任何兼容 Agent Skills 规范的工具都可直接使用：

```bash
# Claude Code 手动安装（不用 marketplace 时）
cp -r .kimi-code/skills/language-conventions ~/.claude/skills/
```

纯人工查阅的话，直接读 `.kimi-code/skills/language-conventions/` 下的文件即可。

## 仓库结构

```
├── .claude-plugin/marketplace.json          # Claude Code marketplace 清单
├── .kimi-code/skills/language-conventions/  # skill 单一来源（Kimi Code project skill 布局）
│   ├── SKILL.md                             # 入口：跨语言通则 + 各语言速览 + lint 速查表
│   └── references/                          # 各语言详细规范
│       ├── go.md
│       ├── python.md
│       ├── rust.md
│       ├── typescript.md
│       └── java.md
├── research/                                # 联网调研原始资料（含来源 URL）
└── docs/superpowers/                        # 设计规格与实现计划
```

每个语言文件固定 7 节：权威文档（带已验证 URL）→ 命名规范 → 错误处理惯用法 → API/类型设计惯用法 → 项目布局约定 → AI 常见反模式 → Lint 工具链。

## 使用方式

- **写代码前**：读对应语言的 `references/<lang>.md`
- **审查代码**：对照该语言「AI 常见反模式」节逐条检查
- **配置工具链**：从该语言「Lint 工具链」节复制最小配置与 CI 命令（ruff / clippy / golangci-lint / eslint / checkstyle 等）
