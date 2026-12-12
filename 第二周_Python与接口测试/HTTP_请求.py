import requests

#查询所有区域信息
print("查询所有区域信息")
response = requests.get("https://jsonplaceholder.typicode.com/posts")
print(response.status_code)
print(response.json())

#新增一个区域信息 post请求
print("测试新增")
payload = {"title":"测试标题","body":"测试内容","userId":1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
print(response.status_code)
print(response.json())

#修改一个区域信息 put请求
print("测试修改")
update_payload = {"title":"修改后标题","body":"修改后内容","userId":1}
response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=update_payload)
print(response.status_code)
print(response.json())

#删除一个区域信息 delete请求
print("测试删除")
response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
print(response.status_code)
print(response.json())

print("发送get请求")
def check_status(code):
    if code == 200:
        print("测试通过")
    else:
        print(f"测试失败,状态码为：{code}")

# get请求
response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=5)
check_status(response.status_code)
