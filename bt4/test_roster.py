import unittest
from roster_app import calculate_actual_pay

class TestRosterApp(unittest.TestCase):

    def setUp(self):
        """Tạo dữ liệu mẫu trước khi test"""
        self.player_active = {"name": "A", "salary": 4000.0, "status": "Active"}
        self.player_benched = {"name": "B", "salary": 6000.0, "status": "Benched"}
        self.player_error = {"name": "C", "salary": 3000.0, "status": "GiaiNghe"}

    def test_active_pay(self):
        """Test tuyển thủ Active nhận đủ 100% lương"""
        self.assertEqual(calculate_actual_pay(self.player_active), 4000.0)

    def test_benched_pay(self):
        """Test tuyển thủ Benched bị giảm 50% lương"""
        self.assertEqual(calculate_actual_pay(self.player_benched), 3000.0)

    def test_unknown_status_pay(self):
        """Test trạng thái sai quy định thì lương bằng 0"""
        self.assertEqual(calculate_actual_pay(self.player_error), 0.0)

if __name__ == "__main__":
    unittest.main()