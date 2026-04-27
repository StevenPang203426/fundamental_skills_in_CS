# VS Code Debug 实践指导手册

> 配套项目：`student_manager.py` | 预计时长：45 分钟

---

## 项目简介

`student_manager.py` 是一个学生成绩管理系统，功能包括：
- 根据分数自动评定等级（A/B/C/D）
- 计算全班平均分
- 找出最高分学生
- 统计各等级人数

**程序中故意埋入了 4 个 Bug**，你的任务是使用 VS Code 调试器找出并修复它们。

### 正确运行后的预期输出

```
欢迎使用学生成绩管理系统

========================================
  数学 成绩报告
========================================
  Alice      92 分   等级：A
  Bob        78 分   等级：B
  Charlie    55 分   等级：C
  Diana      88 分   等级：B
  Eve        63 分   等级：C
  Frank      45 分   等级：D
  Grace      97 分   等级：A
----------------------------------------
  班级平均分：74.0
----------------------------------------
  最高分：Grace  97 分
  及格学生：Alice, Bob, Diana, Eve, Grace
========================================

等级分布：
  A 级：██ (2 人)
  B 级：██ (2 人)
  C 级：██ (2 人)
  D 级：█ (1 人)
```

---

## 准备工作

### 1. 安装 Python 扩展

打开 VS Code，按 `Ctrl+Shift+X` 打开扩展面板，搜索 **Python**，安装 Microsoft 官方版本。

### 2. 打开项目文件夹

```
文件 → 打开文件夹 → 选择 python_debug_lesson 文件夹
```

### 3. 确认 Python 解释器

按 `Ctrl+Shift+P`，输入 `Python: Select Interpreter`，选择你安装的 Python 版本。

---

## 第一步：直接运行程序，观察错误

在 VS Code 中打开 `student_manager.py`，按 `Ctrl+F5`（不调试运行）。

你会看到程序崩溃，输出了一段错误信息（Traceback）。

**练习**：在继续之前，先尝试自己读懂这段错误信息：
1. 错误类型是什么？
2. 错误发生在哪一行？
3. 是哪个函数调用链导致的？

---

## 第二步：配置调试器

### 创建 launch.json

1. 点击左侧活动栏的 **运行和调试** 图标（或按 `Ctrl+Shift+D`）
2. 点击 **"创建 launch.json 文件"**
3. 选择 **"Python 文件"**

VS Code 会自动创建 `.vscode/launch.json`，内容如下：

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "调试 Python 文件",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal"
        }
    ]
}
```

---

## 第三步：寻找并修复 Bug

下面分步骤引导你找到 4 个 Bug。**建议先自己尝试**，实在找不到再看提示。

---

### Bug 1 — 平均分计算错误

**现象**：程序报错之前，或者修复其他 Bug 之后，平均分计算结果不正确。

#### 调试步骤

**Step 1**：在 `calculate_average` 函数的 `return` 语句前（第 38 行附近）设置断点。

```python
def calculate_average(students):
    total = 0
    for student in students:
        total += student["score"]
    return total / 10    # ← 在这里设断点 🔴
```

**Step 2**：按 `F5` 启动调试。

**Step 3**：程序暂停在断点处后，在**变量面板**中找到 `total` 的值。

**Step 4**：在**调试控制台**中输入以下表达式验证：

```python
>>> total
>>> len(students)
>>> total / len(students)
>>> total / 10
```

**Step 5**：对比两个计算结果，找到 Bug 所在。

> 💡 **提示**：7 个学生的总分除以 10，和除以 7，结果当然不同。

**修复方案**：

```python
# 修改前
return total / 10

# 修改后
return total / len(students)
```

---

### Bug 2 — 及格学生判断错误

**现象**：及格标准是 60 分，但 60 分的学生没有出现在及格列表中。

#### 调试步骤

**Step 1**：在 `get_passing_students` 函数的 `if` 语句处设置**条件断点**。

右键点击第 44 行（`if student["score"] > 60`）左侧空白 → **添加条件断点** → 输入条件：

```
student["score"] == 60
```

**Step 2**：按 `F5` 运行。如果程序在此暂停，说明遇到了 60 分的学生。

**Step 3**：在变量面板中观察 `student` 的内容。

**Step 4**：单步执行（`F10`），观察这位学生是否被加入 `passing` 列表。

> 💡 **提示**：`> 60` 和 `>= 60` 有什么区别？在数学中，"及格"通常包含边界值。

**修复方案**：

```python
# 修改前
if student["score"] > 60:

# 修改后
if student["score"] >= 60:
```

---

### Bug 3 — 变量名拼写错误（NameError）

**现象**：运行程序时出现 `NameError: name 'grede' is not defined`

#### 调试步骤

**Step 1**：注意看 Traceback 的最后两行，它已经告诉你：
- 错误类型：`NameError`
- 错误位置：`build_report` 函数中某一行

**Step 2**：在 `build_report` 函数的 `for` 循环内设置断点。

**Step 3**：按 `F5` 运行，程序暂停后观察变量面板，确认 `grade` 变量存在且有值。

**Step 4**：单步执行到报错行，在调试控制台中分别输入：

```python
>>> grade    # 正确的变量名，有值
>>> grede    # 错误的变量名，会报 NameError
```

> 💡 **提示**：这是一个经典的拼写错误，`grade` 被拼成了 `grede`。

**修复方案**：

```python
# 修改前
line = f"  {name:<10} {score:>3} 分   等级：{grede}"

# 修改后
line = f"  {name:<10} {score:>3} 分   等级：{grade}"
```

---

### Bug 4 — 类型错误（TypeError）

**现象**：运行时出现 `TypeError: can only concatenate str (not "list") to str`

#### 调试步骤

**Step 1**：在 `build_report` 函数中，找到拼接及格学生信息的那一行：

```python
report.append("  及格学生：" + passing)
```

在这行设置断点。

**Step 2**：按 `F5` 运行到断点。

**Step 3**：在**变量面板**中找到 `passing`，观察它的类型和值：

```
passing: ['Alice', 'Bob', 'Diana', 'Eve', 'Grace']
```

**Step 4**：在**调试控制台**中尝试不同的写法：

```python
>>> type(passing)                     # <class 'list'>
>>> "及格学生：" + passing            # ❌ TypeError
>>> "及格学生：" + str(passing)       # ✅ 可以，但不够美观
>>> "及格学生：" + ", ".join(passing) # ✅ 最佳方案
```

> 💡 **提示**：不能用 `+` 把字符串和列表拼接，需要先把列表转换成字符串。

**修复方案**：

```python
# 修改前
report.append("  及格学生：" + passing)

# 修改后
report.append("  及格学生：" + ", ".join(passing))
```

---

## 第四步：验证修复结果

修复全部 4 个 Bug 后，按 `Ctrl+F5` 运行程序（不调试）。

检查输出是否与**预期输出**完全一致：
- [ ] 所有学生的等级显示正确
- [ ] 班级平均分为 74.0
- [ ] 及格学生列表包含 Alice、Bob、Diana、Eve、Grace（共 5 人）
- [ ] 等级分布：A×2、B×2、C×2、D×1

---

## Bug 汇总表

| # | 位置 | 错误类型 | 错误描述 | 修复方式 |
|---|------|----------|----------|----------|
| 1 | `calculate_average` 第 38 行 | 逻辑错误 | 除以固定数 10 而非实际人数 | 改为 `len(students)` |
| 2 | `get_passing_students` 第 44 行 | 逻辑错误 | `>60` 漏掉恰好 60 分的学生 | 改为 `>=60` |
| 3 | `build_report` 第 57 行 | NameError | 变量名拼写错误 `grede` | 改为 `grade` |
| 4 | `build_report` 第 63 行 | TypeError | 列表直接与字符串相加 | 改为 `", ".join(passing)` |

---

## 进阶练习（选做）

完成基础修复后，可以尝试以下进阶任务：

### 练习 A：使用条件断点提高效率

在 `build_report` 的循环中，设置条件断点，只在处理 **Charlie**（不及格学生）时暂停：

```
student["name"] == "Charlie"
```

观察此时 `score`、`grade` 的值是否符合预期。

### 练习 B：使用监视面板跟踪统计

在 `count_by_grade` 函数中设置断点，在**监视面板**中添加以下表达式：

```python
counts
counts["A"] + counts["B"]
```

单步执行，观察 `counts` 字典如何随循环逐步累积。

### 练习 C：使用调试控制台探索数据

调试暂停时，在**调试控制台**中尝试：

```python
# 找出所有高于平均分的学生
avg = calculate_average(STUDENTS)
[s["name"] for s in STUDENTS if s["score"] > avg]

# 按分数从高到低排序
sorted(STUDENTS, key=lambda s: s["score"], reverse=True)
```

---

## 调试快捷键速查

| 操作 | 快捷键 |
|------|--------|
| 启动/继续调试 | `F5` |
| 运行（不调试） | `Ctrl+F5` |
| 单步跳过 | `F10` |
| 单步进入 | `F11` |
| 单步跳出 | `Shift+F11` |
| 停止调试 | `Shift+F5` |
| 切换断点 | `F9` |
| 打开调试面板 | `Ctrl+Shift+D` |

---

*完成本练习后，你已经掌握了使用 VS Code 调试器进行 Python 调试的核心操作。*
*继续阅读 `debug_guide.md` 了解更多调试技巧。*
