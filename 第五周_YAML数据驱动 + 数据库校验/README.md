# 第5周：YAML数据驱动与MySQL数据库校验

## 学习目标
- 掌握 YAML 语法与 PyYAML 读取，实现测试数据与代码分离。
- 使用 @pytest.mark.parametrize + YAML 驱动 5 组登录用例（正向/反向）。
- 掌握 pymysql 封装与数据库查询，实现“新增数据 -> 查库断言 -> 后置清理”。

## 文件说明
- `login_data.yaml`：5 组登录测试数据（正常、密码错、账号不存在、空账号、空密码）。
- `test_yaml_login.py`：YAML 数据驱动登录测试。
- `db_util.py`：pymysql 数据库连接与增删查封装。
- `test_db_check.py`：数据库入库校验与清理闭环。

## 测试报告
![Allure报告](./week5_allure_report.png)