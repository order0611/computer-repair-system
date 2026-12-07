import unittest
import customers

from unittest.mock import patch, Mock



class TestCustomers(unittest.TestCase):
    def test_get_customer_id_negative(self):
        with patch("builtins.input", side_effect=["-1","10"]):
            result = customers.get_customer_id()

        self.assertEqual(result, 10)

    def test_get_customer_id_invalid_input(self):
        with patch("builtins.input", side_effect=["abc","10"]):
            result = customers.get_customer_id()

        self.assertEqual(result, 10)

    def test_get_customer_id_zero(self):
        with patch("builtins.input", side_effect=["0","10"]):
            result = customers.get_customer_id()

        self.assertEqual(result, 10)

    def test_get_customer_id_success(self):
        with patch("builtins.input", side_effect=["10"]):
            result = customers.get_customer_id()

        self.assertEqual(result, 10)
        self.assertIsInstance(result, int)

    def test_add_customer(self):
        conn = Mock()
        cursor = Mock()
        name = "霧冰瓷"
        phone = "0988777666"
        computermodel = "i7-14700 RTX5090"
        problem = "乙太網路連不上"
        cursor.fetchone.return_value = (100,)
        customers.add_customer(conn, cursor, name, phone, computermodel, problem )
        self.assertEqual(cursor.execute.call_args[0][1][0], name)
        self.assertEqual(cursor.execute.call_args[0][1][1], phone)
        self.assertEqual(cursor.execute.call_args[0][1][2], computermodel)
        self.assertEqual(cursor.execute.call_args[0][1][3], problem)
        cursor.fetchone.assert_called_once()
        conn.commit.assert_called_once()
        cursor.execute.assert_called_once()

    def test_add_customer_fail(self):
        conn = Mock()
        cursor = Mock()
        cursor.execute.side_effect = Exception("SQL執行失敗")
        with self.assertRaises(Exception):
            customers.add_customer(conn, cursor, "asdas", "asdasdas", "sadasd", "asdsadsa")
        conn.rollback.assert_called_once()
        conn.commit.assert_not_called()

    def test_search_customer_success(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchall.return_value = [(100,),(101,)]
        search_name = "霧冰瓷"
        result = customers.search_customer(conn, cursor, search_name)
        self.assertEqual(len(result), 2)
        self.assertEqual(cursor.execute.call_args[0][1][0], search_name)
        cursor.execute.assert_called_once()

    def test_search_customer_not_found(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchall.return_value = []
        search_name = "87"
        result = customers.search_customer(conn, cursor, search_name)
        self.assertEqual(result, [])
        cursor.execute.assert_called_once()
        self.assertEqual(cursor.execute.call_args[0][1][0], search_name)

    def test_search_customer_fail(self):
        conn = Mock()
        cursor = Mock()
        cursor.execute.side_effect = Exception("SQL執行失敗")
        with self.assertRaises(Exception):
            customers.search_customer(conn, cursor, "87")

    def test_update_customer_success(self):
        conn = Mock()
        cursor = Mock()
        column = "CustomerName"
        new_value = "王小明"
        customerID = 100
        customers.update_customer(conn, cursor, column, new_value, customerID)
        cursor.execute.assert_called_once()
        conn.commit.assert_called_once()
        params = cursor.execute.call_args[0][1]
        self.assertEqual(params[0], new_value)
        self.assertEqual(params[1], customerID)

    def test_update_customer_fail(self):
        conn = Mock()
        cursor = Mock()

        cursor.execute.side_effect = Exception("SQL執行失敗")
        with self.assertRaises(Exception):
            customers.update_customer(conn, cursor, "CustomerName", "王小明", 100)

        conn.rollback.assert_called_once()
        conn.commit.assert_not_called()

    def test_update_customer_invalid_column(self):
        conn = Mock()
        cursor = Mock()
        customers.update_customer(conn, cursor, "CustomerID", 999, 100)
        cursor.execute.assert_not_called()
        conn.commit.assert_not_called()

    def test_edit_not_found(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = None

        with patch("customers.get_customer_id", return_value=100):
            with patch("customers.update_customer") as mock_update:
                customers.edit_customer(conn, cursor)
        cursor.execute.assert_called_once()
        cursor.fetchone.assert_called_once()
        mock_update.assert_not_called()

    def test_edit_customer_found_exit(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.update_customer") as mock_update:
            with patch("customers.get_customer_id", return_value=100):
                with patch("builtins.input", side_effect=["5"]):
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_not_called()

    def test_edit_customer_update_name(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect=["1", "顧北辰", "5"]):
                with patch ("customers.update_customer") as mock_update:
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_called_once_with(conn, cursor, "CustomerName", "顧北辰", 100)

    def test_edit_customer_update_phone(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch ("customers.get_customer_id", return_value=100):
            with patch ("builtins.input", side_effect = ["2", "0912345678", "5"]):
                with patch("customers.update_customer") as mock_update:
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_called_once_with(conn, cursor, "Phone", "0912345678", 100)

    def test_edit_customer_update_computermodel(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["3", "i5-14400 RTX5080", "5"]):
                with patch("customers.update_customer") as mock_update:
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_called_once_with(conn, cursor, "ComputerModel", "i5-14400 RTX5080", 100)

    def test_edit_customer_update_problem(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["4", "電源供應器損壞", "5"]):
                with patch("customers.update_customer") as mock_update:
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_called_once_with(conn, cursor, "Problem", "電源供應器損壞", 100)

    def test_edit_customer_invalid_choice(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["9", "5"]):
                with patch("customers.update_customer") as mock_update:
                    customers.edit_customer(conn, cursor)
                    mock_update.assert_not_called()

    def test_delete_customer_not_found(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = None
        with patch("customers.get_customer_id", return_value=100):
            customers.delete_customer(conn, cursor)
            conn.commit.assert_not_called()
            cursor.execute.assert_called_once()
            cursor.fetchone.assert_called_once()

    def test_delete_customer_success(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["1"]):
                customers.delete_customer(conn, cursor)
                self.assertEqual(cursor.execute.call_count, 2)
                cursor.fetchone.assert_called_once()
                conn.commit.assert_called_once()
                conn.rollback.assert_not_called()

    def test_delete_customer_cancel(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["2"]):
                customers.delete_customer(conn, cursor)
                cursor.fetchone.assert_called_once()
                conn.commit.assert_not_called()
                conn.rollback.assert_not_called()

    def test_delete_customer_invalid_choice(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["9"]):
                customers.delete_customer(conn, cursor)
                cursor.fetchone.assert_called_once()
                self.assertEqual(cursor.execute.call_count, 1)
                conn.commit.assert_not_called()
                conn.rollback.assert_not_called()

    def test_delete_customer_fail(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")
        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect = ["1"]):
                    with self.assertRaises(Exception):
                        cursor.execute.side_effect = [None, Exception("SQL刪除失敗")]
                        customers.delete_customer(conn, cursor)
                    cursor.fetchone.assert_called_once()
                    self.assertEqual(cursor.execute.call_count, 2)
                    conn.commit.assert_not_called()
                    conn.rollback.assert_called_once()

    def test_show_all_customers_not_found(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchall.return_value = []
        customers.show_all_customers(conn, cursor)
        cursor.execute.assert_called_once()
        cursor.fetchall.assert_called_once()

    def test_show_all_customers_found(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchall.return_value = [
    (100, "王小明", None, "i5", "無法開機", "2026-12-02"),
    (101, "陳小華", "0923456789", "i7", "螢幕故障", "2026-12-02"),
    (102, "周麻糬", "0934567890", "i5", "電腦壞掉", "2026-12-03")
]
        with patch("customers.show_customer") as mock_show:
            customers.show_all_customers(conn, cursor)
            self.assertEqual(mock_show.call_args_list[0][0][0][1], "王小明")
            self.assertEqual(mock_show.call_args_list[1][0][0][1], "陳小華")
            self.assertEqual(mock_show.call_args_list[2][0][0][1], "周麻糬")
            self.assertEqual(mock_show.call_count, 3)
            cursor.execute.assert_called_once()
            cursor.fetchall.assert_called_once()

    def test_show_customer(self):
        row = (100, "王小明", None, "i5-12400 RTX5080", "無法開機", "2026-12-02")

        with patch("builtins.print") as mock_print:
            customers.show_customer(row)
            self.assertEqual(mock_print.call_count, 7)
            self.assertEqual(mock_print.call_args_list[1][0][0], "顧客編號")
            self.assertEqual(mock_print.call_args_list[2][0][0], "顧客姓名：")
            self.assertEqual(mock_print.call_args_list[3][0][0], "電話：")
            self.assertEqual(mock_print.call_args_list[4][0][0], "電腦型號：")
            self.assertEqual(mock_print.call_args_list[5][0][0], "故障問題：")
            self.assertEqual(mock_print.call_args_list[6][0][0], "建立時間：")
            self.assertEqual(mock_print.call_args_list[1][0][1], 100)
            self.assertEqual(mock_print.call_args_list[2][0][1],"王小明")
            self.assertEqual(mock_print.call_args_list[3][0][1], "")
            self.assertEqual(mock_print.call_args_list[4][0][1], "i5-12400 RTX5080")
            self.assertEqual(mock_print.call_args_list[5][0][1], "無法開機")
            self.assertEqual(mock_print.call_args_list[6][0][1], "2026-12-02")

    def test_edit_customer_real_update_name(self):
        conn = Mock()
        cursor = Mock()
        cursor.fetchone.return_value = (100, "王小明")

        with patch("customers.get_customer_id", return_value=100):
            with patch("builtins.input", side_effect=["1", "王小蛋", "5"]):
                customers.edit_customer(conn, cursor)

        last_sql, last_params = cursor.execute.call_args_list[-1][0]
        self.assertIn("UPDATE Customers", last_sql)
        self.assertIn("CustomerName = ?", last_sql)
        self.assertEqual(last_params, ("王小蛋", 100))
        conn.commit.assert_called_once()































