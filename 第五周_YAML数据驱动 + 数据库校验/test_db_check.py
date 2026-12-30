import uuid
import pytest
from db_util import execute_sql,query_one

@pytest.fixture
def test_order():
    order_no = "ORD_" + uuid.uuid4().hex[8]

    execute_sql(
        "INSERT INTO orders(order_no,username,amount,status) VALUES(%s,%s,%s,%s)",
        (order_no, "emilys", 99.50, "created")
    )

    yield order_no

    execute_sql(
        "DELETE FROM orders WHERE order_no=%s",
        (order_no,)
    )

def test_order_insert_and_db_check(test_order):
    row = query_one(
        "SELECT * FROM orders WHERE order_no=%s",
        (test_order,)
    )

    assert row is not None,("数据库中没有查询到新的订单")
    assert row["username"] == "emilys",f"用户名错误：{row['username']}"
    assert float(row["amount"]) == 99.50,f"金额错误：{row['amount']}"
    assert row["status"] == "created",f"状态错误：{row['status']}"
