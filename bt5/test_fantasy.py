import unittest
from main import calc_actual_withdrawal

class TestFantasyLeague(unittest.TestCase):

    def test_withdrawal_success_case(self):
        """Test Case 1: Nhập 100 token hợp lệ -> Phải khấu trừ 10%, trả về đúng 90.0"""
        expected_token = 90.0
        actual_token = calc_actual_withdrawal(100)
        self.assertEqual(actual_token, expected_token, "Hàm tính toán sai số lượng token thực nhận!")

    def test_withdrawal_negative_amount(self):
        """Test Case 2: Nhập số token âm (-50) -> Hệ thống phải ném ra lỗi ValueError"""
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(-50)

    def test_withdrawal_zero_amount(self):
        """Test bổ sung: Nhập số token bằng 0 -> Hệ thống phải ném ra lỗi ValueError"""
        with self.assertRaises(ValueError):
            calc_actual_withdrawal(0)

if __name__ == "__main__":
    unittest.main()