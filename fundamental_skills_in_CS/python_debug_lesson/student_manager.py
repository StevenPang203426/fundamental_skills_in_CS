"""
学生成绩管理系统 - Debug 练习项目
本文件包含若干故意埋入的 Bug，请通过 VS Code 调试器找出并修复它们。
"""

# ============================================================
#  数据：班级学生信息
# ============================================================

STUDENTS = [
    {"name": "Alice",   "score": 92, "subject": "数学"},
    {"name": "Bob",     "score": 78, "subject": "数学"},
    {"name": "Charlie", "score": 55, "subject": "数学"},
    {"name": "Diana",   "score": 88, "subject": "数学"},
    {"name": "Eve",     "score": 63, "subject": "数学"},
    {"name": "Frank",   "score": 45, "subject": "数学"},
    {"name": "Grace",   "score": 97, "subject": "数学"},
]

GRADE_THRESHOLDS = {
    "A": 90,
    "B": 75,
    "C": 60,
    "D": 0,
}


# ============================================================
#  函数定义
# ============================================================

def get_grade(score):
    """根据分数返回等级（A/B/C/D）"""
    for grade, threshold in GRADE_THRESHOLDS.items():
        if score >= threshold:
            return grade
    return "D"


def calculate_average(students):
    """计算全班平均分"""
    total = 0
    for student in students:
        total += student["score"]
    # ★ Bug 1：这里除以了固定数字 10，而不是实际人数
    return total / 10


def get_passing_students(students):
    """返回所有及格（>=60分）的学生列表"""
    passing = []
    for student in students:
        # ★ Bug 2：及格线判断用了 >60 而不是 >=60，恰好 60 分的学生被漏掉
        if student["score"] > 60:
            passing.append(student["name"])
    return passing


def get_top_student(students):
    """返回成绩最高的学生"""
    top = students[0]
    for student in students:
        if student["score"] > top["score"]:
            top = student
    return top


def build_report(students):
    """生成成绩报告，返回报告字符串列表"""
    report = []
    report.append("=" * 40)
    report.append(f"  {students[0]['subject']} 成绩报告")
    report.append("=" * 40)

    for student in students:
        name  = student["name"]
        score = student["score"]
        grade = get_grade(score)
        # ★ Bug 3：格式字符串中把 grade 写成了 grede（拼写错误）
        line = f"  {name:<10} {score:>3} 分   等级：{grede}"
        report.append(line)

    report.append("-" * 40)
    avg = calculate_average(students)
    report.append(f"  班级平均分：{avg:.1f}")
    report.append("-" * 40)

    top = get_top_student(students)
    report.append(f"  最高分：{top['name']}  {top['score']} 分")

    passing = get_passing_students(students)
    # ★ Bug 4：字符串拼接时把列表直接拼接到字符串，会 TypeError
    report.append("  及格学生：" + passing)

    report.append("=" * 40)
    return report


def print_report(report_lines):
    """打印报告"""
    for line in report_lines:
        print(line)


def count_by_grade(students):
    """统计各等级人数"""
    counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    for student in students:
        grade = get_grade(student["score"])
        counts[grade] += 1
    return counts


# ============================================================
#  主程序入口
# ============================================================

def main():
    print("欢迎使用学生成绩管理系统\n")

    # 生成并打印成绩报告
    report = build_report(STUDENTS)
    print_report(report)

    # 打印各等级分布
    print("\n等级分布：")
    distribution = count_by_grade(STUDENTS)
    for grade, count in distribution.items():
        bar = "█" * count
        print(f"  {grade} 级：{bar} ({count} 人)")


if __name__ == "__main__":
    main()
