# Java 语言规范与惯用法

> 本文件是 language-conventions skill 的 Java 参考。编写或审查 Java 代码前通读本文件；规则提炼自下列已验证的权威文档。

## 权威文档

- [Google Java Style Guide](https://google.github.io/styleguide/javaguide.html) — Google 官方 Java 编码标准，现行有效；以"可由人或工具强制执行"的硬性规则为主（引用为 "Google §N"）。
- [JLS §6.1 Declarations — Naming Conventions](https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html#jls-6.1) — Java 语言规范（SE 21）内置的命名惯例，语言级权威，现行有效。
- *Effective Java, 3rd Edition*（Joshua Bloch, Addison-Wesley 2018）— 书籍，无官方在线版；Java 社区事实上的最佳实践集，按条目号引用（"EJ Item N"）。
- [Oracle Code Conventions for Java (1999)](https://www.oracle.com/java/technologies/javase/codeconventions-contents.html) — Sun/Oracle 1999-04-20 修订版，**已归档仅供历史参照**（页面自述 "for Archive Purposes Only"），与现代实践冲突时以 Google 风格为准。

## 命名规范

**包名**：全小写字母+数字，无下划线、无驼峰；词直接拼接（Google §5.2.1，JLS §6.1 要求用反转域名保证唯一性）。

```java
package com.example.deepspace;   // ✓
package com.example.deepSpace;   // ✗ 驼峰
package com.example.deep_space;  // ✗ 下划线
```

**类名**：UpperCamelCase，名词或名词短语；接口可用形容词（Google §5.2.2，JLS §6.1）。

```java
class ImmutableList {}     // ✓
interface Readable {}      // ✓ 接口可为形容词
class immutableList {}     // ✗
```

**方法名**：lowerCamelCase，动词或动词短语；JUnit 测试方法可用下划线分隔逻辑段（Google §5.2.3）。JLS §6.1 的补充惯例：属性访问 `getV`/`setV`，布尔判断 `isV`，类型转换 `toF`（如 `toString`），长度用 `length`。

```java
void sendMessage() {}                       // ✓
boolean isInterrupted() { return false; }   // ✓ JLS 惯例
void transferMoney_deductsFromSource() {}   // ✓ 测试方法可用下划线
void SendMessage() {}                       // ✗
```

**常量**：UPPER_SNAKE_CASE，但仅当它是 `static final` 且内容**深度不可变**、方法无副作用时才算常量（Google §5.2.4）。"打算不改"不算数。

```java
static final int MAX_RETRIES = 5;                                   // ✓
static final ImmutableList<String> NAMES = ImmutableList.of("Ed");  // ✓
static final Set<String> MUTABLE_SET = new HashSet<>();             // ✗ 可变对象不是常量，应写 mutableSet
static final Logger LOGGER = Logger.getLogger(Foo.class.getName()); // ✗ Logger 可变，应写 logger
final String nonStatic = "x";                                       // 非常量（非 static），用 lowerCamelCase
```

**其余标识符**（Google §5.2.5–5.2.8）：

- 非常量字段、参数、局部变量一律 lowerCamelCase；局部变量即使 `final` 也不是常量，禁用 UPPER_SNAKE_CASE。
- public 方法避免单字符参数名。
- 类型参数：单个大写字母（容器元素 `E`，Map 用 `K`/`V`，异常 `X`，一般类型 `T`，多个相邻用 `S`/`T2`），或类名风格加 `T` 后缀（`RequestT`）。
- 禁用匈牙利式前后缀：`mName`、`s_name`、`kName`、`name_` 均违规（Google §5.1）。

**缩写词按普通单词处理**（Google §5.3）：先全小写再按词首大写，原始大小写基本忽略。

```java
class XmlHttpRequest {}     // ✓
String newCustomerId;       // ✓
class XMLHTTPRequest {}     // ✗
String newCustomerID;       // ✗
```

## 错误处理惯用法

**异常只用于异常情况，不做控制流**（EJ Item 69）：

```java
// ✗ 用异常控制流程
try { for (int i = 0; ; i++) range[i].climb(); }
catch (ArrayIndexOutOfBoundsException e) {}
// ✓ 用正常终止条件
for (Mountain m : range) { m.climb(); }
```

**可恢复条件用 checked exception，编程错误用 unchecked（runtime）**（EJ Item 70）；**优先复用标准异常**（EJ Item 72）：`IllegalArgumentException`（参数错误）、`IllegalStateException`（对象状态不允许）、`NullPointerException`、`IndexOutOfBoundsException`、`UnsupportedOperationException`。不要抛裸 `Exception`/`RuntimeException`/`Throwable`。

**绝不吞异常**（Google §6.2，EJ Item 77）：catch 块要么记录、要么处理、要么重抛（认为"不可能发生"时包装为 `AssertionError`）；确实可以不作为时必须写注释说明理由。

```java
try {
  return handleNumericResponse(Integer.parseInt(response));
} catch (NumberFormatException e) {
  // 不是数字，正常，按文本处理
}
return handleTextResponse(response);   // ✓ 空处理有注释
// ✗ catch (Exception e) {} —— 静默吞掉
// ✗ catch (Exception e) { e.printStackTrace(); } —— 打印后继续等于吞掉
```

**try-with-resources 优先于 try-finally**（EJ Item 9），资源必须实现 `AutoCloseable`：

```java
static String firstLineOfFile(String path) throws IOException {
  try (BufferedReader br = Files.newBufferedReader(Path.of(path))) {
    return br.readLine();
  }
}  // ✓ 自动关闭，异常抑制语义正确
```

**其余硬性规则**：

- 恢复中断状态：捕获 `InterruptedException` 后不处理时必须 `Thread.currentThread().interrupt()`，不能静默继续。
- 异常细节消息包含导致失败的参数值（EJ Item 75）：`throw new IndexOutOfBoundsException(lower + ".." + upper + ", size=" + size)`。
- 低层异常向上传播时包装为与当前抽象层对应的异常（EJ Item 73），并用构造器传 cause 保留异常链。

## API/类型设计惯用法

**最小化可访问性与可变性**（EJ Items 15–17）：成员默认 `private`；公有类不暴露公有字段；类尽量做成不可变（字段 `private final`，无 setter，构造时完成校验）。

```java
// ✗ AI 常写的"全暴露"风格
public class Point { public double x, y; }
// ✓
public final class Point {
  private final double x;
  private final double y;
  public Point(double x, double y) { this.x = x; this.y = y; }
  public double x() { return x; }
  public double y() { return y; }
}
```

**防御性拷贝**（EJ Item 50）：getter 返回内部可变对象/数组的引用会破坏封装。

```java
// ✗ 调用方可改内部状态
public List<String> tags() { return tags; }
// ✓
public List<String> tags() { return List.copyOf(tags); }
```

**返回空集合/空数组，不返回 null**（EJ Item 54）；**可能无值的返回值用 `Optional<T>`，字段和参数不用 Optional**（EJ Item 55）：

```java
public List<Cheese> inStock() { return stock.isEmpty() ? List.of() : new ArrayList<>(stock); } // ✓
public Optional<User> findById(long id) { ... }   // ✓ 返回值
public List<Cheese> inStock() { return null; }    // ✗ 强迫调用方判空
```

**其他可检查规则**：

- `@Override` 只要合法就必须标注（Google §6.1），含实现接口方法、record 显式 accessor。
- static 成员用类名限定，不用实例表达式：`Foo.aStaticMethod()` ✓，`aFoo.aStaticMethod()` ✗（Google §6.3）。
- 禁止重写 `Object.finalize`（Google §6.4，EJ Item 8）。
- 构造器/方法开头校验参数：`Objects.requireNonNull(x, "x")`、`if (n < 0) throw new IllegalArgumentException(...)`（EJ Item 49）。
- 同名重载方法/构造器必须连续放置，中间不插其他成员（Google §3.4.2.1）。
- 覆盖 `equals` 必须同时覆盖 `hashCode`（EJ Item 11），`equals` 用 `instanceof` 判型，不覆盖时别乱写。
- 不用原生态类型：`List<String>` ✓，`List` ✗（EJ Item 26）。
- 货币/精确计算用 `BigDecimal` 或整型最小单位，不用 `float`/`double`（EJ Item 60）。
- 基本类型优先于装箱类型，避免无意自动装箱（EJ Item 61）。
- 日期时间只用 `java.time`（`Instant`/`LocalDate`/`ZonedDateTime`），不用 `Date`/`Calendar`。
- 接口只用于定义类型，不写"常量接口"（一堆 `static final` 字段的接口）；常量放进关联类或用枚举（EJ Item 22）。
- 修饰符按 JLS 推荐顺序：`public protected private abstract default static final sealed non-sealed transient volatile synchronized native strictfp`（Google §4.8.7）。
- long 字面量用大写 `L`：`3000000000L`，禁小写 `l`（Google §4.8.8）。
- 数组声明方括号跟类型：`String[] args` ✓，`String args[]` ✗（Google §4.8.3.2）。
- 每个 switch 必须穷尽（必要时加空 `default`）；旧式 switch 穿透必须写 `// fall through` 注释（Google §4.8.4）。
- 局部变量靠近首次使用处声明，不在块首集中声明（Google §4.8.2.2）。

## 项目布局约定

- **目录结构**（Maven/Gradle 标准布局）：`src/main/java/`、`src/main/resources/`、`src/test/java/`、`src/test/resources/`；包目录路径与包名一一对应（`com.example.foo` → `com/example/foo/`）。
- **一个文件恰好一个顶级类**，文件名 = 顶级类名（大小写敏感）+ `.java`（Google §2.1、§3.4.1）。
- **文件结构固定顺序**：license → package 声明（必须有）→ import → 顶级类，各节之间恰好一个空行（Google §3）。
- **import 规则**（Google §3.3）：禁通配符（`import java.util.*` ✗）；不折行；static import 一组在前、普通 import 一组在后，组间一个空行，组内按 ASCII 排序；static 嵌套类用普通 import。
- **包级文档**放 `package-info.java`。
- 测试类以 `Test` 结尾：测单个类时 `HashImplTest`，集成测试如 `HashIntegrationTest`（Google §5.2.2）。
- 类成员按某种**逻辑顺序**组织（维护者能解释），不是"按添加时间堆在末尾"（Google §3.4.2）。
- 格式基线：缩进 +2 空格、续行至少 +4、列宽 100、K&R 花括号、单行 `if` 也要花括号、UTF-8 编码（Google §4）；这些交给 google-java-format 自动执行，不手工纠结。

## AI 常见反模式

**1. 吞异常 / printStackTrace 了事** — 见"错误处理"节，Google §6.2 与 EJ Item 77 双重禁止。

**2. 手动关资源而不用 try-with-resources**：

```java
// ✗
BufferedReader br = Files.newBufferedReader(path);
try { return br.readLine(); } finally { br.close(); }
// ✓
try (BufferedReader br = Files.newBufferedReader(path)) { return br.readLine(); }
```

**3. 无校验的 setter/getter 直通 + 可变内部状态泄漏**（EJ Items 49/50）：

```java
public void setAge(int age) { this.age = age; }                     // ✗ 负数也收
public Date getBirthDate() { return birthDate; }                    // ✗ 引用泄漏
public void setAge(int age) {                                       // ✓
  if (age < 0) { throw new IllegalArgumentException("age=" + age); }
  this.age = age;
}
public Date getBirthDate() { return (Date) birthDate.clone(); }     // ✓
```

**4. 返回值滥用 null 与裸 Optional 字段**：返回 `Optional` 或空集合，见 EJ Items 54/55。

**5. 字符串 `==` 比较**：

```java
if (name == "admin") { ... }          // ✗ 比较引用
if ("admin".equals(name)) { ... }     // ✓ 常量在前顺便防 NPE
```

**6. 装箱类型当默认 + 循环里字符串 `+` 拼接**（EJ Items 61/63）：

```java
Long sum = 0L; for (long i = 0; i < n; i++) { sum += i; }  // ✗ 每次装箱
long sum = 0L; for (long i = 0; i < n; i++) { sum += i; }  // ✓
String s = ""; for (String x : items) { s += x; }          // ✗ O(n²)
String s = String.join("", items);                         // ✓ 或用 StringBuilder
```

**7. 缺 `@Override` 却"自以为覆盖"**——AI 常写 `public boolean equals(MyClass o)`（重载而非覆盖，类型错误时静默失效）。`@Override` 让编译器抓住签名笔误，必须加（Google §6.1）。

**8. 误用 UPPER_SNAKE_CASE**：给 `static final Logger`、可变集合常量起全大写名；Google §5.2.4 明确 Logger 与可变对象不是常量，应写 `logger`。

**9. 通配符 import / 混乱 import 顺序**（Google §3.3 禁止，checkstyle `AvoidStarImport` 可查）。

**10. 抛/捕获过宽类型**：`throws Exception`、`catch (Throwable t)`。应精确到具体异常类型，checked 只声明真正可能恢复的那些（EJ Items 70/72）。

**11. 用过时 API**：`new Date()`、`Hashtable`、`Vector`、`StringBuffer`、`new Integer(5)`（构造器已 deprecated for removal）。用 `java.time`、`HashMap`、`ArrayList`、`Integer.valueOf`。

**12. 无意义 Javadoc**：`/** Gets the name. */ String getName()` 属冗余；自解释成员可省略 Javadoc，写就写信息量（Google §7.3.1）。同时注意 Javadoc 首段是名词/动词短语片段，不是 `This method returns...`（Google §7.2）。

## Lint 工具链

- **[google-java-format](https://github.com/google/google-java-format)** — Google 风格格式化器，零可配置（刻意设计），强制 §4 全部格式规则并整理 import。CLI：`java -jar google-java-format-<ver>-all-deps.jar --replace $(git ls-files '*.java')`；`--dry-run --set-exit-if-changed` 用于 CI 校验。
- **[Spotless](https://github.com/diffplug/spotless)** — 把格式化器接进 Gradle/Maven 构建，含 `ratchetFrom`（只检查改动文件）。Gradle 最小配置：
  ```gradle
  plugins { id 'java'; id 'com.diffplug.spotless' version '<latest>' }
  spotless { java { googleJavaFormat() } }
  ```
  CI：`./gradlew spotlessCheck`（Maven：`mvn spotless:check`）。
- **[Checkstyle](https://checkstyle.org/)** — 可配置风格/设计检查，发行包内置 `google_checks.xml`（Google 风格全集）。CLI 最小用法：`java -jar checkstyle-<ver>-all.jar -c /google_checks.xml src/main/java`；单条规则示例：`<module name="AvoidStarImport"/>`。
- **[Error Prone](https://errorprone.info/)** — 挂进 javac 的编译期 bug 模式检查（500+ 模式），把常见错误变成编译错误，Google 内部构建标配。javac 接入：
  ```bash
  javac -XDcompilePolicy=simple \
    -processorpath error_prone_core-<ver>-with-dependencies.jar \
    '-Xplugin:ErrorProne' ...
  ```
  （Maven/Gradle/Bazel 均有插件。）
- **[SpotBugs](https://spotbugs.github.io/)** — FindBugs 的社区续作，字节码级静态分析，400+ bug 模式（空指针、资源泄漏、错误 equals 等）。Maven：`com.github.spotbugs:spotbugs-maven-plugin`，CI 命令 `mvn spotbugs:check`。
- **[PMD](https://pmd.github.io/)** — 源码级规则集（未用变量、空 catch、圈复杂度等）+ CPD 复制粘贴检测。最小 CLI（v7.26.0 发布页示例）：`pmd check -d src -R rulesets/java/quickstart.xml -f text`。
