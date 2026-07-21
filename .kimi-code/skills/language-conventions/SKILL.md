---
name: language-conventions
description: 各语言"超越语法"的编码规范与惯用法（Go/Python/Rust/TypeScript/Java）——命名、错误处理、API 设计、项目布局、lint 工具链。编写或审查这些语言的代码、判断命名是否地道（如 Go 包名不 stutter、Python 类名不过长）、或为项目配置 ruff/clippy/golangci-lint/eslint/checkstyle 等检查时使用。
---

# Language Conventions — 语言惯用法规范

语法正确 ≠ 地道。本 skill 回答"这门语言的规范/惯用法是什么"，覆盖 linter 管不到的 taste 部分，并把能机械检查的规则交给工具。

## 什么时候用

- **写代码前**：读对应语言的 `references/<lang>.md`，照其规则与 ✓/✗ 示例写
- **审查代码**：对应该语言文件的「AI 常见反模式」节逐条检查
- **配置工具链**：从该语言文件的「Lint 工具链」节复制最小配置与 CI 命令

## 跨语言通则（AI 生成代码最常违反的六类）

1. **命名不 stutter、不堆上下文**：Go `io.Reader` 而非 `io.IOReader`；TS 接口不加 `I` 前缀；类名不要把全限定名塞进去（反例：`TransitRouterBandwidthPackageForDescribeTransitRouterBandwidthPackagesOutput`）
2. **错误处理用本语言惯用法**：Go `if err != nil` 立即处理；Rust 库代码返回 `Result` 用 `?` 传播、禁 `unwrap()`；Python 捕获具体异常、禁裸 `except:`；Java 不吞异常、不用异常做控制流；TS `catch` 后是 `unknown` 需 narrowing
3. **Java/C# 习惯不外溢**：Go/Rust 的 getter 不加 `Get`/`get_` 前缀；Python 没有真正的 private，单下划线约定即可
4. **truthiness 与比较按语言来**：Python `is None` 而非 `== None`；TS 默认值用 `??` 而非 `||`；Go error 字符串小写、无结尾标点
5. **循环用高层抽象**：Python 推导式、Rust 迭代器适配器、Go `range`，避免手写索引循环
6. **布局遵守社区标准**：不要把 Java 的 `com.example.deep` 深包树带进 Go/Python 项目

## 各语言速览

- **Go** — 包名短小、不重复进标识符；getter 无 `Get`；`ctx context.Context` 是第一参数；initialisms 保持全大写（`userID` 非 `userId`）。详见 [references/go.md](references/go.md)
- **Python** — 函数变量 `snake_case`、类 `PascalCase`；`is None`；禁可变默认参数；资源用 `with`；现代类型写法 `X | None`、`list[int]`。详见 [references/python.md](references/python.md)
- **Rust** — 转换前缀 `as_`/`to_`/`into_` 有语义；参数用 `&str` 而非 `&String`；库代码禁 `unwrap()`（测试/bin 按需）；公共类型尽早实现 `Debug` 等常见 trait。详见 [references/rust.md](references/rust.md)
- **TypeScript** — 禁 `any` 用 `unknown` + narrowing；命名导出、不要 default export；接口无 `I` 前缀；`??`/`?.`；string-literal union 优于 enum。详见 [references/typescript.md](references/typescript.md)
- **Java** — 不可变类 + 防御性拷贝；返回空集合而非 null、`Optional` 只做返回类型；`@Override` 必标；`try-with-resources`；禁通配符 import。详见 [references/java.md](references/java.md)

## Lint 工具速查

| 语言 | 格式化 | Linter | 类型检查 |
|---|---|---|---|
| Go | gofmt / goimports | go vet, staticcheck, golangci-lint | 编译器 |
| Python | ruff format / black | ruff, bandit | mypy / pyright |
| Rust | rustfmt | clippy | 编译器 |
| TypeScript | prettier / biome | eslint + typescript-eslint | tsc --strict |
| Java | google-java-format / spotless | checkstyle, Error Prone, SpotBugs | 编译器 |

各工具的最小可用配置与 CI 命令见对应 references 文件的「Lint 工具链」节。原则：能机械执行的规则全部交给 CI，人/agent 只维护 linter 覆盖不了的 taste。
