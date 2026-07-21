# Rust 语言规范与惯用法

> 本文件是 language-conventions skill 的 Rust 参考。编写或审查 Rust 代码前通读本文件；规则提炼自下列已验证的权威文档。

> 面向 AI 编码代理的惯用法规范：每条规则均可检查、可执行，附 ✓/✗ 示例。

## 权威文档

| 文档 | URL | 地位说明 |
| --- | --- | --- |
| Rust API Guidelines | https://rust-lang.github.io/api-guidelines/ | Rust library team 编写的官方 API 设计指南，每条规则有 C-XXX 编号（如 C-GETTER），自述为"指南而非强制" |
| Rust Style Guide | https://doc.rust-lang.org/stable/style-guide/ | 官方默认风格定义，rustfmt 的参照标准；4 空格缩进、行宽 100、尾随逗号等 |
| Clippy 文档与 lint 列表 | https://doc.rust-lang.org/clippy/ 与 https://rust-lang.github.io/rust-clippy/master/index.html | 官方 lint 工具，当前共 828 条 lint，按 correctness(deny)/suspicious/style/complexity/perf(warn)/pedantic/nursery/restriction/cargo(allow) 分类 |
| Rust Design Patterns | https://rust-unofficial.github.io/patterns/ | 社区维护（rust-unofficial 组织）的设计模式/惯用法/反模式合集，非官方但为事实标准参考 |
| Cargo Package Layout | https://doc.rust-lang.org/cargo/guide/project-layout.html | Cargo 官方指南中的目录布局约定 |

## 命名规范

### 大小写遵循 RFC 430（C-CASE）

类型级构造用 `UpperCamelCase`，值级构造用 `snake_case`，常量/静态用 `SCREAMING_SNAKE_CASE`，生命周期用短小写 `'a`。

```rust
// ✓
struct HttpServer;
fn parse_config() {}
const MAX_RETRIES: u32 = 3;
// ✗
struct http_server;
fn ParseConfig() {}
const max_retries: u32 = 3;
```

缩写词算一个单词：`Uuid` 而非 `UUID`，`Usize` 而非 `USize`，`is_xid_start` 而非 `is_x_id_start`。
snake_case 中单词不能是单个字母（除非是最后一个词）：`btree_map` 而非 `b_tree_map`，但 `PI_2` 而非 `PI2`。
crate 名禁止 `-rs`/`-rust` 前后缀——"每个 crate 都是 Rust"。

### 转换方法前缀 `as_` / `to_` / `into_`（C-CONV）

| 前缀 | 成本 | 所有权 |
| --- | --- | --- |
| `as_` | 免费 | 借用 → 借用 |
| `to_` | 昂贵 | 借用 → 借用/自有 |
| `into_` | 不定 | 自有 → 自有（消耗 self） |

```rust
// ✓：免费视图用 as_，昂贵转换用 to_，消耗性转换用 into_
s.as_bytes()        // &str -> &[u8]，零成本
path.to_str()       // 有 UTF-8 校验成本，不能叫 as_str
string.into_bytes() // String -> Vec<u8>，转移所有权
// ✗：把昂贵的 UTF-8 校验命名为 as_str（暗示免费）
```

包装类型用 `into_inner()` 取出内层值（如 `BufReader::into_inner`）。

### getter 不加 `get_` 前缀（C-GETTER）

```rust
// ✓
pub fn first(&self) -> &First { &self.first }
pub fn first_mut(&mut self) -> &mut First { &mut self.first }
// ✗
pub fn get_first(&self) -> &First { &self.first }
pub fn get_first_mut(&mut self) -> &mut First { &mut self.first }
```

### 迭代器方法三件套（C-ITER / C-ITER-TY）

集合类型提供 `iter()`（`Item = &U`）、`iter_mut()`（`Item = &mut U`）、`into_iter()`（`Item = U`）；返回类型名与方法对应：`iter()` 返回 `Iter`、`into_iter()` 返回 `IntoIter`。

### 其他命名规则

- **C-FEATURE**：feature 名不含占位词——用 `std` 而非 `use-std`/`with-std`；feature 必须可叠加，禁止否定式命名如 `no-abc`。
- **C-WORD-ORDER**：词序保持一致并与 std 对齐，错误类型用"动词-宾语-Error"：`ParseIntError` 而非 `IntParseError`。
- 构造函数命名为 `new` 或 `with_more_details`；转换构造用 `from_some_other_type`。

## 错误处理惯用法

### 可恢复错误返回 `Result<T, E>`，错误类型必须"行为良好"（C-GOOD-ERR）

公开函数的错误类型必须实现 `std::error::Error` + `Display`，且应为 `Send + Sync`（否则无法跨线程传递、无法装入 `io::Error`）。**禁止用 `()` 作错误类型**——它不实现 `Error`/`Display`，无法配合 `?` 与错误库。

```rust
// ✗
fn do_the_thing() -> Result<Wow, ()> { todo!() }
// ✓
#[derive(Debug)]
struct DoError;
impl std::fmt::Display for DoError { /* ... */ }
impl std::error::Error for DoError {}
fn do_the_thing() -> Result<Wow, DoError> { todo!() }
```

错误消息惯例：**小写开头、无结尾标点、简洁**，如 `"invalid IP address syntax"`。不要实现已废弃的 `Error::description()`。

### 文档示例用 `?`，不用 `unwrap`/`try!`（C-QUESTION-MARK）

```rust
/// ```
/// # fn main() -> Result<(), Box<dyn std::error::Error>> {
/// let f = std::fs::File::open("x")?;   // ✓ 隐藏行包装 main，示例用 ?
/// # Ok(()) }
/// ```
```

### 文档三小节（C-FAILURE）

可能失败的函数写 `# Errors`；可能 panic 的写 `# Panics`；`unsafe fn` 必须写 `# Safety` 说明调用者须维持的不变量。

### 实践分层

库 crate 通常用 `thiserror` 派生结构化错误枚举；应用程序/bin 用 `anyhow` 做错误传播与上下文附加（社区事实标准）。panic 只留给程序 bug（不变量被破坏），调用者错误永远走 `Result`。

## API/类型设计惯用法

### 尽早实现常见 trait（C-COMMON-TRAITS）

孤儿规则使下游无法补 impl，故公共类型应主动实现：`Copy`、`Clone`、`Eq`、`PartialEq`、`Ord`、`PartialOrd`、`Hash`、`Debug`、`Display`、`Default`。无参构造函数合理时应同时提供 `new()` 与 `Default`（C-CTOR：`new` 是约定，用户期待它存在）。

### 转换用标准 trait，且只实现一半（C-CONV-TRAITS）

```rust
// ✓：实现 From，Into 由 blanket impl 自动获得
impl From<Ipv6Addr> for IpAddr { /* ... */ }
// ✗：直接实现 Into —— API Guidelines 明确禁止
impl Into<IpAddr> for Ipv6Addr { /* ... */ }
```

同规则：`From`/`TryFrom`/`AsRef`/`AsMut` 可实现，`Into`/`TryInto` 永不手写。

### 参数类型收窄，语义入类型（C-CUSTOM-TYPE / C-NEWTYPE / C-BITFLAG）

```rust
// ✗：bool/Option 参数在调用点毫无意义
fn connect(addr: &str, retry: bool, timeout: Option<u64>) {}
// ✓：用类型传达含义
enum Retry { No, Yes }
struct Timeout(Duration);
fn connect(addr: &str, retry: Retry, timeout: Timeout) {}
```

newtype 提供静态区分（`struct UserId(u64)` 防与 `OrderId` 混用）；标志位集合用 `bitflags` crate 而非 enum；复杂构造用 Builder 模式（C-BUILDER）。

### 其他硬规则（均来自 checklist）

- **C-DEBUG**：所有公共类型必须实现 `Debug`（多数 `#[derive(Debug)]` 即可），且 `Debug` 输出不能为空。
- **C-STRUCT-PRIVATE**：struct 字段私有，为演进留余地。
- **C-NO-OUT**：函数不用 out 参数，多返回值用元组/结构体返回。
- **C-DEREF**：只有智能指针可实现 `Deref`/`DerefMut`，禁止借 Deref 模拟继承（反模式 "Deref polymorphism"）。
- **C-RW-VALUE**：泛型读写函数按值接收 `R: Read` / `W: Write`（std 为 `&mut R` 实现了对应 trait，调用方仍可传可变引用）。
- **C-SERDE**：数据结构实现 `Serialize`/`Deserialize`，用名为 `serde` 的可选 feature 隔离，写法 `#[cfg_attr(feature = "serde", derive(Serialize, Deserialize))]`。
- **C-COLLECT**：集合实现 `FromIterator` 与 `Extend` 以配合 `collect()`。
- **C-SEND-SYNC**：含裸指针的类型用编译期断言测试守护 `Send`/`Sync` 状态：`fn assert_send<T: Send>() {}`。
- **C-METHOD / C-OVERLOAD / C-SMART-PTR**：有明确接收者就做成方法；运算符重载不得出人意料；智能指针不加固有方法（防与内层方法冲突）。

## 项目布局约定

Cargo 官方约定（见 project-layout 文档）：

```text
.
├── Cargo.toml      # 包清单位于根
├── Cargo.lock
├── src/
│   ├── lib.rs      # 默认库入口
│   ├── main.rs     # 默认可执行入口
│   └── bin/        # 额外可执行：foo.rs 或多文件 foo/main.rs
├── benches/        # 基准测试
├── examples/       # 示例（cargo run --example simple）
└── tests/          # 集成测试（每个 .rs 编译为独立 crate）
```

- 多文件的 bin/example/bench/test 目标：子目录内放 `main.rs` 加模块文件，目标名取目录名。
- 命名约定：bin/example/bench/test 目标用 `kebab-case`，其内部模块遵循 `snake_case`。
- 模块文件布局：2018 edition 起优先 `foo.rs` + `foo/` 子目录形式而非 `foo/mod.rs`。
- 单元测试放同文件 `#[cfg(test)] mod tests`；集成测试放 `tests/`（只能访问公开 API）。
- `Cargo.toml` 元数据齐全（C-METADATA）：`authors`、`description`、`license`、`repository`、`keywords`、`categories`。

## AI 常见反模式

### 1. 用 `.clone()` 糊住借用检查器（官方反模式）

AI 遇到 borrow 错误最常见的"修复"是克隆，导致数据不同步且掩盖设计问题。

```rust
// ✗：克隆只为消除编译错误
let y = &mut (x.clone());
println!("{x}");
// ✓：重构所有权——缩小借用作用域、重排操作、或明确使用 Rc/Arc（其 clone 只增引用计数）
let y = &mut x;
*y += 1;
println!("{x}");
```

判断标准：如果删掉某个 `.clone()` 会报借用错而加上能过，先怀疑是此反模式。`cargo clippy` 可检出部分不必要 clone（如 `clone_on_copy`）。

### 2. 库代码与文档示例中滥用 `.unwrap()`/`.expect()`

```rust
// ✗（库函数与 doc 示例中）
let v = serde_json::from_str(s).unwrap();
// ✓：传播错误
let v = serde_json::from_str(s)?;
```

unwrap 应是调用者有意识的决定；CI 中可对库代码启用 `unwrap_used = "deny"`（restriction lint，按需启用）。

### 3. `get_` 前缀 getter 与布尔参数（命名移植自 Java/Python）

见命名规范 C-GETTER 与 C-CUSTOM-TYPE：AI 常生成 `get_name()`、`set_flag(true)` 式接口，在 Rust 中即非惯用。

### 4. 直接实现 `Into` 而非 `From`

见 C-CONV-TRAITS：AI 生成 `impl Into<X> for Y` 违反官方明确禁令，且丢失 `TryFrom` 一致性。

### 5. 参数类型用 `&String` / `&Vec<T>` / `&Box<T>`

```rust
// ✗
fn greet(name: &String) {}
fn total(xs: &Vec<i32>) {}
// ✓：接收切片/借用，调用面更宽（String/&str、Vec/数组字面量均可传入）
fn greet(name: &str) {}
fn total(xs: &[i32]) {}
```

Clippy `ptr_arg` / `borrowed_box` 可自动检出。

### 6. 手写 `match` 重造 `Option`/`Result` 组合子

```rust
// ✗
match opt {
    Some(x) => Some(x + 1),
    None => None,
}
// ✓
opt.map(|x| x + 1)
```

Clippy 的 `manual_map`、`bind_instead_of_map`（`and_then(|x| Some(y))` 应为 `map`）、`bool_comparison`（`if x == true`）等 style/complexity lint 均针对此类 AI 高频冗余。

### 7. 在代码里写 `#![deny(warnings)]`（官方反模式）

新 rustc/Clippy 版本引入新警告即断构建，丧失 Rust 的稳定性红利。

```rust
// ✗：写死在源码里
#![deny(warnings)]
```

```bash
# ✓：构建设置与代码解耦，在 CI 中控制
RUSTFLAGS="-D warnings" cargo build
```

### 8. 返回 `()` 作错误类型 / 公共类型缺 `Debug`

见 C-GOOD-ERR 与 C-DEBUG：AI 常生成 `Result<T, ()>` 和无 `#[derive(Debug)]` 的公共结构体，两者均被官方指南点名禁止。

## Lint 工具链

- **rustfmt**：官方格式化器，实现 Rust Style Guide 默认风格（4 空格、行宽 100、块缩进优于可视缩进、换行列表加尾随逗号）。检查命令 `cargo fmt --all -- --check`。最小配置 `rustfmt.toml`：

  ```toml
  edition = "2021"
  max_width = 100
  ```

- **Clippy**：官方 lint 集（828 条），默认启用 correctness(deny)/suspicious/style/complexity/perf；pedantic/nursery/restriction/cargo 默认 allow 需按需开启，**restriction 类禁止整类启用**（lint 间可能互相矛盾）。检查命令 `cargo clippy --all-targets --all-features -- -D warnings`。推荐配置放 `Cargo.toml`（rustc 1.74+）：

  ```toml
  [lints.rust]
  missing_docs = "warn"
  unsafe_code = "forbid"

  [lints.clippy]
  pedantic = { level = "warn", priority = -1 }
  unwrap_used = "deny"   # 仅库代码；bin 通常保留 allow
  ```

  个别 lint 的阈值配置（如 `too-many-arguments-threshold`）放 `clippy.toml`。

- **cargo doc / rustdoc**：生成文档并校验 intra-doc 链接；doc 注释中的 ```` ``` ```` 示例由 `cargo test` 作为 doctest 实际编译运行——示例代码因此必须能通过编译（C-EXAMPLE）。命令 `cargo doc --no-deps --document-private-items`。
- **CI 最小组合**：

  ```bash
  cargo fmt --all -- --check
  cargo clippy --all-targets --all-features -- -D warnings
  cargo test --all-features        # 含 doctest
  cargo doc --no-deps
  ```
