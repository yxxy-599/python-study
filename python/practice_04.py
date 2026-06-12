"""
练习 4：函数
──────────
补全每个练习中的函数，然后运行验证。
"""

print("=" * 50)
print("练习 4：函数")
print("=" * 50)
print()

# --------------------------------------------------
# 练习 1：写一个简单的函数
# --------------------------------------------------
print("--- 练习1：返回最大值 ---")

# TODO: 写一个函数 max_of_two(a, b)，返回两个数中较大的那个
def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b

print(f"max_of_two(5, 9) = {max_of_two(5, 9)}")    # 9
print(f"max_of_two(3.14, -1) = {max_of_two(3.14, -1)}")  # 3.14
print(f"max_of_two(100, 100) = {max_of_two(100, 100)}")   # 100
print()

# --------------------------------------------------
# 练习 2：判断质数
# --------------------------------------------------
print("--- 练习2：判断质数函数 ---")

# TODO: 写一个函数 is_prime(n)，判断 n 是不是质数
# 提示：质数是大于1的自然数，只能被1和自身整除
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):   # 优化：只检查到 sqrt(n)
        if n % i == 0:
            return False
    return True

for num in [1, 2, 7, 15, 17, 100]:
    print(f"  is_prime({num}) = {is_prime(num)}")
print()

# --------------------------------------------------
# 练习 3：斐波那契数列
# --------------------------------------------------
print("--- 练习3：斐波那契数列 ---")

# TODO: 写一个函数 fibonacci(n)，返回前 n 个斐波那契数
# 斐波那契：第1个数是0，第2个数是1，之后每个数都是前两个数的和
# 即：0, 1, 1, 2, 3, 5, 8, 13, ...
def fibonacci(n):
    result = []
    a, b = 0, 1
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result

print(f"  前7个: {fibonacci(7)}")    # [0, 1, 1, 2, 3, 5, 8]
print(f"  前10个: {fibonacci(10)}")  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
print()

# --------------------------------------------------
# 练习 4：*args 和 **kwargs
# --------------------------------------------------
print("--- 练习4：可变参数 ---")

# TODO: 写一个函数 join_strings(separator, *args)
# 把 args 里的字符串用 separator 连起来
def join_strings(separator, *args):
    return separator.join(args)

print(f"  用'-'连接: {join_strings('-', 'a', 'b', 'c')}")     # a-b-c
print(f"  用', '连接: {join_strings(', ', '苹果', '香蕉', '橙子')}")  # 苹果, 香蕉, 橙子
print()

# --------------------------------------------------
# 练习 5：lambda + filter
# --------------------------------------------------
print("--- 练习5：lambda 筛选 ---")

words = ["Python", "Go", "Java", "C", "Rust", "Ruby", "C++"]

# TODO: 用 filter + lambda 筛选出长度 >= 3 的单词
long_words = list(filter(lambda w: len(w) >= 3, words))
print(f"  长度>=3的单词: {long_words}")

# TODO: 用 map + lambda 把每个单词转成大写
upper_words = list(map(lambda w: w.upper(), words))
print(f"  全大写: {upper_words}")
print()

# --------------------------------------------------
# 练习 6：函数式编程 — 写一个计算器
# --------------------------------------------------
print("--- 练习6：简单计算器 ---")

def calculate(operator, a, b):
    """根据运算符进行运算"""
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b if b != 0 else "除数不能为0",
        "**": lambda a, b: a ** b,
    }
    if operator in operations:
        return operations[operator](a, b)
    else:
        return "不支持的运算符"

print(f"  加法 10 + 5 = {calculate('+', 10, 5)}")
print(f"  减法 10 - 5 = {calculate('-', 10, 5)}")
print(f"  乘法 10 * 5 = {calculate('*', 10, 5)}")
print(f"  除法 10 / 5 = {calculate('/', 10, 5)}")
print(f"  平方 2 ** 10 = {calculate('**', 2, 10)}")

print()
print("===== 练习结束 =====")
print("试着写一个你自己的函数：比如判断回文数、计算阶乘……")
