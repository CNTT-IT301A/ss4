import unittest

from dinh_dang_tien import format_money, receipt_line


class FormatMoneyTests(unittest.TestCase):
    def test_amounts_below_one_thousand(self):
        self.assertEqual(format_money(0), "0")
        self.assertEqual(format_money(7), "7")
        self.assertEqual(format_money(950), "950")

    def test_three_digit_grouping_and_zero_padding(self):
        self.assertEqual(format_money(1000), "1.000")
        self.assertEqual(format_money(1005), "1.005")
        self.assertEqual(format_money(1000005), "1.000.005")
        self.assertEqual(format_money(45000), "45.000")

    def test_large_amount(self):
        self.assertEqual(format_money(2500000000), "2.500.000.000")

    def test_negative_amount(self):
        self.assertEqual(format_money(-1500000), "-1.500.000")
        self.assertEqual(format_money(-999), "-999")

    def test_receipt_normalizes_recipient_name(self):
        self.assertEqual(
            receipt_line("  Nguyễn   Văn An  ", 1005000),
            "Chuyển tiền cho Nguyễn Văn An: 1.005.000đ",
        )

    def test_receipt_uses_fallback_for_blank_name(self):
        self.assertEqual(
            receipt_line("   ", 20000),
            "Chuyển tiền cho Không rõ người nhận: 20.000đ",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
