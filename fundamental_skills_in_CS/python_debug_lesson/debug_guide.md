# Python Debug 完全指南

> 作者：计算机老师 | 适用版本：Python 3.x | 工具：VS Code

---

## 目录

1. [什么是 Debug？](#1-什么是-debug)
2. [程序错误的三大类型](#2-程序错误的三大类型)
3. [最基础的调试方法：print 大法](#3-最基础的调试方法print-大法)
4. [Python 内置调试工具：pdb](#4-python-内置调试工具pdb)
5. [VS Code 调试器：图形化调试](#5-vs-code-调试器图形化调试)
6. [断点（Breakpoint）详解](#6-断点breakpoint详解)
7. [调试时的核心操作](#7-调试时的核心操作)
8. [查看变量与表达式](#8-查看变量与表达式)
9. [调用栈（Call Stack）](#9-调用栈call-stack)
10. [常见 Bug 模式与排查思路](#10-常见-bug-模式与排查思路)
11. [Debug 的正确心态与方法论](#11-debug-的正确心态与方法论)

---

## 1. 什么是 Debug？

**Debug（调试）** 是找到并修复程序中错误（Bug）的过程。

### 名词由来

1947 年，哈佛大学的计算机科学家 Grace Hopper 在工作日志中记录了一只飞蛾卡进继电器导致计算机故障的事件，并将其贴在日志里，旁边写道 *"First actual case of bug being found"*。从此，"Bug" 成为程序错误的代名词，消灭它的过程就叫 **Debug**。

### 为什么 Debug 是必备技能？

```
写代码 ──► 出现 Bug ──► Debug ──► 代码正常运行
  ▲                                      │
  └──────────────────────────────────────┘
              （这个循环贯穿整个编程生涯）
```

> **关键认知**：出现 Bug 不代表你水平差，每个程序员每天都在 Debug。
> 真正区分水平的，是 **Debug 的速度和方法**。

---

## 2. 程序错误的三大类型

### 2.1 语法错误（Syntax Error）

程序还没运行就报错，Python 解释器无法理解你写的代码。

```python
# ❌ 错误示例
print("Hello"   # 缺少右括号
if x = 5:       # 应该用 ==，不能用 =
def foo(        # 函数定义不完整
```

**特点**：
- 运行前就被发现
- 错误信息会指出**行号**和错误类型
- VS Code 会用红色波浪线标出

**处理方法**：仔细看报错信息，找到对应行，检查括号、冒号、缩进是否正确。

---

### 2.2 运行时错误（Runtime Error）

程序语法正确，但运行时遇到了"无法执行的操作"。

```python
# ❌ 常见运行时错误

# ZeroDivisionError：除以零
result = 10 / 0

# IndexError：下标越界
lst = [1, 2, 3]
print(lst[5])

# KeyError：字典键不存在
d = {"name": "Alice"}
print(d["age"])

# TypeError：类型不匹配
result = "100" + 100

# AttributeError：对象没有该属性
x = None
x.upper()
```

**特点**：
- 代码运行时才暴露
- Python 会打印 **Traceback**（错误堆栈）
- 错误信息非常具体，要仔细阅读

**如何读懂 Traceback？**

```
Traceback (most recent call last):         ← 固定开头，忽略
  File "main.py", line 12, in main         ← 调用链（从外到内）
    result = calculate(data)
  File "main.py", line 7, in calculate     ← 最近的调用
    return total / count                   ← 出错的那一行
ZeroDivisionError: division by zero        ← 错误类型 + 描述（最重要！）
```

> **技巧**：先看最后一行（错误类型），再从下往上看调用链。

---

### 2.3 逻辑错误（Logic Error）

最难排查的错误——程序能正常运行，但结果是**错的**。

```python
# ❌ 计算平均数，但结果不对
def average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / 10  # Bug：应该除以 len(numbers)，而不是硬编码 10

print(average([1, 2, 3]))  # 输出 0.6，正确应为 2.0
```

**特点**：
- 没有报错信息，程序"正常"运行
- 只能通过**验证输出结果**来发现
- 需要深入理解业务逻辑

**处理方法**：设计测试用例，用已知答案验证程序输出。

---

## 3. 最基础的调试方法：print 大法

最简单直接的调试方式：在代码关键位置插入 `print()` 语句。

### 基本用法

```python
def calculate_discount(price, rate):
    print(f"[DEBUG] price={price}, rate={rate}")  # 查看输入
    
    discount = price * rate
    print(f"[DEBUG] discount={discount}")          # 查看中间值
    
    final = price - discount
    print(f"[DEBUG] final={final}")                # 查看结果
    
    return final

result = calculate_discount(100, 0.2)
print(f"最终价格：{result}")
```

### 进阶技巧

```python
# 1. 加标签区分不同位置的输出
print(f"=== 进入循环前 === count={count}")

# 2. 打印变量类型（排查 TypeError 时很有用）
print(f"price 的类型：{type(price)}, 值：{price}")

# 3. 打印列表/字典内容
print(f"students 列表：{students}")
print(f"scores 字典：{scores}")

# 4. 使用分隔线让输出更清晰
print("-" * 40)
```

### print 调试的缺点

| 缺点 | 说明 |
|------|------|
| 修改代码 | 每次都要添加/删除 print 语句 |
| 忘记删除 | 调试完成后容易遗漏，污染输出 |
| 无法暂停 | 只能看静态输出，不能交互检查 |
| 复杂场景无力 | 面对复杂对象和调用链时信息量不足 |

> 对于简单问题，print 够用。对于复杂问题，需要**调试器**。

---

## 4. Python 内置调试工具：pdb

`pdb` 是 Python 自带的命令行调试器，无需安装。

### 使用方式

```python
import pdb

def buggy_function(data):
    result = []
    for item in data:
        pdb.set_trace()  # 程序运行到这里会暂停，进入调试模式
        processed = item * 2
        result.append(processed)
    return result
```

### pdb 常用命令

| 命令 | 缩写 | 说明 |
|------|------|------|
| `next` | `n` | 执行下一行（不进入函数） |
| `step` | `s` | 执行下一行（进入函数内部） |
| `continue` | `c` | 继续执行直到下一个断点 |
| `print 变量名` | `p 变量名` | 打印变量值 |
| `list` | `l` | 显示当前代码 |
| `where` | `w` | 显示调用栈 |
| `quit` | `q` | 退出调试 |

> 现代开发中更推荐使用 VS Code 图形调试器，更直观高效。

---

## 5. VS Code 调试器：图形化调试

VS Code 提供了强大的图形化调试界面，是本课程的重点。

### 调试界面组成

```
┌─────────────────────────────────────────────────────────┐
│  [变量面板]    │        [代码编辑区]        │            │
│                │                            │            │
│  > 局部变量    │   10  def main():          │            │
│    x = 5       │ ● 11      result = calc()  │            │
│    y = "hello" │   12      print(result)    │            │
│                │                            │            │
│  [监视面板]    ├────────────────────────────┤            │
│  x + y → 错误  │        [调用栈]             │            │
│                │  main() - line 11          │            │
│  [调用栈面板]  │  <module> - line 20        │            │
│                │                            │            │
└─────────────────┴────────────────────────────┴────────────┘
│  [调试控制台]                                              │
│  > print(x)                                               │
│  5                                                        │
└───────────────────────────────────────────────────────────┘
```

### 启动调试的两种方式

**方式一：直接按 F5**
- 第一次会弹出配置选择，选 "Python File"
- VS Code 自动创建 `.vscode/launch.json` 配置文件

**方式二：点击运行菜单**
- 菜单栏 → 运行（Run） → 启动调试（Start Debugging）

### launch.json 配置详解

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "调试当前 Python 文件",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

| 字段 | 说明 |
|------|------|
| `name` | 调试配置的名称，自定义即可 |
| `type` | 固定写 `"debugpy"`（Python 调试器） |
| `request` | `"launch"` 表示启动新程序 |
| `program` | `"${file}"` 表示调试当前打开的文件 |
| `console` | 使用 VS Code 内置终端 |
| `justMyCode` | `true` 表示只调试你自己的代码，不进入库代码 |

---

## 6. 断点（Breakpoint）详解

**断点**是告诉调试器"在这里暂停程序"的标记。

### 设置断点

- **鼠标**：点击代码行号左侧的空白区域，出现红色圆点 🔴
- **键盘**：光标放在目标行，按 `F9`
- **取消断点**：再次点击红色圆点，或再按 `F9`

```python
def process_students(students):
    results = []
    for student in students:          # ← 在这里设置断点
        score = student["score"]
        grade = get_grade(score)      # ← 或者在这里
        results.append({
            "name": student["name"],
            "grade": grade
        })
    return results
```

### 断点的类型

#### 普通断点（红色实心圆）
最常用，程序每次执行到该行都会暂停。

#### 条件断点（红色圆 + 白色等号）
只有满足特定条件时才暂停——**非常实用！**

设置方法：右键点击断点 → "编辑断点" → 输入条件

```python
# 例：只在 score < 60 时暂停，用于排查不及格学生的数据
for student in students:
    score = student["score"]    # 条件断点：score < 60
```

#### 日志断点（红色菱形）
不暂停程序，只打印信息——相当于"不修改代码的 print"。

右键点击断点 → "编辑断点" → 选择"日志消息" → 输入 `{变量名}` 格式

---

## 7. 调试时的核心操作

程序在断点处暂停后，可以用以下操作控制执行流程：

### 调试控制栏按钮

```
▶  ⏭  ↓  ↑  🔄  ⏹
```

| 图标 | 快捷键 | 名称 | 说明 |
|------|--------|------|------|
| ▶ | `F5` | 继续 (Continue) | 运行到下一个断点 |
| ⏭ | `F10` | 单步跳过 (Step Over) | 执行当前行，不进入函数 |
| ↓ | `F11` | 单步进入 (Step Into) | 执行当前行，**进入函数内部** |
| ↑ | `Shift+F11` | 单步跳出 (Step Out) | 执行完当前函数，返回调用处 |
| 🔄 | `Ctrl+Shift+F5` | 重启 (Restart) | 重新开始调试 |
| ⏹ | `Shift+F5` | 停止 (Stop) | 终止调试 |

### 何时用哪个操作？

```
代码示例：
11  def main():
12      data = load_data()      ← 光标在这里
13      result = process(data)
14      save(result)

─────────────────────────────────────────────
按 F10 (Step Over)：执行 load_data()，光标跳到第13行
                    → 你不关心 load_data 内部，只看它的返回值

按 F11 (Step Into)：进入 load_data() 函数内部
                    → 你怀疑 load_data 有 Bug，需要检查内部逻辑

按 F5  (Continue)： 直接运行到下一个断点
                    → 你只想检查特定位置，跳过中间的步骤
```

---

## 8. 查看变量与表达式

调试暂停后，可以通过多种方式查看数据状态。

### 变量面板（Variables Panel）

自动显示当前作用域内的所有变量：

```
VARIABLES
├── 局部变量 (Locals)
│   ├── students: [{'name': 'Alice', 'score': 85}, ...]
│   ├── i: 2
│   └── current: {'name': 'Charlie', 'score': 45}
└── 全局变量 (Globals)
    └── MAX_SCORE: 100
```

- 点击列表/字典旁的 ▶ 可以展开查看内部数据
- 双击变量值可以**直接修改**（用于测试不同值）

### 监视面板（Watch Panel）

用于监视特定表达式，即使变量名很深也能查看：

```
WATCH
+ 添加表达式...
─────────────────────────────
students[0]["score"]     →  85
len(students)            →  5
sum(s["score"] for s in students)  →  375
```

添加方法：点击 WATCH 旁的 `+`，输入任意 Python 表达式。

### 悬停查看（Hover）

调试暂停时，鼠标悬停在代码中的变量上，会自动弹出当前值。

### 调试控制台（Debug Console）

最强大的方式：可以在暂停时**执行任意 Python 代码**。

```python
# 在调试控制台中可以：
>>> students[0]                      # 查看对象
>>> len(students)                    # 调用函数
>>> [s for s in students if s["score"] > 60]  # 运行表达式
>>> students[0]["score"] = 100       # 修改数据（测试用）
```

---

## 9. 调用栈（Call Stack）

**调用栈**展示了"程序是如何一步步走到当前位置的"。

### 示例

```python
def get_grade(score):      # ← 当前暂停在这里
    if score >= 90:
        return "A"
    ...

def process_student(student):
    score = student["score"]
    return get_grade(score)    # 从这里调用了 get_grade

def main():
    data = load_data()
    for s in data:
        result = process_student(s)   # 从这里调用了 process_student
```

调用栈面板显示：

```
CALL STACK
  get_grade         ← 当前位置（栈顶）
  process_student   ← 调用者
  main              ← 再上一层
  <module>          ← 程序入口（栈底）
```

### 如何使用

- 点击调用栈中的任意一帧，可以**跳转到那一帧的代码**，同时变量面板会显示该帧的局部变量
- 这对排查"参数传递是否正确"非常有用

---

## 10. 常见 Bug 模式与排查思路

### 10.1 循环 Bug

```python
# ❌ 经典错误：列表长度变化导致跳过元素
lst = [1, 2, 3, 4, 5]
for i in range(len(lst)):
    if lst[i] % 2 == 0:
        lst.pop(i)  # 删除元素后，索引错位！

# 调试方法：在 pop 前设断点，观察 i 和 lst 的变化
```

### 10.2 变量作用域 Bug

```python
count = 0

def increment():
    count += 1  # ❌ UnboundLocalError：未声明 global

def increment_fixed():
    global count
    count += 1  # ✅ 正确
```

### 10.3 可变默认参数 Bug

```python
# ❌ 陷阱：默认参数在函数定义时只创建一次
def add_student(name, class_list=[]):
    class_list.append(name)
    return class_list

print(add_student("Alice"))   # ['Alice']
print(add_student("Bob"))     # ['Alice', 'Bob']  ← 意料之外！

# ✅ 正确写法
def add_student(name, class_list=None):
    if class_list is None:
        class_list = []
    class_list.append(name)
    return class_list
```

### 10.4 浮点数精度 Bug

```python
# ❌ 浮点数比较陷阱
print(0.1 + 0.2 == 0.3)  # False！

# ✅ 应该这样比较
import math
print(math.isclose(0.1 + 0.2, 0.3))  # True
```

---

## 11. Debug 的正确心态与方法论

### 科学调试流程

```
1. 重现 Bug
   └── 找到能稳定触发 Bug 的最小输入

2. 定位 Bug
   └── 用二分法缩小范围：程序的哪一半出了问题？

3. 理解原因
   └── 弄清楚"为什么"会出现这个结果，不能靠猜

4. 修复 Bug
   └── 修改代码，确保不引入新 Bug

5. 验证修复
   └── 用原来的输入验证，再用边界值测试
```

### 二分法定位 Bug

```
程序有 100 行代码，不知道 Bug 在哪里？

在第 50 行设断点 → 观察数据是否正确
  正确 → Bug 在 50-100 行
  错误 → Bug 在 1-50 行

在第 75 行设断点 → 继续缩小范围
...

最多 7 次就能定位到具体行（2^7 = 128）
```

### 黄金法则

1. **永远不要靠猜** — 没有理解原因就改代码，是在赌运气
2. **改一处，测一次** — 同时改多处，无法知道哪个改法起了作用
3. **读懂报错信息** — 错误信息已经告诉你答案了，要耐心阅读
4. **橡皮鸭调试法** — 把代码大声读给橡皮鸭（或同学）听，往往自己就能发现问题
5. **休息一下** — 盯着同一段代码太久会产生"视觉盲点"，换个时间再看往往豁然开朗

---

*最后，记住：每一个你修复的 Bug，都让你成为更好的程序员。*
