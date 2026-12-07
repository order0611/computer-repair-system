import pyodbc

from logs import logger
from models import CustomerRecord

def rollback_transaction(conn):
    conn.rollback()

def add_customer(conn, cursor,  name, phone, computermodel, problem):
    print("======新增維修紀錄======")

    try:
        cursor.execute(
            """
            INSERT INTO Customers
                (CustomerName, Phone, ComputerModel, Problem)
                OUTPUT INSERTED.CustomerID
            VALUES (?, ?, ?, ?)
            """,
            (
                name, phone, computermodel, problem)
        )

        result = cursor.fetchone()
        customerID = result[0]

        conn.commit()
        logger.info(f"新增維修紀錄成功, customerID = {customerID}")
        print("維修紀錄新增成功")

    except Exception:
        rollback_transaction(conn)
        raise

def _row_to_customer_record(row):
    return CustomerRecord(
        row[0],
        row[1],
        row[2],
        row[3],
        row[4],
        row[5],
)
def show_customer(row):
    record = _row_to_customer_record(row)
    print("----------------------")
    print("顧客編號", record.customerid)
    print("顧客姓名：", record.name)
    print("電話：", record.phone or "")
    print("電腦型號：", record.computermodel)
    print("故障問題：", record.problem)
    print("建立時間：", record.created_at)

def search_customer(conn, cursor, search_name):
    print("=====查詢維修紀錄=====")
    try:
        cursor.execute("SELECT * FROM Customers WHERE CustomerName = ?", (search_name,))

        rows = cursor.fetchall()

        if not rows:
            logger.info(f"客戶，姓名 = {search_name}，查無資料")
        else:
            logger.info(f"search_name = {search_name},len(rows) = {len(rows)}筆")
        return rows
    except Exception:
        logger.exception(f"搜尋失敗，搜尋名稱: {search_name}")
        raise

def show_all_customers(conn, cursor):
    print("======全部紀錄======")
    cursor.execute("SELECT * FROM Customers")

    rows = cursor.fetchall()

    if not rows:
        print("目前沒有任何維修紀錄")

    else:
        for row in rows:
            show_customer(row)

def get_customer_id():
    while True:
        try:
            customerID = int(input("請輸入客戶編號:"))

            if customerID > 0:
                return customerID
            else:
                print("編號必須大於0")

        except ValueError:
            print("請輸入正確編號")

#修改欄位
def update_customer(conn, cursor,column, new_value,  customerID):

    allowed_columns = [
        "CustomerName",
        "Phone",
        "ComputerModel",
        "Problem",
    ]

    if column not in allowed_columns:
        print("不允許被修改的欄位")
        return

    sql =  f"""
        UPDATE Customers
        SET {column} = ?
        WHERE CustomerID = ?
    """

    try:
        cursor.execute(sql,(new_value, customerID))

        conn.commit()
        print("修改成功")
        logger.info(f"修改紀錄成功, customerID = {customerID}")

    except Exception:
        rollback_transaction(conn)
        raise

def find_customer_by_id(cursor, customer_id):
    cursor.execute(
        "SELECT * FROM Customers WHERE CustomerID = ?",
        (customer_id,)
    )
    return cursor.fetchone()

def edit_customer(conn, cursor):
    print("======修改維修紀錄======")

    customerID = get_customer_id()
    customer = find_customer_by_id(cursor,customerID)



    if customer is None:
        print("未找到此客戶")

    else:
        print("找到客戶：", customer[1])

        while True:
            print("=====請選擇修改項目=====")
            print("1. 修改顧客姓名")
            print("2. 修改電話")
            print("3. 修改電腦型號")
            print("4. 修改故障問題")
            print("5. 返回主選單")

            edit_choice = input("請選擇修改項目：")

            if edit_choice == "1":
                new_name = input("請輸入新的顧客姓名：")

                update_customer(conn, cursor, "CustomerName", new_name, customerID)

            elif edit_choice == "2":
                new_phone = input("請輸入新的電話號碼：")

                update_customer(conn, cursor, "Phone", new_phone, customerID)

            elif edit_choice == "3":
                new_computer_model = input("請輸入要修改的型號:")

                update_customer(conn, cursor, "ComputerModel", new_computer_model, customerID)

            elif edit_choice == "4":
                new_problem = input("請輸入修改問題:")

                update_customer(conn, cursor, "Problem", new_problem, customerID)

            elif edit_choice == "5":
                print("返回主選單")
                break

            else:
                print("無效的選項，請重新輸入")

def delete_customer(conn, cursor):
    print("=====刪除維修紀錄=====")

    customerID = get_customer_id()
    customer = find_customer_by_id(cursor,customerID)




    if customer is None:
        print("查無此客戶資料")
        logger.info(f"找不到顧客編號 = {customerID}")
        return

    try:
        print("找到客戶：", customer[1])

        confirm = input("確定要刪除嗎？1. 確定 2. 取消：")

        if confirm == "1":
            cursor.execute(
                """
                DELETE
                FROM Customers
                WHERE CustomerID = ?
                """,
                (customerID,)
            )

            conn.commit()
            print("刪除成功！")
            logger.info(f"使用者刪除成功, customerID = {customerID}")

        elif confirm == "2":
            print("已取消刪除")
            logger.info(f"使用者取消刪除, customerID = {customerID}")

        else:
            print("無效的選項")

    except Exception:
        rollback_transaction(conn)
        raise


