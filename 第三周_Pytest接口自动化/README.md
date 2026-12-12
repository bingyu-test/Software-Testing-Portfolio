# 第3周：Pytest 接口自动化基础框架

## 技术栈
- Python 3.12
- Requests (发送接口请求)
- Pytest (测试框架、断言、参数化)
- Allure (可视化测试报告)

## 项目文件说明
- `api_util.py`：封装了通用的 GET/POST 请求方法，并加入了异常捕获（try...except）。
- `test_api_requests.py`：使用 Pytest 编写的测试用例，包含数据驱动参数化测试。
- `report_overview.png`：Allure 测试报告概览截图。
- `report_detail.png`：Allure 测试报告详情截图。

## 如何运行
1. 安装依赖：`pip install requests pytest allure-pytest`
2. 执行测试：`pytest test_api_requests.py --alluredir=./result`
3. 查看报告：`allure serve ./result`

### 测试报告展示
![概览图](./report_overview.png)
![详情图](./report_detail.png)