print("123")

age = 25                # 普通变量名，最常见
user_name = "Alice"     # 用下划线连接单词，清晰易读
_total = 100            # 下划线开头通常表示“内部使用”或“私有”
MAX_SIZE = 1024         # 全大写通常表示“常量”（固定不变的值）
# calculate_area()        # 函数名，动词+名词
# StudentInfo             # 类名，首字母大写（驼峰命名法）
# __private_var           # 双下划线开头，有特殊含义

print(type(age))          # <class 'int'>
print(type(user_name))    # <class 'str'>
print(type(_total))       # <class 'int'>
print(type(MAX_SIZE))     # <class 'int'>

flag = True
print(type(flag))         # <class 'bool'>

if flag:
    print("Flag is True")
else:    print("Flag is False")

