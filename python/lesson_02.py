"""
第 2 课：条件判断与循环
───────────────────────
if / elif / else    — 做选择
for / while         — 重复做
读完注释 → 运行 → 改代码 → 做练习
"""

# ============================================================
# Part 1: if 条件判断 — "如果……就……"
# ============================================================
# 基本结构：
#
#   if 条件:
#       条件成立时执行的代码
#   elif 另一个条件:
#       另一个条件成立时执行
#   else:
#       以上都不成立时执行
#
# 注意：条件后面有冒号，代码块前面要缩进（4个空格或Tab）

print("=" * 50)
print("Part 1: if 条件判断")
print("=" * 50)

age = 18

if age >= 18:
    print("你成年了，可以考驾照")
else:
    print("你还未成年")

# 多分支判断：成绩评级
score = 85

if score >= 90:
    print("成绩评级: A 优秀")
elif score >= 80:
    print("成绩评级: B 良好")
elif score >= 70:
    print("成绩评级: C 中等")
elif score >= 60:
    print("成绩评级: D 及格")
else:
    print("成绩评级: F 不及格，继续加油！")

print()

# --------------------------------------------------
# 判断条件的写法（返回 True 或 False）
# --------------------------------------------------
print("--- 常见判断条件 ---")
x = 10

print("x == 10:", x == 10)   # 等于
print("x != 5:", x != 5)    # 不等于
print("x > 5:", x > 5)      # 大于
print("x < 20:", x < 20)    # 小于
print("x >= 10:", x >= 10)  # 大于等于
print("x <= 9:", x <= 9)    # 小于等于

# 组合条件：and（与）、or（或）、not（非）
print()
print("--- 组合条件 ---")
has_ticket = True
has_id = False

print("有票 and 有证:", has_ticket and has_id)       # 两个都True才True
print("有票 or 有证:", has_ticket or has_id)         # 只要一个True就True
print("not 有票:", not has_ticket)                   # 取反

# 实战：判断能否进入考场
if has_ticket and has_id:
    print("请进考场")
elif has_ticket and not has_id:
    print("有票但没有身份证，不能进")
else:
    print("没有票，不能进考场")

print()

# ============================================================
# Part 2: for 循环 — "遍历每一个"
# ============================================================
print("=" * 50)
print("Part 2: for 循环")
print("=" * 50)

# 2.1 遍历一个范围 range()
print("--- range() 生成数字序列 ---")
for i in range(5):          # range(5) → 0, 1, 2, 3, 4（注意：不包括5！）
    print(f"  第 {i} 次循环")

print()

for i in range(1, 6):       # range(1, 6) → 1, 2, 3, 4, 5（从1到5）
    print(f"  i = {i}")

print()

for i in range(0, 10, 2):   # range(0, 10, 2) → 0, 2, 4, 6, 8（步长为2）
    print(f"  偶数: {i}")

print()

# 2.2 遍历字符串
print("--- 遍历字符串 ---")
word = "Python"
for char in word:
    print(f"  字母: {char}")      # 每个字都会被打印出来

print()

# 2.3 遍历列表
print("--- 遍历列表 ---")
fruits = ["苹果", "香蕉", "橙子", "葡萄"]
for fruit in fruits:
    print(f"  我喜欢吃{fruit}")

print()

# 2.4 配合 range + len 遍历索引
print("--- 带索引遍历 ---")
for i in range(len(fruits)):
    print(f"  fruits[{i}] = {fruits[i]}")

print()

# ============================================================
# Part 3: while 循环 — "只要条件成立就一直做"
# ============================================================
print("=" * 50)
print("Part 3: while 循环")
print("=" * 50)

# while 条件:
#     循环体（只要条件为True就会一直执行）

print("--- 倒计时 ---")
count = 5
while count > 0:
    print(f"  {count}...")
    count = count - 1      # 每次减1，否则会死循环！
print("  发射！")

print()

# --------------------------------------------------
# [重要] 死循环 — 新手坑！
# --------------------------------------------------
# 下面这个会永远跑下去，演示一下退出方式：
#
#   while True:
#       print("我不会停……")
#
# 在终端按 Ctrl+C 可以强制中断！

# --------------------------------------------------
# break 和 continue
# --------------------------------------------------
print("--- break：直接跳出循环 ---")
for i in range(10):
    if i == 5:
        break              # 遇到break，立刻结束整个循环
    print(f"  i = {i}")
# 输出到 4 就停了

print()

print("--- continue：跳过本轮，继续下一轮 ---")
for i in range(7):
    if i == 3:
        continue           # 跳过 i=3 这轮，不执行下面的print
    print(f"  i = {i}")
# i=3 不会出现在输出里

print()

# ============================================================
# Part 4: 实战小例子 — 把它们组合起来
# ============================================================
print("=" * 50)
print("Part 4: 实战 — 猜数字游戏逻辑")
print("=" * 50)

secret = 7
guess = 5  # 假装这是用户猜的

if guess == secret:
    print("恭喜，猜对了！")
elif guess > secret:
    print("猜大了，小一点")
else:
    print("猜小了，大一点")

print()

print("--- 打印乘法口诀表 ---")
for row in range(1, 10):
    for col in range(1, row + 1):
        print(f"{col}x{row}={row*col}", end="\t")   # end="\t" 表示不换行，用tab分隔
    print()  # 换行

print()

print("--- 统计列表中的偶数 ---")
numbers = [12, 7, 9, 24, 30, 15, 8]
even_count = 0

for num in numbers:
    if num % 2 == 0:           # 能被2整除就是偶数
        even_count += 1        # even_count = even_count + 1 的简写
        print(f"  {num} 是偶数")

print(f"  共有 {even_count} 个偶数")

print()
print("=" * 50)
print("[OK] 第2课结束！")
print("[>>] 接下来：读 practice_02.py 做练习")
print("[*] 试试改 age、score、secret 的值，看输出怎么变")
