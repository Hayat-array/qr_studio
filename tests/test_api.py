"""API regression tests using Flask's built-in test client.

No running server, network access, or production deployment is required.
"""
import base64
import unittest

from app import app


class QRStudioAPITests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"QR Studio", response.data)

    def test_generate_returns_png_data_url(self):
        response = self.client.post("/generate", json={"data": "https://example.com", "fg": "#000000", "bg": "#ffffff"})
        self.assertEqual(response.status_code, 200)
        result = response.get_json()
        self.assertTrue(result["success"])
        self.assertTrue(result["image"].startswith("data:image/png;base64,"))
        raw = base64.b64decode(result["image"].split(",", 1)[1])
        self.assertTrue(raw.startswith(bytes([137, 80, 78, 71, 13, 10, 26, 10])))

    def test_missing_data_rejected(self):
        response = self.client.post("/generate", json={})
        self.assertEqual(response.status_code, 400)

    def test_empty_data_rejected(self):
        response = self.client.post("/generate", json={"data": "  "})
        self.assertEqual(response.status_code, 400)

    def test_non_json_rejected(self):
        response = self.client.post("/generate", data="not json")
        self.assertEqual(response.status_code, 400)

    def test_large_data_rejected(self):
        response = self.client.post("/generate", json={"data": "X" * 2049})
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
