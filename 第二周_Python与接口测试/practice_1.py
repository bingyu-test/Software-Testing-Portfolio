#练习1 测试环境变量
test_env = "测试服"
base_url = "https://jsonplaceholder.typicode.com"
print(f"当前测试环境是：{test_env},接口地址是：{base_url}")


#练习2 测试用例列表
test_cases = ["登录","下单","支付"]
for i in range(len(test_cases)):
    print(f"正在执行用例：{test_cases[i]}")


#练习3 账号字典
user = {"username":"admin","password":"123456"}
print(f"当前测试账号是：{user['username']},密码是：{user['password']}")
if user['username'] == "admin":
    print("超级管理员登录")
else:
    print("普通用户登录")
