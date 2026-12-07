import unittest

from models import CustomerRecord


class TestCustomerRecord(unittest.TestCase):
    def setUp(self):
        self.valid_data = {
            "customerid": "C001",
            "name": "  王大蛋  ",
            "phone": "  0912345678  ",
            "computermodel": "  ASUS VivoBook  ",
            "problem": "  無法開機  ",
            "created_at": "2026-12-07 15:00:00",
        }

    def test_create_customer_record_success_and_strip(self):
        record = CustomerRecord(**self.valid_data)

        self.assertEqual(record.customerid, "C001")
        self.assertEqual(record.name, "王大蛋")
        self.assertEqual(record.phone, "0912345678")
        self.assertEqual(record.computermodel, "ASUS VivoBook")
        self.assertEqual(record.problem, "無法開機")
        self.assertEqual(record.created_at, "2026-12-07 15:00:00")
        self.assertTrue(record.has_computermodel)

    def test_phone_allows_none_but_rejects_blank(self):
        record = CustomerRecord(
            customerid="C002",
            name="周麻糬",
            phone=None,
            computermodel="Acer Aspire",
            problem="螢幕閃爍",
            created_at="2026-12-07 15:05:00",
        )
        self.assertIsNone(record.phone)

        with self.assertRaises(ValueError):
            record.phone = "   "

    def test_invalid_required_fields_raise_value_error(self):
        invalid_values = [None, "", "   "]

        for bad_val in invalid_values:
            with self.subTest(field="name", bad_val=bad_val):
                with self.assertRaises(ValueError):
                    CustomerRecord(
                        customerid="C003",
                        name=bad_val,
                        phone="0911111111",
                        computermodel="HP Pavilion",
                        problem="無法充電",
                        created_at="2026-12-07",
                    )

            with self.subTest(field="computermodel", bad_val=bad_val):
                with self.assertRaises(ValueError):
                    CustomerRecord(
                        customerid="C003",
                        name="廖小妹",
                        phone="0911111111",
                        computermodel=bad_val,
                        problem="無法充電",
                        created_at="2026-12-07",
                    )

            with self.subTest(field="problem", bad_val=bad_val):
                with self.assertRaises(ValueError):
                    CustomerRecord(
                        customerid="C003",
                        name="廖小妹",
                        phone="0911111111",
                        computermodel="HP Pavilion",
                        problem=bad_val,
                        created_at="2026-12-07",
                    )

    def test_update_fields_and_readonly_customerid(self):
        record = CustomerRecord(**self.valid_data)
        record.name = "  周麻糬  "
        record.problem = "  更換風扇  "

        self.assertEqual(record.name, "周麻糬")
        self.assertEqual(record.problem, "更換風扇")

        with self.assertRaises(AttributeError):
            record.customerid = "C999"

