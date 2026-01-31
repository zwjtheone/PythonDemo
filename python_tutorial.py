#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python 入门教程
适合初学者的完整 Python 基础教程

运行方式:
    python3 python_tutorial.py
"""

# ═══════════════════════════════════════════════════════════════════
# 第一章：Hello World - 程序员的问候
# ═══════════════════════════════════════════════════════════════════

# 单行注释：以 # 开头，解释代码用途
# 多行注释：使用三个引号

print("=" * 60)
print("              🎉 欢迎来到 Python 世界 🎉")
print("=" * 60)
print()

# 第一个程序：输出 Hello World
print("Hello, World!")
print("你好，Python！")

# ═══════════════════════════════════════════════════════════════════
# 第二章：变量与数据类型
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              📦 第二章：变量与数据类型")
print("=" * 60)

# 字符串 (str) - 文本
name = "张三"
message = 'Hello, Python'

# 整数 (int) - 整数
age = 25
count = 100

# 浮点数 (float) - 小数
height = 175.5
price = 19.99

# 布尔值 (bool) - 真/假
is_student = True
is_working = False

# 列表 (list) - 有序集合
fruits = ["苹果", "香蕉", "橙子"]
numbers = [1, 2, 3, 4, 5]

# 元组 (tuple) - 不可变的列表
coordinates = (10, 20)
person_info = ("李四", 30, "北京")

# 字典 (dict) - 键值对
student = {
    "name": "王五",
    "age": 22,
    "grade": "大二"
}

# 集合 (set) - 无序不重复元素
skills = {"Python", "JavaScript", "Go"}

# 查看数据类型
print(f"\n📌 变量示例:")
print(f"   姓名: {name}, 类型: {type(name).__name__}")
print(f"   年龄: {age}, 类型: {type(age).__name__}")
print(f"   身高: {height}, 类型: {type(height).__name__}")
print(f"   是学生: {is_student}, 类型: {type(is_student).__name__}")
print(f"   水果列表: {fruits}")
print(f"   学生信息: {student}")

# ═══════════════════════════════════════════════════════════════════
# 第三章：运算符
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🔢 第三章：运算符")
print("=" * 60)

a = 10
b = 3

print(f"\n📌 算术运算符:")
print(f"   {a} + {b} = {a + b}")  # 加
print(f"   {a} - {b} = {a - b}")  # 减
print(f"   {a} * {b} = {a * b}")  # 乘
print(f"   {a} / {b} = {a / b}")  # 除
print(f"   {a} // {b} = {a // b}")  # 整除
print(f"   {a} % {b} = {a % b}")  # 取余
print(f"   {a} ** {b} = {a ** b}")  # 幂运算

print(f"\n📌 比较运算符:")
print(f"   {a} > {b} = {a > b}")
print(f"   {a} < {b} = {a < b}")
print(f"   {a} == {b} = {a == b}")
print(f"   {a} != {b} = {a != b}")

print(f"\n📌 逻辑运算符:")
x = True
y = False
print(f"   x and y = {x and y}")
print(f"   x or y = {x or y}")
print(f"   not x = {not x}")

# ═══════════════════════════════════════════════════════════════════
# 第四章：字符串操作
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🔤 第四章：字符串操作")
print("=" * 60)

text = "Python 是一门优雅的编程语言"

print(f"\n📌 字符串基本操作:")
print(f"   原字符串: {text}")
print(f"   大写: {text.upper()}")
print(f"   小写: {text.lower()}")
print(f"   首字母大写: {text.title()}")
print(f"   长度: {len(text)}")

# 字符串切片
print(f"\n📌 字符串切片:")
print(f"   text[0:6] = {text[0:6]}")      # 切片
print(f"   text[:6] = {text[:6]}")        # 从开头
print(f"   text[7:] = {text[7:]}")        # 到末尾
print(f"   text[-10:] = {text[-10:]}")    # 最后10个字符

# 字符串方法
print(f"\n📌 字符串方法:")
print(f"   替换: {text.replace('优雅', '强大')}")
print(f"   分割: {text.split(' ')}")
print(f"   连接: {'-'.join(['Python', 'Java', 'Go'])}")
print(f"   去除空白: {'  hello  '.strip()}")
print(f"   查找位置: {text.find('编程')}")
print(f"   是否以'Python'开头: {text.startswith('Python')}")
print(f"   是否以'语言'结尾: {text.endswith('语言')}")

# f-string 格式化
name = "小明"
age = 18
print(f"\n📌 f-string 格式化:")
print(f"   {name}今年{age}岁，是一名学生。")
print(f"   圆周率约等于 {3.14159:.2f}")

# ═══════════════════════════════════════════════════════════════════
# 第五章：条件判断
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🤔 第五章：条件判断")
print("=" * 60)

score = 85

print(f"\n📌 if-elif-else 示例 (分数: {score}):")
if score >= 90:
    grade = "优秀"
elif score >= 80:
    grade = "良好"
elif score >= 60:
    grade = "及格"
else:
    grade = "不及格"

print(f"   评级: {grade}")

# 三元表达式
print(f"\n📌 三元表达式:")
status = "成年" if age >= 18 else "未成年"
print(f"   年龄{age}岁，判断为: {status}")

# ═══════════════════════════════════════════════════════════════════
# 第六章：循环
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🔄 第六章：循环")
print("=" * 60)

print(f"\n📌 for 循环:")
for i in range(5):
    print(f"   第 {i} 次循环")

print(f"\n📌 for 遍历列表:")
fruits = ["苹果", "香蕉", "橙子"]
for fruit in fruits:
    print(f"   喜欢的水果: {fruit}")

print(f"\n📌 for 枚举:")
for index, fruit in enumerate(fruits, 1):
    print(f"   {index}. {fruit}")

print(f"\n📌 while 循环:")
count = 0
while count < 3:
    print(f"   count = {count}")
    count += 1

print(f"\n📌 列表推导式:")
squares = [x**2 for x in range(6)]
print(f"   平方数: {squares}")

# ═══════════════════════════════════════════════════════════════════
# 第七章：函数
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              📝 第七章：函数")
print("=" * 60)

def greet(name):
    """打招呼函数"""
    return f"你好，{name}！"

def add(a, b):
    """加法函数"""
    return a + b

def calculate_area(length, width):
    """计算矩形面积"""
    return length * width

print(f"\n📌 函数调用:")
print(f"   {greet('Python学习者')}")
print(f"   3 + 5 = {add(3, 5)}")
print(f"   矩形面积(5, 3) = {calculate_area(5, 3)}")

# 默认参数
def introduce(name, country="中国"):
    """带默认参数的函数"""
    return f"我是{name}，来自{country}。"

print(f"\n📌 默认参数:")
print(f"   {introduce('张三')}")
print(f"   {introduce('李四', '美国')}")

# *args 和 **kwargs
def flexible_func(*args, **kwargs):
    """可变参数函数"""
    print(f"   位置参数: {args}")
    print(f"   关键字参数: {kwargs}")

print(f"\n📌 可变参数:")
flexible_func(1, 2, 3, name="张三", age=25)

# ═══════════════════════════════════════════════════════════════════
# 第八章：文件操作
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              📁 第八章：文件操作")
print("=" * 60)

# 写入文件
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("这是第一行\n")
    f.write("这是第二行\n")
    f.write("这是第三行")

# 读取文件
print(f"\n📌 读取文件内容:")
with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print(content)

# 追加内容
with open("example.txt", "a", encoding="utf-8") as f:
    f.write("\n这是追加的内容")

# 逐行读取
print(f"\n📌 逐行读取:")
with open("example.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(f"   {line.strip()}")

# ═══════════════════════════════════════════════════════════════════
# 第九章：异常处理
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              ⚠️ 第九章：异常处理")
print("=" * 60)

print(f"\n📌 try-except 示例:")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("   ❌ 除以零错误！")

try:
    num = int("abc")
except ValueError as e:
    print(f"   ❌ 值错误: {e}")

# 完整异常处理
print(f"\n📌 完整异常处理:")
try:
    result = 10 / 2
except Exception as e:
    print(f"   错误: {e}")
else:
    print(f"   ✅ 计算成功，结果: {result}")
finally:
    print("   📌 执行完毕")

# ═══════════════════════════════════════════════════════════════════
# 第十章：面向对象编程
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🏗️ 第十章：面向对象编程")
print("=" * 60)

class Dog:
    """狗类"""
    
    def __init__(self, name, age):
        """初始化方法"""
        self.name = name
        self.age = age
    
    def bark(self):
        """狗叫"""
        return f"{self.name}汪汪叫！"
    
    def get_info(self):
        """获取信息"""
        return f"名字: {self.name}, 年龄: {self.age}岁"

# 创建对象
dog = Dog("旺财", 3)

print(f"\n📌 类与对象:")
print(f"   {dog.get_info()}")
print(f"   {dog.bark()}")

# 继承
class Cat(Dog):
    """猫类，继承自狗类"""
    
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color
    
    def bark(self):
        """覆盖父类方法"""
        return f"{self.name}喵喵叫！"
    
    def get_color(self):
        return f"毛色: {self.color}"

cat = Cat("咪咪", 2, "白色")

print(f"\n📌 继承:")
print(f"   {cat.get_info()}")
print(f"   {cat.bark()}")
print(f"   {cat.get_color()}")

# ═══════════════════════════════════════════════════════════════════
# 第十一章：模块与导入
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              📦 第十一章：模块与导入")
print("=" * 60)

print(f"\n📌 常用模块导入:")

# 方式1: 导入整个模块
import math
print(f"   math.pi = {math.pi:.4f}")

# 方式2: 导入特定函数
from random import randint, choice
print(f"   随机数(1-100): {randint(1, 100)}")
print(f"   随机选择: {choice(['苹果', '香蕉', '橙子'])}")

# 方式3: 给模块起别名
import datetime as dt
now = dt.datetime.now()
print(f"   当前时间: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# 方式4: 导入所有函数
from os import getcwd
print(f"   当前工作目录: {getcwd()}")

# ═══════════════════════════════════════════════════════════════════
# 实用小工具
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🛠️  实用小工具")
print("=" * 60)

# 列表操作
print(f"\n📌 列表常用操作:")
nums = [1, 2, 3, 4, 5]
print(f"   原列表: {nums}")
print(f"   排序: {sorted(nums)}")
print(f"   反转: {list(reversed(nums))}")
print(f"   最大值: {max(nums)}")
print(f"   最小值: {min(nums)}")
print(f"   求和: {sum(nums)}")

# 字典操作
print(f"\n📌 字典常用操作:")
person = {"name": "张三", "age": 25, "city": "北京"}
print(f"   原字典: {person}")
print(f"   获取所有键: {list(person.keys())}")
print(f"   获取所有值: {list(person.values())}")
print(f"   获取所有项: {list(person.items())}")

# 集合操作
print(f"\n📌 集合操作:")
set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(f"   set1: {set1}")
print(f"   set2: {set2}")
print(f"   并集: {set1 | set2}")
print(f"   交集: {set1 & set2}")
print(f"   差集: {set1 - set2}")

# ═══════════════════════════════════════════════════════════════════
# 结束语
# ═══════════════════════════════════════════════════════════════════

print("\n" + "=" * 60)
print("              🎓 学习总结")
print("=" * 60)
print("""
📚 本教程涵盖了 Python 基础内容：

✅ 第一章：Hello World - 入门问候
✅ 第二章：变量与数据类型 - 数据基础
✅ 第三章：运算符 - 计算与比较
✅ 第四章：字符串操作 - 文本处理
✅ 第五章：条件判断 - 逻辑控制
✅ 第六章：循环 - 重复执行
✅ 第七章：函数 - 代码复用
✅ 第八章：文件操作 - 数据持久化
✅ 第九章：异常处理 - 错误处理
✅ 第十章：面向对象编程 - 类与对象
✅ 第十一章：模块与导入 - 代码组织

🚀 下一步学习建议：
   1. 刷 LeetCode 算法题
   2. 做个小项目（如待办清单、爬虫）
   3. 学习 Flask/Django Web 开发
   4. 学习数据分析（pandas、numpy）
   5. 学习机器学习（scikit-learn）

💪 坚持练习，Python 会越来越简单！

🎉 祝学习愉快！
""")

# 清理测试文件
import os
if os.path.exists("example.txt"):
    os.remove("example.txt")
