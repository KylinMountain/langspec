# Go 语言规范与惯用法

> 本文件是 language-conventions skill 的 Go 参考。编写或审查 Go 代码前通读本文件；规则提炼自下列已验证的权威文档。

面向 AI 编码代理的 Go 惯例汇总。✓/✗ 为例行/反例。

## 权威文档

| 文档 | 已验证 URL | 地位/状态 |
|---|---|---|
| Effective Go | https://go.dev/doc/effective_go | 官方。页首自述写于 2009 年、不再积极更新（不含泛型/modules），仍是核心语言惯例基线 |
| Go Code Review Comments | https://go.dev/wiki/CodeReviewComments | 官方 wiki。自我定位为 Effective Go 的补充，是 code review 意见的"简写清单" |
| Go Doc Comments | https://go.dev/doc/comment | 官方。doc comment 语法与惯例的规范（Go 1.19+ gofmt 会重排 doc comment） |
| Google Go Style Guide | https://google.github.io/styleguide/go/guide | Google 官方 Go 风格指南，文档自标 **normative and canonical** |
| Google Go Style Decisions | https://google.github.io/styleguide/go/decisions | 上者的配套，normative 但非 canonical、从属于 guide；命名细节主要在此 |
| Google Go Best Practices | https://google.github.io/styleguide/go/best-practices | 同系列辅助文档，自标非 normative 非 canonical |
| Uber Go Style Guide | https://github.com/uber-go/guide | Uber 企业规范，扩展 Effective Go / CodeReviewComments，第三方中引用最广（原始 markdown: raw.githubusercontent.com/uber-go/guide/master/style.md） |
| golang-standards/project-layout | https://github.com/golang-standards/project-layout | 社区布局惯例集，README 明确声明**非 Go 官方标准** |
| golangci-lint | https://golangci-lint.run/ | 主流 lint 聚合器官网 |

## 命名规范

1. **MixedCaps，不用下划线/全大写**——即使与其他语言惯例冲突（Google guide 的 normative 条目；CRC "Mixed Caps"）。
```go
const MAX_LENGTH = 100   // ✗
var user_name string     // ✗
const maxLength = 100    // ✓ 未导出常量也不用 MAX_LENGTH
```
2. **首字母缩写词大小写一致**：URL、ID、HTTP 全大写或全小写，禁止 Url/Id（CRC "Initialisms"；Google decisions 给出对照表：`xmlAPI`/`XMLAPI`、`appID`、`ServeHTTP`）。
```go
func ServeHttp(w, r)     // ✗
var appId string         // ✗
func ServeHTTP(w, r)     // ✓
var appID string         // ✓
```
3. **包名**：全小写单词、无下划线无 mixedCaps、尽量短；包名 = 源目录基名（`encoding/base64` 的包名是 `base64`）。禁用无意义包名 `util`/`common`/`misc`/`api`/`types`/`helpers`（Effective Go；CRC "Package Names"；Google decisions）。
4. **不结巴（no stutter）**：导出名不重复包名，使用方永远以 `pkg.Name` 引用（Effective Go；CRC；Google decisions "Repetition"）。
```go
type ChubbyFile struct{}  // ✗ chubby.ChubbyFile
func NewWidget() *Widget  // ✗ widget.NewWidget
type File struct{}        // ✓ chubby.File
func New() *Widget        // ✓ 包只导出一个类型时构造函数叫 New
```
5. **Getter 不带 Get 前缀**；setter 用 Set 前缀（Effective Go "Getters"；Google decisions）。
```go
func (o *Obj) GetOwner() string  // ✗
func (o *Obj) Owner() string     // ✓
func (o *Obj) SetOwner(u string) // ✓
```
6. **单方法接口用 -er 后缀**（`Reader`/`Writer`/`Stringer`）；与知名接口同义的方法沿用同名同签名——字符串转换叫 `String` 不叫 `ToString`（Effective Go "Interface names"）。
7. **变量名长度与作用域成正比**（CRC "Variable Names"；Google decisions：小作用域 1–7 行用短名）。receiver 一两个字母即可。
```go
for sliceIndex, item := range items { _ = sliceIndex; _ = item } // ✗
for i, item := range items { _, _ = i, item }                    // ✓
```
8. **Receiver 名**：类型缩写 1–2 字母、同一类型所有方法保持一致；禁用 `this`/`self`/`me`（CRC "Receiver Names"；Google decisions）。
```go
func (this *Client) Get() {}  // ✗
func (c *Client) Get() {}     // ✓（其他方法也用 c，不要换 cl）
```
9. **常量按角色而非值命名**；禁止 `k` 前缀匈牙利风（Google decisions "Constant names"）。
```go
const Twelve = 12         // ✗
const kMaxBufferSize = 64 // ✗
const maxPacketSize = 512 // ✓
```
10. **错误命名**：哨兵错误变量 `Err`/`err` 前缀，自定义错误类型 `Error` 后缀（Uber "Error Naming"）。
```go
var ErrNotFound = errors.New("not found")
type NotFoundError struct{ File string }
```
11. **Doc comment**：每个导出顶层名字必须有；以被描述对象名字开头、完整句子、句号结尾（Go Doc Comments；CRC "Comment Sentences"/"Doc Comments"）。包注释紧邻 `package` 语句无空行、以 `Package x` 开头、多文件包只写一处；返回 bool 的函数用 "reports whether"；类型的并发安全性与零值含义要写明。
```go
// Request represents a request to run a command.  // ✓
type Request struct{}
// handles requests.                               // ✗ 不以名字开头、非完整句
```

## 错误处理惯用法

1. **error 永远是最后一个返回值**；不用 in-band 错误值（-1/""/null 表失败）。无需解释时用 `(v, ok)` 布尔（CRC "In-Band Errors"）。
2. **禁止用 `_` 丢弃 error**：处理、返回，或真正例外时 panic（CRC "Handle Errors"；Google decisions 要求确需忽略时写注释说明为何安全，如 `bytes.Buffer.Write`）。
3. **守卫式缩进（indent error flow）**：错误分支缩进并提前 return，正常路径保持最小缩进，不挂 else（CRC "Indent Error Flow"）。
```go
if err != nil {          // ✗
    return err
} else {
    use(f)
}
f, err := os.Open(name)  // ✓
if err != nil {
    return err
}
use(f)
```
4. **错误字符串小写开头、无结尾标点**（专有名词/缩写除外），因为错误会嵌入其他消息中输出（CRC "Error Strings"）。
```go
fmt.Errorf("Something bad.") // ✗
fmt.Errorf("something bad")  // ✓
```
5. **错误构造按需求选型**（Uber "Error Types" 决策表）：不需匹配+静态消息→`errors.New`；不需匹配+动态→`fmt.Errorf`；需要 `errors.Is` 匹配→导出 `var Err...`；需要 `errors.As` 提取→自定义 error 类型。导出的错误即公共 API。
6. **包装错误默认用 `%w`** 保留因果链供上游匹配；要隐藏底层错误才用 `%v`。上下文措辞省略 "failed to" 这类废话（Uber "Error Wrapping"）。
```go
return fmt.Errorf("failed to create new store: %w", err) // ✗
return fmt.Errorf("new store: %w", err)                  // ✓
```
7. **每个错误只处理一次**：log 了就降级不再 return；要 return 就 wrap 后返回，不要又 log 又 return 造成重复日志（Uber "Handle Errors Once"）。
8. **用 `errors.Is`/`errors.As` 匹配**，不用 `==` 或类型断言——包装后 `==` 永远为 false。
```go
if err == io.EOF { }        // ✗
if errors.Is(err, io.EOF) { } // ✓
```
9. **生产代码不 panic**；`os.Exit`/`log.Fatal` 只出现在 `main`，且最好一次——业务逻辑放进返回 error 的可测试函数（CRC "Don't Panic"；Uber "Exit in Main"）。
```go
func main() {
    if err := run(os.Args[1:]); err != nil {
        fmt.Fprintln(os.Stderr, err)
        os.Exit(1) // log.Fatal 不会执行 defer，注意
    }
}
func run(args []string) error { /* ... */ return nil }
```
10. **类型断言、map 查询、channel 接收用 comma-ok**；单返回值断言失败会 panic（Uber "Handle Type Assertion Failures"）。
```go
t := i.(string)            // ✗ 失败即 panic
t, ok := i.(string)        // ✓
if !ok { /* ... */ }
```
11. **导出函数返回 `error` 接口而非具体错误类型**（如 `*os.PathError`）——具体 nil 指针装入接口会变成非 nil 接口，是经典陷阱（Google decisions "Returning errors"）。

## API/类型设计惯用法

1. **接口定义在消费方，实现方返回具体类型**。禁止在实现侧"为了 mock"定义接口；接口被真实使用之前不要定义；构造函数返回具体类型（CRC "Interfaces"）。
```go
func NewThinger() Thinger  { return thinger{} } // ✗ producer 侧返回接口
func NewThinger() *Thinger { return &Thinger{} } // ✓ consumer 自行定义接口
```
2. **让零值可用**：`sync.Mutex`、`bytes.Buffer` 零值即就绪；设计自己的类型也遵循此原则（Effective Go）。
```go
mu := new(sync.Mutex) // ✗
var mu sync.Mutex     // ✓
mu.Lock()
```
3. **receiver 指针 vs 值**（CRC "Receiver Type"）：方法要改 receiver、或结构含 `sync.Mutex` 等同步字段→必须指针；receiver 是 map/func/chan 不要指针；同一类型不混用两种 receiver；拿不准用指针。
4. **不传接口的指针**；`string`、`io.Reader` 等小值类型直接传值，不要传指针（Uber "Pointers to Interfaces"；CRC "Pass Values"）。
```go
func read(r *io.Reader)  // ✗
func read(r io.Reader)   // ✓
```
5. **`context.Context` 作第一个参数**，不存进 struct（CRC "Contexts"）。
```go
func F(ctx context.Context, arg string) error // ✓
type Server struct{ ctx context.Context }      // ✗
```
6. **编译期接口合规断言**（Uber "Verify Interface Compliance"）。
```go
var _ http.Handler = (*Handler)(nil)
```
7. **结构体字面量**：跨包类型必须写字段名（字段顺序/全集不是公共 API）；省略零值字段；零值结构体用 `var`（Google decisions "Field names"/"Zero-value fields"；Uber "Initializing Structs"）。
```go
r := csv.Reader{',', '#', 4}                            // ✗
r := csv.Reader{Comma: ',', Comment: '#', FieldsPerRecord: 4} // ✓
t := Time{}                                             // ✗ 全零值时
var t Time                                              // ✓
```
8. **空切片声明用 nil**；API 不区分 nil 与空 slice，判空用 `len(s)==0` 不用 `s==nil`（CRC "Declaring Empty Slices"；Google decisions "Nil slices"）。
```go
t := []string{} // ✗（仅当 JSON 需编码成 [] 而非 null 时合理）
var t []string  // ✓
```
9. **枚举从 1 开始**，除非零值是有意义的默认（Uber "Start Enums at One"）。
```go
const (
    Add Operation = iota + 1
    Subtract
    Multiply
)
```
10. **参与序列化的结构体字段必须写 tag**，使线上契约显式化、防重构改名破坏协议（Uber "Use field tags"）。
```go
type Stock struct {
    Price int    `json:"price"`
    Name  string `json:"name"`
}
```
11. **边界处拷贝 slice/map**：存入参数或返回内部状态时先拷贝，防止调用方别名修改（Uber "Copy Slices and Maps at Boundaries"）。
12. **优先同步函数**；每个 goroutine 必须有可预期的退出时机和等待手段，禁止 fire-and-forget（CRC "Synchronous Functions"/"Goroutine Lifetimes"；Uber "Don't fire-and-forget goroutines"）。
13. **可选参数多用函数选项模式**（Uber "Functional Options"）。
```go
type Option func(*options)
func WithTimeout(d time.Duration) Option { return func(o *options) { o.timeout = d } }
func NewServer(addr string, opts ...Option) *Server { /* ... */ }
```
14. **避免可变全局变量**（用依赖注入替代）；`init()` 不做 I/O、不依赖环境、不启动 goroutine（Uber "Avoid Mutable Globals"/"Avoid init()"/"No goroutines in init()"）。
15. **导出结构体不嵌入导出类型**（泄漏实现、阻碍演进）；mutex 作字段而非嵌入（Uber "Avoid Embedding Types in Public Structs"/"Zero-value Mutexes"）。
```go
type SMap struct {     // ✗ 嵌入后 Lock/Unlock 成了公共 API
    sync.Mutex
    data map[string]string
}
type SMap struct {     // ✓
    mu   sync.Mutex
    data map[string]string
}
```
16. **格式化打印给类型定义 `String() string`**，且 `String` 内不得用 `%s`/`%v` 打印接收者自身（无限递归；先 `string(m)` 转换）（Effective Go "Printing"）。

## 项目布局约定

Go **没有官方布局标准**（project-layout README 自述非官方，且声明小项目/PoC 用它是 overkill）。社区通行惯例：

- 以 `go.mod` 为根；小项目一个 `main.go` + `go.mod` 即可。
- `cmd/<app>/`：可执行入口，目录名 = 二进制名；`main` 保持薄，只做 import 和调用。
- `internal/`：私有代码，Go 编译器**强制**外部模块无法 import（这是唯一被编译器特殊对待的目录名）。
- `pkg/`：可供外部 import 的库代码（惯例，社区有争议，非必须）。
- 不要建 `src/` 目录（Java 习惯）；`vendor/` 由 `go mod vendor` 生成，库项目不提交 vendor。
- 一个目录一个包，包名 = 目录基名。
- 测试与源码同目录 `foo_test.go`；黑盒测试（只测导出 API）放 `package foo_test`；测试数据放 `testdata/`（go 工具链自动忽略），以 `.`/`_` 开头的文件目录同样被忽略。
- import 分组：标准库第一组，空行分隔其余组，`goimports` 自动完成；`import _` 副作用导入只出现在 main 包和测试；除循环依赖的测试外禁用 `import .`（CRC "Imports"）。

## AI 常见反模式

1. **Java 式命名搬运**：getter 加 `Get`、接口叫 `IThing`、类型加 `Struct`/`Manager` 后缀、包名结巴（`user.User`）。→ 见命名规范 4/5。
2. **下划线与全大写常量**：`max_retries`、`MAX_RETRIES`、`kTimeout`。→ 一律 `maxRetries`（见命名 1/9）。
3. **丢弃错误**：`f, _ := os.Open(p)` 或 `if err != nil {}`。→ 每个 error 必须处理或返回（错误处理 2）。
4. **库代码里 panic / log.Fatal**：深层函数直接 `log.Fatal(err)`。→ 返回 error，退出只发生在 main（错误处理 9）。
5. **错误字符串大写带标点**：`fmt.Errorf("Failed to open file.")`。→ `fmt.Errorf("open file: %w", err)`（错误处理 4/6）。
6. **log-and-return 双重处理**：`log.Printf(...); return err`，上游再 log 一次。→ wrap 后返回或 log 后降级，只处理一次（错误处理 7）。
7. **`==` 比较错误**：`if err == sql.ErrNoRows`，包装后失效。→ `errors.Is`/`errors.As`（错误处理 8）。
8. **实现侧造接口/构造函数返回接口**：为 mock 在 producer 包定义 `Thinger` 接口。→ 返回具体类型，接口归消费方（API 设计 1）。
9. **return 后挂 else**：
```go
if err != nil { // ✗
    return err
} else {
    process(f)
}
```
→ 守卫式缩进（错误处理 3）。
10. **`this`/`self` receiver**。→ 1–2 字母类型缩写且全类型一致（命名 8）。
11. **跨包结构体位置初始化**：`http.Server{":8080", nil, 0, ...}`。→ 命名字段（API 设计 7）。
12. **`t := []string{}` / `make([]string, 0)` 声明空切片**。→ `var t []string`（API 设计 8）。
13. **`utils`/`helpers`/`common` 包**。→ 按领域语义命名包（命名 3）。
14. **context 存进 struct 字段**。→ 作为方法第一个参数传递（API 设计 5）。
15. **导出符号无 doc comment，或注释不以符号名开头**（`// this function ...`）。→ 完整句子以名字开头（命名 11）。
16. **可变全局配置 + `init()` 读文件/环境**。→ 显式加载函数 + 依赖注入（API 设计 14）。
17. **传 `*string`、`*io.Reader`**。→ 直接传值（API 设计 4）。
18. **用 `math/rand` 生成密钥/token**（即使 `time.Now` 种子也只有极少熵）。→ `crypto/rand`，要文本用 `crypto/rand.Text()`（CRC "Crypto Rand"）。

## Lint 工具链

- **gofmt**：官方格式化唯一标准，"几乎所有 Go 代码都遵守"（CRC）。tab 缩进、无行宽限制。CI：`test -z "$(gofmt -l .)"`；修复 `gofmt -w .`
- **goimports**：gofmt 超集，自动增删 import 并分组（标准库第一组）。`golang.org/x/tools/cmd/goimports`，编辑器保存时运行。
- **go vet**：官方可疑构造检查（Printf 参数不匹配、shadow 内建名等）。`go vet ./...`
- **staticcheck**：`golint` 废弃后的事实标准静态分析器（project-layout README 亦推荐）。检查族：SA（bug）、S（简化）、ST（风格：ST1000 包注释、ST1003 命名、ST1020 等 doc comment 规则）、QF。`staticcheck ./...`
- **golangci-lint**：聚合器，单命令跑 vet/staticcheck/errcheck/revive 等数十种 linter。
- **revive**：golint 的可配置继任者，覆盖 `exported`（doc comment）、`package-comments`、`var-naming` 等风格规则。

最小 `.golangci.yml`（v2 格式；default: standard 已含 errcheck/govet/ineffassign/staticcheck/unused）：

```yaml
version: "2"
linters:
  default: standard
  enable:
    - revive
formatters:
  enable:
    - gofmt
    - goimports
```

CI 命令序列：

```bash
test -z "$(gofmt -l .)" && go vet ./... && staticcheck ./... && golangci-lint run ./...
```
