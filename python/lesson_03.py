"""
第 3 课：列表、元组、字典、集合
────────────────────────────────
4 种最常用的容器类型 — 装数据的"盒子"
读完注释 → 运行 → 改代码 → 做练习
"""

# ============================================================
# Part 1: 列表 list — 最灵活，用的最多
# ============================================================
# 特点：有序、可修改、可重复
# 写法：用方括号 [] ，元素之间逗号分隔

print("=" * 50)
print("Part 1: 列表 list")
print("=" * 50)

# 创建列表
nums = [1, 2, 3, 4, 5]
names = ["张三", "李四", "王五"]
mixed = [1, "hello", 3.14, True]    # 可以混着放（但不建议）

print("数字列表:", nums)
print("姓名列表:", names)
print("混合列表:", mixed)
print()

# ---- 1.1 访问元素（索引用法） ----
# 索引从 0 开始！第一个元素是 [0]
# 负数索引从末尾倒着数，最后一个元素是 [-1]

print("--- 索引访问 ---")
print("第一个:", nums[0])       # 1
print("第三个:", nums[2])       # 3
print("最后一个:", nums[-1])    # 5
print("倒数第二:", nums[-2])    # 4
print()

# ---- 1.2 切片 — 截取一段 ----
# 语法：列表[开始:结束:步长]
# 注意：包含开始，不包含结束（左闭右开）

print("--- 切片 ---")
print("nums[1:4]  ->", nums[1:4])    # 索引 1、2、3 → [2, 3, 4]
print("nums[:3]   ->", nums[:3])     # 从头到索引3 → [1, 2, 3]
print("nums[2:]   ->", nums[2:])     # 索引2到尾 → [3, 4, 5]
print("nums[::2]  ->", nums[::2])    # 每隔一个取 → [1, 3, 5]
print("nums[::-1] ->", nums[::-1])   # 倒序 → [5, 4, 3, 2, 1]
print()

# ---- 1.3 列表操作：增删改查 ----
print("--- 列表操作 CRUD ---")

# 增
fruits = ["苹果", "香蕉"]
fruits.append("橙子")           # 末尾追加
print("append后:", fruits)

fruits.insert(1, "葡萄")        # 在索引1处插入
print("insert后:", fruits)

# 删
fruits.remove("香蕉")           # 按值删除（只删第一个匹配的）
print("remove后:", fruits)

popped = fruits.pop()           # 弹出末尾元素（可以拿到返回值）
print("pop出的:", popped, "剩下:", fruits)

del fruits[0]                   # 按索引删除
print("del后:", fruits)

# 改
fruits = ["苹果", "香蕉", "橙子"]
fruits[1] = "草莓"               # 直接赋值修改
print("修改后:", fruits)

# 查
print('"橙子"在列表中吗?', "橙子" in fruits)      # in 判断是否存在
print('"西瓜"在列表中吗?', "西瓜" in fruits)
print("长度:", len(fruits))      # len() 看有多少个元素
print("'橙子'的位置:", fruits.index("橙子"))  # 找到位置

# fruits.clear()   # 清空整个列表
print()

# ---- 1.4 遍历列表 ----
print("--- 遍历列表 ---")
for fruit in fruits:
    print(f"  水果: {fruit}")

# 带索引的遍历
for i, fruit in enumerate(fruits):    # enumerate() 同时拿到索引和值
    print(f"  [{i}] {fruit}")
print()

# ---- 1.5 列表推导式 — Python 的独门绝技 ----
print("--- 列表推导式 ---")

# 普通写法：创建一个平方列表
squares = []
for x in range(1, 6):
    squares.append(x ** 2)
print("平方(普通):", squares)

# 列表推导式：一行搞定
squares2 = [x ** 2 for x in range(1, 6)]
print("平方(推导):", squares2)

# 加条件过滤
evens = [x for x in range(1, 11) if x % 2 == 0]
print("1~10中的偶数:", evens)

print()

# ============================================================
# Part 2: 元组 tuple — 不可修改的列表
# ============================================================
# 特点：有序、不可修改
# 写法：用圆括号 ()

print("=" * 50)
print("Part 2: 元组 tuple")
print("=" * 50)

point = (3, 4)                   # 坐标
rgb = (255, 128, 0)             # 颜色
single = (42,)                   # 单元素元组，注意必须加逗号！
not_a_tuple = (42)               # 没有逗号 → 这就是整数42，不是元组

print("坐标:", point)
print("颜色:", rgb)
print("单元素元组:", single, "类型:", type(single))
print("没逗号就不是元组:", not_a_tuple, "类型:", type(not_a_tuple))
print()

# 元组不能修改
# point[0] = 5   # 这行会报错！TypeError
# 但可以读写
x, y = point                      # 解包（unpacking）
print(f"解包: x={x}, y={y}")

print()

# ============================================================
# Part 3: 字典 dict — 最最重要的数据结构
# ============================================================
# 特点：键值对（key-value）、无序（Python 3.7+ 有序）、键唯一
# 写法：用花括号 {} ，键和值之间用冒号

print("=" * 50)
print("Part 3: 字典 dict")
print("=" * 50)

# 创建字典
student = {
    "name": "张三",
    "age": 21,
    "major": "软件工程",
    "gpa": 3.8,
    "courses": ["Python", "数据结构", "数据库"]
}

print("学生信息:")
print(f"  姓名: {student['name']}")         # 用键取值
print(f"  年龄: {student['age']}")
print(f"  专业: {student['major']}")
print(f"  课程: {student['courses']}")
print()

# ---- 3.1 字典操作 ----
print("--- 字典操作 ---")

# 增/改
student["hometown"] = "上海"                # 加新键
student["gpa"] = 3.9                        # 改已有键的值
print("增加/修改后:", student)

# 删
del student["age"]                          # 删除键值对
print('删除"age"后:', student)

# 查
print("所有键:", list(student.keys()))      # keys() 拿所有键
print("所有值:", list(student.values()))    # values() 拿所有值
print("所有键值对:", list(student.items())) # items() 拿 (键, 值) 对

# 安全取值 — get() 方法
print(student.get("gpa", "没有这个字段"))     # 有就返回
print(student.get("height", "没有这个字段"))  # 没有就返回默认值

print()

# ---- 3.2 遍历字典 ----
print("--- 遍历字典 ---")
for key in student:
    print(f"  {key} -> {student[key]}")

print()

for key, value in student.items():    # 同时拿键和值，推荐！
    print(f"  {key}: {value}")

print()

# ---- 3.3 字典推导式 ----
print("--- 字典推导式 ---")
squares_dict = {x: x ** 2 for x in range(1, 6)}
print("1~5的平方字典:", squares_dict)

print()

# ============================================================
# Part 4: 集合 set — 不重复、无序
# ============================================================
# 特点：无序、元素唯一（自动去重）
# 写法：用花括号 {} 或 set()

print("=" * 50)
print("Part 4: 集合 set")
print("=" * 50)

# 创建集合
s1 = {1, 2, 3, 4, 5}
s2 = {1, 2, 2, 3, 3, 3, 4, 5}    # 重复的会自动去掉
s3 = set([1, 2, 2, 3])            # 从列表创建

print("集合 s1:", s1)
print("有重复元素的 s2:", s2)
print("从列表创建 s3:", s3)

# 集合运算
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print()
print("--- 集合运算 ---")
print("a:", a)
print("b:", b)
print("交集 a & b:", a & b)         # 两边都有的
print("并集 a | b:", a | b)         # 合在一起
print("差集 a - b:", a - b)         # a有b没有的
print("对称差 a ^ b:", a ^ b)       # 只在一边的

# 集合方法
a.add(7)            # 添加
print("add 7后:", a)
a.remove(7)         # 删除（不存在会报错）
print("remove 7后:", a)
a.discard(99)       # 安全删除（不存在也不报错）

print()

# ============================================================
# Part 5: 实际用途对比 — 什么时候用什么？
# ============================================================
print("=" * 50)
print("Part 5: 四种容器的选择")
print("=" * 50)

print("""
  列表 []  -- 有序、可改     → 购物清单、成绩单、消息记录
  元组 ()  -- 有序、不可改   → 坐标、颜色值、函数返回多值
  字典 {}  -- 键值对         → 用户信息、配置、缓存、JSON数据
  集合 {}  -- 无序、去重     → 去重、求交集、标签集合
""")

# 实际例子：统计一段文字里有哪些不同的单词
text = "苹果 香蕉 苹果 橙子 香蕉 苹果 葡萄 橙子 橙子"
words = text.split()  # split() 按空格分割成列表
print(f"原文: {text}")
print(f"所有词: {words}")
print(f"不重复的词: {set(words)}")         # 丢进集合，自动去重
print(f"每个词的计数: { {w: words.count(w) for w in set(words)} }")  # 字典推导式统计

print()
print("=" * 50)
print("[OK] 第3课结束！")
print("[>>] 接下来：运行 practice_03.py 做练习")
print("[*] 列表推导式和字典推导式是面试高频考点，多看几眼！")
