# 已有的欢迎功能
def welcome():
    return "欢迎使用我的项目！"

# 错误的加法功能（本该 a+b，写成 a-b）
def add(a, b):
    return a - b  # 故意写错

# 测试
print(welcome())
print("10 + 20 =", add(10, 20))  # 此时输出会是 -10，明显错误



