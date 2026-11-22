import customers as customer_module

import database

import pyodbc

import logging

logging.basicConfig(
    level=logging.INFO,
    filename = "logs/app.log",
    filemode="a",
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logging.info("computerRepair start")


#函式
def say_hello():
    print("=====電腦維修管理系統=====")

say_hello()

#SQL連線

conn = None
cursor = None

try:
    conn, cursor = database.create_connection()

    print("SQL Server連線成功!")

    logging.info("SQL Server連線成功")

    while True:

        print("1. 新增維修紀錄")
        print("2. 查詢維修紀錄")
        print("3. 顯示全部記錄")
        print("4. 修改維修紀錄")
        print("5. 刪除維修紀錄")
        print("6. 離開")

        choice = input("請選擇功能：")


        if choice == "1":

            name = input("請輸入姓名:")
            phone = input("請輸入電話:")
            computermodel = input("請輸入電腦型號:")
            problem = input("請輸入故障問題:")

            customer_module.add_customer(conn, cursor, name, phone, computermodel, problem)

        elif choice == "2":

            search_name = input("請輸入要查詢的名稱:")

            customers = customer_module.search_customer(conn, cursor, search_name)
            if not  customers:
                print("查無此人")
            else:
                for row in customers:
                    customer_module.show_customer(row)


        elif choice == "3":
            customer_module.show_all_customers(conn, cursor)


        elif choice == "4":
            customer_module.edit_customer(conn, cursor)

        elif choice == "5":
            customer_module.delete_customer(conn, cursor)

        elif choice == "6":
            break


        else:
            print("無效的選項，請重新輸入")

except pyodbc.Error as e:
    logging.exception("SQL Server 資料庫操作發生錯誤")
    print("SQL Server 發生錯誤....")
    print(e)

finally:
    if cursor is not None:
        cursor.close()

    if conn is not None:
        conn.close()



    print("SQL Server連線已關閉")




