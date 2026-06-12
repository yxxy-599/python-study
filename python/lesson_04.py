"""
第 4 课：函数 — 代码的"积木块"
───────────────────────────────
把重复的代码打包成一个函数，随时调用。
面试必问：参数传递、作用域、lambda
"""

# ============================================================
# Part 1: 为什么要用函数？
# ============================================================

print("=" * 50)
print("Part 1: 为什么要用函数")
print("=" * 50)

# 没有函数的时候 —— 每算一次就要写一遍
a = 3
b = 5
result1 = a + b
print(f"{a} + {b} = {result1}")

x = 10
y = 20
result2 = x + y
print(f"{x} + {y} = {result2}")

# 有了函数 —— 写一次，反复用
def add(a, b):
    """计算两个数的和"""
    return a + b

print(f"3 + 5 = {add(3, 5)}")
print(f"10 + 20 = {add(10, 20)}")
print(f"100 + 200 = {add(100, 200)}")

print()

# ============================================================
# Part 2: 函数的定义和调用
# ============================================================
print("=" * 50)
print("Part 2: 函数的基本结构")
print("=" * 50)
print("""
  def 函数名(参数1, 参数2, ...):
      \"\"\"文档字符串 — 说明这个函数干嘛的\"\"\"
      函数体（缩进的代码块）
      return 返回值（可选）

  函数名用 snake_case：小写字母 + 下划线
""")

# ---- 2.1 无参数无返回值 ----
print("--- 无参无返回 ---")
def say_hello():
    print("Hello! 欢迎学习函数！")

say_hello()
say_hello()   # 想调几次调几次

print()

# ---- 2.2 有参数无返回值 ----
print("--- 有参无返回 ---")
def greet(name, times=1):
    """打招呼，times=1 是默认参数"""
    for _ in range(times):
        print(f"你好，{name}！")

greet("小明")
greet("小红", times=3)
print()

# ---- 2.3 有参数有返回值 ----
print("--- 有参有返回 ---")
def rectangle_area(length, width):
    """计算矩形面积"""
    return length * width

area = rectangle_area(5, 3)
print(f"矩形面积(5x3): {area}")
print(f"矩形面积(10x2): {rectangle_area(10, 2)}")
print()

# ---- 2.4 返回多个值（实际返回元组）----
print("--- 返回多个值 ---")
def min_max(numbers):
    """返回列表的最小值和最大值"""
    return min(numbers), max(numbers)   # 逗号分开，自动打包成元组

scores = [87, 92, 78, 95, 83]
low, high = min_max(scores)             # 解包接收
print(f"最低分: {low}, 最高分: {high}")
print()

# ============================================================
# Part 3: 参数的 4 种形式（面试必考！）
# ============================================================
print("=" * 50)
print("Part 3: 参数的 4 种形式")
print("=" * 50)

# ---- 3.1 位置参数 — 按顺序传入 ----
def student_info(name, age, major):
    print(f"  {name}, {age}岁, {major}专业")

student_info("张三", 20, "软件工程")      # 按顺序对应
student_info(major="计科", name="李四", age=21)  # 指定参数名可以打乱顺序

print()

# ---- 3.2 默认参数 — 给参数设默认值 ----
# 注意：默认参数必须放在非默认参数的后面！
def power(base, exp=2):
    return base ** exp

print(f"平方: 3^2 = {power(3)}")         # exp 不传，用默认值 2
print(f"立方: 3^3 = {power(3, 3)}")      # exp 传了，覆盖默认值
print()

# ---- 3.3 *args — 接收任意数量的位置参数 ----
def sum_all(*args):
    """可以接收任意多个参数，args 是一个元组"""
    print(f"  收到了 {len(args)} 个参数: {args}")
    return sum(args)

print(f"  总和 = {sum_all(1, 2, 3)}")
print(f"  总和 = {sum_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}")
print()

# ---- 3.4 **kwargs — 接收任意数量的关键字参数 ----
def print_info(**kwargs):
    """可以接收任意多个键值对参数，kwargs 是一个字典"""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("学生信息:")
print_info(name="张三", age=21, major="软件工程", gpa=3.8)
print()

# 四种参数合体（顺序固定！）
# def func(位置参数, 默认参数, *args, **kwargs)
print("--- 四种参数一起用 ---")
def full_example(name, age=0, *scores, **extra):
    print(f"  姓名: {name}")
    print(f"  年龄: {age}")
    print(f"  成绩: {scores}")
    print(f"  其他: {extra}")

full_example("小明", 20, 95, 87, 92, hobby="篮球", city="上海")
#               ^name  ^age  ^---*args---^  ^--------**kwargs--------^

print()

# ============================================================
# Part 4: 作用域 — 变量"看得见"的范围
# ============================================================
print("=" * 50)
print("Part 4: 作用域 scope")
print("=" * 50)

# LEGB 规则：Local → Enclosing → Global → Built-in

# ---- 全局变量 vs 局部变量 ----
global_var = "我是全局变量"      # 所有地方都能访问

def scope_demo():
    local_var = "我是局部变量"   # 只能在函数内部访问
    print(f"  函数内访问全局: {global_var}")
    print(f"  函数内访问局部: {local_var}")

scope_demo()
print(f"  函数外访问全局: {global_var}")
# print(local_var)  # 报错！局部变量在外面看不见

print()

# ---- global 关键字 — 在函数内修改全局变量 ----
counter = 0

def increment():
    global counter              # 声明：我要修改全局的 counter
    counter += 1

for _ in range(5):
    increment()
print(f"  counter 现在是: {counter}")   # 5

print()

# ============================================================
# Part 5: lambda 表达式 — 一行函数
# ============================================================
print("=" * 50)
print("Part 5: lambda 表达式（匿名函数）")
print("=" * 50)

# lambda 参数: 返回值
# 用于"只用一次"的简单函数

# 普通写法
def double(x):
    return x * 2

# lambda 写法
double_lambda = lambda x: x * 2

print(f"  double(5): {double(5)}")
print(f"  lambda(5): {double_lambda(5)}")
print()

# lambda 的真正用武之地 — 配合 map/filter/sorted
nums = [1, 5, 3, 7, 2, 9, 4]

# map: 对每个元素操作
squared = list(map(lambda x: x ** 2, nums))
print(f"  每个数的平方: {squared}")

# filter: 筛选
evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"  偶数: {evens}")

# sorted: 自定义排序规则
students = [
    {"name": "张三", "score": 85},
    {"name": "李四", "score": 92},
    {"name": "王五", "score": 78},
]
# 按分数排序
ranked = sorted(students, key=lambda s: s["score"], reverse=True)
print("  按分数排名:")
for i, stu in enumerate(ranked, 1):
    print(f"    {i}. {stu['name']}: {stu['score']}")

print()

# ============================================================
# Part 6: 实战 — 用函数重构之前的代码
# ============================================================
print("=" * 50)
print("Part 6: 实战组合 — 成绩管理系统")
print("=" * 50)

def calculate_stats(scores):
    """计算统计数据"""
    return {
        "total": len(scores),
        "avg": sum(scores) / len(scores),
        "max": max(scores),
        "min": min(scores),
        "pass_rate": len([s for s in scores if s >= 60]) / len(scores)
    }

def grade_level(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def format_report(stats):
    """格式化打印报告"""
    print(f"  总人数: {stats['total']}")
    print(f"  平均分: {stats['avg']:.1f}")
    print(f"  最高分: {stats['max']}")
    print(f"  最低分: {stats['min']}")
    print(f"  及格率: {stats['pass_rate']:.1%}")

# 使用这些函数
all_scores = [95, 87, 91, 76, 88, 59, 100, 82]
stats = calculate_stats(all_scores)
format_report(stats)

# 再看每个学生的等级
print("  成绩等级:")
for s in all_scores:
    print(f"    {s}分 -> {grade_level(s)}")

print()
print("=" * 50)
print("[OK] 第4课结束！")
print("[>>] 接下来：运行 practice_04.py 做练习")
print("[*] 函数是面试第一话题：参数4形式 + lambda 必须会！")
