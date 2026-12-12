import requests

#发送get请求函数
def send_get(url):
    try:
        response = requests.get(url,timeout=3)
        return response.json()

    except Exception as e:
        print(f"工具报错，请求失败原因：{e}")
        return None

