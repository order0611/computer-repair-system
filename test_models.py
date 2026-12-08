import unittest
from models import CustomerRecord, RepairService, SoftwareFix, PartReplacement, RepairTicket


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