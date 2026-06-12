"""
练习 3：列表、元组、字典、集合
────────────────────────────
补全代码，运行验证。
"""

print("=" * 50)
print("练习 3：列表、元组、字典、集合")
print("=" * 50)
print()

# --------------------------------------------------
# 练习 1：列表基本操作
# --------------------------------------------------
print("--- 练习1：构建一个学生成绩表 ---")

# TODO: 创建一个列表 scores，保存 5 个分数
scores = [95, 87, 91, 76, 88]

print("1. 所有成绩:", scores)
print("2. 最高分:", max(scores))
print("3. 最低分:", min(scores))
print("4. 平均分:", sum(scores) / len(scores))
print("5. 前3个成绩:", scores[:3])
print("6. 排序后的成绩:", sorted(scores))       # sorted() 返回新列表，不改变原列表
print("7. 不及格的成绩(<60):", [s for s in scores if s < 60])

# 练习：添加一个新成绩 93，删除最低分
scores.append(93)
scores.remove(min(scores))
print("8. 处理后:", scores)
print()

# --------------------------------------------------
# 练习 2：列表推导式
# --------------------------------------------------
print("--- 练习2：列表推导式 ---")

# TODO: 用列表推导式生成 1~20 中所有 3 的倍数
multiples_of_3 = [x for x in range(1, 21) if x % 3 == 0]
print("1~20中3的倍数:", multiples_of_3)

# TODO: 用列表推导式生成前 10 个整数的立方（n的3次方）
cubes = [x ** 3 for x in range(1, 11)]
print("前10个整数的立方:", cubes)
print()

# --------------------------------------------------
# 练习 3：字典 — 学生信息管理
# --------------------------------------------------
print("--- 练习3：学生信息查询 ---")

# TODO: 创建一个班级字典，学号→姓名
classroom = {
    "001": "张三",
    "002": "李四",
    "003": "王五",
    "004": "赵六",
    "005": "孙七"
}

# 查询学号 003 的学生
print("学号003:", classroom.get("003", "查无此人"))

# TODO: 新增一个学生 006 — 钱八
classroom["006"] = "钱八"

# 打印全班
print("全班名单:")
for stu_id, name in classroom.items():
    print(f"  {stu_id}: {name}")

print()

# --------------------------------------------------
# 练习 4：字典统计 — 字符串中每个字符出现的次数
# --------------------------------------------------
print("--- 练习4：字符频率统计 ---")

text = "hello world"
char_count = {}

for ch in text:
    if ch == " ":
        continue   # 跳过空格
    if ch in char_count:
        char_count[ch] += 1
    else:
        char_count[ch] = 1

print(f'原文: "{text}"')
for ch, count in sorted(char_count.items()):
    print(f"  '{ch}': {count} 次")

print()

# --------------------------------------------------
# 练习 5：集合去重 + 找共同元素
# --------------------------------------------------
print("--- 练习5：找共同兴趣 ---")

user_a = {"篮球", "编程", "游戏", "音乐"}
user_b = {"编程", "足球", "音乐", "电影"}

print("A的兴趣:", user_a)
print("B的兴趣:", user_b)
print("共同兴趣:", user_a & user_b)          # 交集
print("A独有的兴趣:", user_a - user_b)       # 差集
print("两人所有兴趣:", user_a | user_b)      # 并集
print()

# --------------------------------------------------
# 挑战题：购物车小系统
# --------------------------------------------------
print("--- 挑战题：简易购物车 ---")

# 商品数据（字典）
products = {
    "apple": 5.0,
    "banana": 3.0,
    "milk": 8.5,
    "bread": 6.0,
    "egg": 2.0,
}

# 购物车（列表套字典）
cart = []

# 模拟：加入 2 个苹果、1 瓶牛奶
cart.append({"name": "apple", "qty": 2, "price": products["apple"]})
cart.append({"name": "milk", "qty": 1, "price": products["milk"]})
cart.append({"name": "egg", "qty": 3, "price": products["egg"]})

# 计算总价
total = 0
for item in cart:
    subtotal = item["qty"] * item["price"]
    total += subtotal
    print(f"  {item['name']} x{item['qty']}: {subtotal}元")

print(f"  总价: {total}元")

print()
print("===== 练习结束 =====")
print("试试在挑战题里加更多商品，修改数量！")
