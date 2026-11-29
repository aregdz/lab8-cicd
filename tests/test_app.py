import unittest
from app.main import health, home


class TestEndpoints(unittest.TestCase):
    def test_health(self):
        self.assertEqual(health(), {"status": "ok"})

    def test_home(self):
        self.assertIn("Lab 8", home()["message"])


if __name__ == "__main__":
    unittest.main()
