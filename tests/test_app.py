import sys
import os
import unittest
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app import app


class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_page(self):
        response = self.app.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"advertisingprotocols", response.data.lower())

    def test_health(self):
        response = self.app.get("/health")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["status"], "ok")

    def test_protocols_endpoint(self):
        response = self.app.get("/api/protocols")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        # Response may be a list directly or {"protocols": [...], "count": N}
        if isinstance(data, dict):
            protocols = data.get("protocols", [])
        else:
            protocols = data
        self.assertIsInstance(protocols, list)
        self.assertGreater(len(protocols), 10)

    def test_scan_missing_domain(self):
        response = self.app.get("/api/scan")
        self.assertEqual(response.status_code, 400)

    def test_scan_empty_domain(self):
        response = self.app.get("/api/scan?domain=")
        self.assertEqual(response.status_code, 400)

    def test_scan_valid_domain(self):
        response = self.app.get("/api/scan?domain=google.com")
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data["domain"], "google.com")
        self.assertIn("checks", data)
        self.assertIn("scan_time_ms", data)


if __name__ == "__main__":
    unittest.main()
