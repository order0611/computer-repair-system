import unittest
from models import CustomerRecord, RepairService, SoftwareFix, PartReplacement, RepairTicket


class TestCustomerRecord(unittest.TestCase):
    def setUp(self):
        self.valid_data = {
            "customerid": "1",
            "name": "王大蛋",
            "phone": "0912345678",
            "computermodel": "ASUS VivoBook",
            "problem": "無法開機",
            "created_at": "2026-12-07 15:00:00",
        }

    def test_create_customer_record_success(self):
        record = CustomerRecord(**self.valid_data)
        self.assertEqual(record.customerid, "1")
        self.assertEqual(record.name, "王大蛋")
        self.assertEqual(record.phone, "0912345678")
        self.assertEqual(record.computermodel, "ASUS VivoBook")
        self.assertEqual(record.problem, "無法開機")
        self.assertEqual(record.created_at, "2026-12-07 15:00:00")
        self.assertTrue(record.has_computermodel)

    def test_phone_allows_none_but_rejects_blank(self):
        record = CustomerRecord(
            customerid="2",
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
        required_fields = ["name", "computermodel", "problem"]

        for field in required_fields:
            for bad_val in invalid_values:
                data = {
                    "customerid": "3",
                    "name": "廖小妹",
                    "phone": "0911111111",
                    "computermodel": "HP Pavilion",
                    "problem": "無法充電",
                    "created_at": "2026-12-07",
                }
                data[field] = bad_val
                with self.subTest(field=field, bad_val=bad_val):
                    with self.assertRaises(ValueError):
                        CustomerRecord(**data)

    def test_update_fields_and_readonly_customerid(self):
        record = CustomerRecord(**self.valid_data)
        record.name = "周麻糬"
        record.problem = "更換風扇"
        self.assertEqual(record.name, "周麻糬")
        self.assertEqual(record.problem, "更換風扇")

        with self.assertRaises(ValueError):
            record.name = "   "

        with self.assertRaises(AttributeError):
            record.customerid = "999"


class TestRepairModels(unittest.TestCase):
    def test_repair_service_is_abstract(self):
        with self.assertRaises(TypeError):
            RepairService("基本檢測", 300)

    def test_software_fix_and_part_replacement_cost(self):
        fix = SoftwareFix("系統重灌", 500, 200)
        part = PartReplacement("更換風扇", 400, 0)

        self.assertEqual(fix.name, "系統重灌")
        self.assertEqual(fix.calculate_cost(), 700)
        self.assertEqual(part.calculate_cost(), 400)

    def test_invalid_name_and_negative_fees(self):
        for bad_name in [None, "", "   "]:
            with self.subTest(bad_name=bad_name):
                with self.assertRaises(ValueError):
                    SoftwareFix(bad_name, 500, 100)

        with self.assertRaises(ValueError):
            SoftwareFix("重灌", -1, 100)
        with self.assertRaises(ValueError):
            SoftwareFix("重灌", 500, -10)
        with self.assertRaises(ValueError):
            PartReplacement("換硬碟", 300, -50)

    def test_repair_ticket_customerid_and_total_cost(self):
        ticket = RepairTicket(200, "1")
        self.assertEqual(ticket.customerid, "1")
        self.assertEqual(ticket.ticket_price, 200)
        self.assertEqual(ticket.total_cost(), 200)

        ticket.add_service(SoftwareFix("驅動程式修復", 300, 150))
        ticket.add_service(PartReplacement("更換散熱膏", 250, 100))
        self.assertEqual(ticket.total_cost(), 1000)

    def test_repair_ticket_negative_price_raises_value_error(self):
        with self.assertRaises(ValueError):
            RepairTicket(-1, "1")

        ticket = RepairTicket(100, "1")
        with self.assertRaises(ValueError):
            ticket.ticket_price = -50
