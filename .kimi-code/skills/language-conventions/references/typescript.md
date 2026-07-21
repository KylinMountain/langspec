# TypeScript 语言规范与惯用法

> 本文件是 language-conventions skill 的 TypeScript 参考。编写或审查 TypeScript 代码前通读本文件；规则提炼自下列已验证的权威文档。

## 权威文档

- **Google TypeScript Style Guide** — https://google.github.io/styleguide/tsguide.html — Google 官方公开版（内部指南的删节版，志愿者按需推送更新）。本文命名、类、函数、类型系统、禁用特性等规则主要来自此，已完整通读。
- **TypeScript Handbook** — https://www.typescriptlang.org/docs/handbook/intro.html — 官方手册入口；类型收窄见 https://www.typescriptlang.org/docs/handbook/2/narrowing.html 。
- **Do's and Don'ts（Declaration Files）** — https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html — 官方 API 类型设计准则，同样适用于普通源码。
- **typescript-eslint Rules** — https://typescript-eslint.io/rules/ — 官方规则索引（100+ 条），标注了 ✅ recommended / 🔒 strict / 🎨 stylistic / 💭 需类型信息。
- **typescript-eslint Getting Started / Typed Linting** — https://typescript-eslint.io/getting-started/ 及 https://typescript-eslint.io/getting-started/typed-linting — flat config 与类型感知 lint 的官方配置方法。
- **tsconfig 参考** — https://www.typescriptlang.org/tsconfig — 已核实 `noUncheckedIndexedAccess`、`exactOptionalPropertyTypes`、`verbatimModuleSyntax`、`noImplicitOverride` 等选项存在。
- **Prettier 配置文档** — https://prettier.io/docs/configuration — 官方格式化器。
- **Biome 上手文档** — https://biomejs.dev/guides/getting-started/ — formatter+linter 一体工具，官方站。

## 命名规范

- 大小写分工：`class / interface / type / enum / decorator / 类型参数 / TSX 组件` 用 `UpperCamelCase`；`变量 / 参数 / 函数 / 方法 / 属性 / module alias` 用 `lowerCamelCase`；仅**模块级**不可变常量（含 enum 值、static readonly）用 `CONSTANT_CASE`。

```ts
const MAX_RETRY_COUNT = 3;                 // ✓ 模块级常量
class UserService { private static readonly TIMEOUT_MS = 500; }  // ✓
function fetchData(userId: string) { const resultCount = 0; }    // ✓ 函数内局部量用 lowerCamelCase
const maxRetryCount = 3;                   // ✗ 模块级常量应 CONSTANT_CASE
const MAXRETRYCOUNT = 3;                   // ✗ 单词边界缺失
```

- 接口名**不加 `I` 前缀**（除非所在环境有此惯例）；名字应表达接口存在的理由。

```ts
interface TodoItemStorage { ... }   // ✓ 表达用途
class TodoItem implements TodoItemStorage { ... }
interface ITodoItem { ... }         // ✗ Hungarian 式前缀
```

- 缩写当单词处理：`loadHttpUrl` ✓，`loadHTTPURL` ✗；`customerId` ✓，`customerID` ✗。
- 禁止用类型信息装饰名字：无 `opt_` 前缀、无匈牙利命名、**禁止前导/尾随下划线**（连单独的 `_` 也不行，未使用参数靠解构留空）。

```ts
function onReady(opt_callback?: () => void) {}  // ✗
function onReady(callback?: () => void) {}      // ✓
class A { private count_ = 0; }                 // ✗ 尾随下划线
const [a, , b] = [1, 5, 10];                    // ✓ 未用元素留空，而非 `const [a, _, b]`
```

- 名字必须描述性：作用域 ≤10 行才允许短名。`errorCount`、`referrerUrl` ✓；`n`、`nErr`、`cstmrId`（删字母式缩写）、`wgcConnections`（组内黑话）✗。
- 标识符只用 ASCII 字母、数字、下划线（常量和测试名）与极少量 `$`（Observable 后缀 `$` 是可选社区惯例）；测试方法名允许结构化下划线 `testX_whenY_doesZ()`。
- 文件名用 `snake_case`；namespace import 用 lowerCamelCase，两者大小写不一致是正常的：`import * as fooBar from './foo_bar';` ✓。

## 错误处理惯用法

- `strict` 下 `catch` 变量类型是 `unknown`（`useUnknownInCatchVariables`），**必须先收窄再使用**。

```ts
try { await save(); } catch (e) {
  console.error(e.message);  // ✗ TS18046: e is of type 'unknown'
}
try { await save(); } catch (e) {
  if (e instanceof Error) console.error(e.message);  // ✓
  else throw e;                                      // ✓ 非 Error 重新抛出，不吞
}
```

- 只 `throw Error` 及其子类；Promise reject 同理（`@typescript-eslint/only-throw-error`、`prefer-promise-reject-errors`）。

```ts
throw 'not found';                    // ✗ 字符串无 stack，无法 instanceof
throw new NotFoundError(id);          // ✓
Promise.reject(new Error('boom'));    // ✓
```

- 自定义错误：`class NotFoundError extends Error {}`，需要机器可判别的错误码时用 discriminated union 返回值而非异常（库/边界层常见惯例）。
- try 块保持最小，让读者看清哪一行会抛（Google: keep try blocks focused）：`let r; try { r = mayThrow(); } catch {...} use(r);`，不要把整个函数体塞进 try。
- 所有 Promise 必须被处理：`await`、`return`、`.catch()` 或显式 `void` 标记故意丢弃；由 `no-floating-promises`（需类型信息）强制。

```ts
function handler() { fetchData(); }   // ✗ 静默吞掉 rejection
async function handler() { await fetchData(); }        // ✓
function handler() { void fetchData(); }               // ✓ 显式表示"fire and forget"
```

- `async` 函数体内必须有 `await` 或返回 Promise（`require-await`）；不要 `async` 与 `.then()` 混写。

## API/类型设计惯用法

来自官方 Do's and Don'ts 与 Google 指南，全部可直接 lint/tsc 检查：

- 用小写原始类型：`string / number / boolean / symbol / object`；**永不**用 `String / Number / Boolean / Object`（装箱类型），也禁止 `new String()` 等实例化。

```ts
function reverse(s: String): String;  // ✗
function reverse(s: string): string;  // ✓
```

- 不用 `any`（迁移期除外），"不知道是什么"用 `unknown`；也不用 `{}`（任何非 nullish 值都可赋值），字典用 `Record<string, T>`。

```ts
function parse(data: any) { return data.foo; }  // ✗ 属性访问完全无检查
function parse(data: unknown) {                 // ✓
  if (typeof data === 'object' && data !== null && 'foo' in data) { ... }
}
```

- 回调返回值若被忽略，类型写 `() => void` 而非 `() => any`（防止误用返回值）。
- 回调参数**不要**标可选：传一个参数更少的回调本来就合法。`(data: unknown, elapsedTime?: number) => void` ✗ → `(data: unknown, elapsedTime: number) => void` ✓。
- 重载排序：**具体在前，笼统在后**（TS 取第一个匹配的重载）。

```ts
declare function fn(x: unknown): unknown;        // ✗ 写在前面会遮蔽后面所有重载
declare function fn(x: HTMLDivElement): string;
declare function fn(x: HTMLElement): number;
declare function fn(x: unknown): unknown;        // ✓
```

- 仅尾参不同的多个重载 → 合成可选参数；仅一个参数类型不同的重载 → 合成 union 类型。

```ts
utcOffset(b: number): Moment; utcOffset(b: string): Moment;  // ✗
utcOffset(b: number | string): Moment;                       // ✓
```

- 对象形状用 `interface` 而非 type alias（Google；性能与错误信息更好）；union/tuple/primitive 才用 `type`。不使用类型参数的泛型是错误的。
- 数组：简单元素用 `T[]` / `readonly T[]`，元素复杂（union、对象字面量）用 `Array<T>`，逐层判断。`string[]` ✓、`(string|number)[]` ✗ → `Array<string|number>` ✓。
- 对象字面量用类型标注 `: Foo`，不用 `as Foo`——标注有 excess property check，能抓住字段改名后的残留键。

```ts
const foo = { bar: 123, bam: 'x' } as Foo;  // ✗ bam 已改名 baz，不报错
const foo: Foo = { bar: 123, bam: 'x' };    // ✓ 编译错误：'bam' does not exist
```

- 类型别名**不得**内嵌 `|null` / `|undefined`；在真正使用处再加。可选字段用 `?` 而非显式 `|undefined`。

```ts
type CoffeeResponse = Latte | Americano | undefined;  // ✗
type CoffeeResponse = Latte | Americano;              // ✓
getLatte(): CoffeeResponse | undefined;               // ✓ 在使用处标注
interface Order { milk?: Milk; }                      // ✓
interface Order { milk: Milk | undefined; }           // ✗（Google 风格）
```

- 断言（`as`、`!`）不产生运行时检查，必须有显而易见的理由并配注释；优先写运行时检查（`instanceof` / type guard）。双重断言必须经由 `unknown`（`(x as unknown as Foo)`），不允许经 `any`。断言语法只用 `as`，禁用尖括号 `<Foo>x`（TSX 中还会与 JSX 冲突）。
- `const enum` 禁用（`isolatedModules` 下单文件转译会出错），用普通 `enum` 或 `as const` 对象 + union type。
- 禁止 `namespace` / `import x = require()` / `/// <reference>`，一律 ES modules。禁止 default export，全部命名导出（Google；保证导入名唯一可检索）。禁止 `export let` 可变导出，需要可变绑定就导出 getter 函数。
- 仅为类型使用的导入写 `import type {Foo}`；转出口类型写 `export type {Foo}`（`isolatedModules` / `verbatimModuleSyntax` 必需）。
- 不用类型信息装饰函数：`getFoo(): Foo | null` 就叫 `getFoo`，不要 `getFooOrNull`。
- 类：构造函数注入用 parameter property `constructor(private readonly svc: Svc) {}`；声明处直接初始化字段可省掉构造器；getter 必须纯函数无副作用；`readonly` 标记构造后不再赋值的属性；**不写多余的 `public`**，不用 `#private`（用 TS 的 `private`）。

```ts
class Foo {
  constructor(private readonly barService: BarService) {}  // ✓
}
class Foo {
  private readonly barService: BarService;                 // ✗ 手工管道
  constructor(barService: BarService) { this.barService = barService; }
}
```

- 顶层具名函数优先 `function` 声明而非 `const f = () => ...`（Google）；回调一律箭头函数，不用 `function` 表达式；箭头函数返回值若不被使用就用块体或 `void` 前缀。

## 项目布局约定

Google 指南的硬性约定：

- 源文件 UTF-8；文件内容顺序固定：版权 JSDoc → `@fileoverview` JSDoc → imports → 实现，段与段之间**恰好一个空行**。
- 同项目内文件用相对路径导入（`./foo`），限制 `../../../` 层级；常用符号用 named import，大型 API 里名字易撞时用 `import * as tableview` 命名空间导入，而不是写一排 `as` 别名。
- 只导出被外部使用的符号，最小化 API 面；文件作用域即命名空间，不要写静态容器类（`export class Container { static FOO = 1; }` ✗ → 直接 `export const FOO = 1;` ✓）。

社区通行布局（非 Google 强制，供参考）：源码 `src/`、测试并列 `test/` 或就近 `*.test.ts`；构建产物 `dist/` 不入库；`package.json` 用 `"type": "module"` + `exports` 字段声明入口；barrel 文件（`index.ts` 转出口）控制包的公开面，注意避免循环依赖。

## AI 常见反模式

按在 AI 生成 TS 代码中的出现频率排列，每条都是"语法正确但老手不会这么写"：

1. **用断言堵住编译器而不是修类型**——最常见。`as any`、`as unknown as T`、链式 `!` 满天飞。

```ts
const user = JSON.parse(raw) as User;          // ✗ 运行时形状完全未校验
(user!.profile!.address as Address).city!;     // ✗
const data: unknown = JSON.parse(raw);         // ✓
if (isUser(data)) { useUser(data); }           // ✓ 运行时 type guard
user?.profile?.address.city ?? 'unknown';      // ✓ 可选链 + ?? 
```

2. **冗余类型标注**：给可平凡推断的初始化写标注（Google 明确要求省略）。

```ts
const count: number = 0;                    // ✗
const flags: Set<string> = new Set();       // ✗
const count = 0;                            // ✓
const flags = new Set<string>();            // ✓ 空容器才需要显式泛型
```

3. **catch 里直接 `(e as Error)` 或不收窄就用**；以及空 catch / `catch { console.log(e); throw e; }` 这种纯噪音捕获。✓ 见"错误处理"节的 `instanceof` 收窄。
4. **`any` 泄漏成 public API**：`function process(data: any)`、`Promise<any>`。✓ 换 `unknown` + 收窄，或泛型 `<T>`。
5. **`||` 当默认值吞掉合法 falsy 值**；以及 `== null` / `==` 宽松比较。

```ts
const timeout = opts.timeout || 5000;   // ✗ 显式传 0 被吞
const timeout = opts.timeout ?? 5000;   // ✓ 只挡 null/undefined（prefer-nullish-coalescing）
if (a === b) { ... }                    // ✓ 永远严格相等
if (x == null) { ... }                  // 仅宽容 null/undefined 时可接受，团队须统一
```

6. **回调直传陷阱**：`['11','5','10'].map(parseInt)` → `[11, NaN, 2]`（parseInt 第二参数收到 index）。✓ `arr.map((n) => parseInt(n, 10))`，显式转发参数（Google 原例）。
7. **floating promise**：事件回调、`useEffect`、测试里 `doAsync();` 不 await 也不 catch，rejection 静默丢失。✓ `await` / `void doAsync()`，开 `no-floating-promises`。
8. **重载代替可选参数/联合类型**：AI 爱生成三四个只差尾参的重载。✓ 见"API 设计"节——能合并就合并；重载只留给返回值形状真正不同的场景。
9. **`String`/`Number`/`Boolean` 包装类型与 `new Number(5)`**。✓ 全用小写原始类型；需要强转时 `String(x)` / `Number(x)` 函数调用（Google 推荐，优于 `'' + x` / `+x`）。
10. **interface 加 `I` 前缀、私有成员加下划线**：`IService`、`private _name`、`name_` 都是 AI 从 C#/旧 JS 带过来的习惯。✓ `Service`、`private name`。
11. **`enum` 滥用或 `const enum`**：对纯字符串集合生成 `const enum`，在 `isolatedModules` 构建下直接报错；或反过来给需要类型安全的场景用裸字符串。✓ 字符串集合：`const Role = { Admin: 'admin', User: 'user' } as const; type Role = typeof Role[keyof typeof Role];`。
12. **class 当命名空间**：`export class Utils { static slugify() {...} }`。✓ 直接导出顶层函数（`no-extraneous-class`）。
13. **default export + 巨型静态类**（Google 明禁）；以及 `export let config` 可变导出。✓ 命名导出 + getter。
14. **`for...in` 遍历数组或未过滤地遍历对象**（会带出原型链键）。✓ 数组用 `for...of`，对象用 `for (const [k, v] of Object.entries(obj))`。
15. **`@ts-ignore` / `@ts-expect-error` 压制真实错误**：AI 常用来"修"难懂的类型错误。✓ 仅在确实无解处使用且必须写注释说明原因；优先 `@ts-expect-error`（错误消失时会报警，`ban-ts-comment` 可配描述必填）。
16. **写毫无用处的空构造函数 / 纯转发构造函数**：`constructor() {}` ✗ 直接删掉（`no-useless-constructor`）。
17. **可变全局单例状态**：模块级 `let cache = new Map()` 被所有导入方共享，测试无法隔离。✓ 构造函数注入或导出工厂函数。
18. **混用 async/await 与 .then() 链**，或 `async` 包一层纯同步函数。✓ 统一 async/await；同步就别标 `async`（`require-await`）。

## Lint 工具链

- **tsc**：类型检查本体，`--noEmit` 只检查不产出。最小 tsconfig：

```json
{
  "compilerOptions": {
    "target": "es2022",
    "module": "nodenext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true,
    "isolatedModules": true,
    "verbatimModuleSyntax": true,
    "skipLibCheck": true
  }
}
```

  `strict` 含 `noImplicitAny / strictNullChecks / strictBindCallApply / strictFunctionTypes / strictPropertyInitialization / useUnknownInCatchVariables / alwaysStrict`；`noUncheckedIndexedAccess` 让索引访问自动带 `|undefined`，是抓 AI 代码"数组取下标直接用"的关键开关。

- **ESLint + typescript-eslint**：JS/TS 静态检查，`recommended` 抓明显错误，`strict` 更严，`stylistic` 管风格；`*TypeChecked` 系列需类型信息，独家覆盖 `no-floating-promises`、`no-misused-promises`、`no-unsafe-assignment/call/member-access`、`restrict-template-expressions`、`require-await`。最小 flat config（`eslint.config.mjs`）：

```js
// @ts-check
import js from '@eslint/js';
import {defineConfig} from 'eslint/config';
import tseslint from 'typescript-eslint';

export default defineConfig({
  files: ['**/*.{ts,tsx}'],
  extends: [js.configs.recommended, tseslint.configs.recommendedTypeChecked],
  languageOptions: {parserOptions: {projectService: true}},
});
```

  安装：`npm i -D eslint @eslint/js typescript typescript-eslint`；运行：`npx eslint .`

- **Prettier**：纯格式化器（缩进、引号、行宽），不做逻辑检查；与 ESLint 职责分离，不要让 ESLint 管格式。配置 `.prettierrc.json`：`{"singleQuote": true, "trailingComma": "all"}`，跑 `npx prettier --check .`。
- **Biome**：formatter+linter 一体化（Rust 实现，快），可作 Prettier+ESLint 的替代；但它**没有类型感知规则**，无法替代 typescript-eslint 的 `*TypeChecked` 规则。`biome.json`：`{"linter": {"enabled": true, "rules": {"recommended": true}}}`，跑 `npx biome check .`。
- CI 最小命令链：`npx tsc --noEmit && npx eslint . && npx prettier --check .`（或 `npx biome check .` 替代后两者）。
