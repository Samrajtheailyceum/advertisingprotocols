import sys
import os
import unittest
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from api.scanner import (
    parse_adprotocols_txt,
    parse_adprotocols_json,
    get_known_protocols,
    scan_domain,
)


class TestParseAdprotocolsTxt(unittest.TestCase):
    def test_parse_basic(self):
        content = """# adprotocols.txt
entity=Test Publisher
type=publisher
domain=test.com
seller_id=pub-001

adcp, 1.0, seller, https://adcp.test.com/v1, active
openrtb, 2.6, seller, , active
artf, 1.0, seller, , testing
"""
        result = parse_adprotocols_txt(content)
        self.assertEqual(result["entity_name"], "Test Publisher")
        self.assertEqual(result["entity_type"], "publisher")
        # Key may be 'domain' or 'entity_domain'
        domain = result.get("domain", result.get("entity_domain"))
        self.assertEqual(domain, "test.com")
        self.assertEqual(result["seller_id"], "pub-001")
        self.assertEqual(len(result["protocols"]), 3)

        adcp = result["protocols"][0]
        self.assertEqual(adcp["protocol"], "adcp")
        self.assertEqual(adcp["version"], "1.0")
        self.assertEqual(adcp["role"], "seller")
        self.assertEqual(adcp["endpoint"], "https://adcp.test.com/v1")
        self.assertEqual(adcp["status"], "active")

        artf = result["protocols"][2]
        self.assertEqual(artf["status"], "testing")

    def test_parse_empty(self):
        result = parse_adprotocols_txt("")
        self.assertEqual(result["protocols"], [])

    def test_parse_comments_only(self):
        result = parse_adprotocols_txt("# just comments\n# nothing else\n")
        self.assertEqual(result["protocols"], [])

    def test_parse_no_endpoint(self):
        content = "openrtb, 2.6, seller, , active\n"
        result = parse_adprotocols_txt(content)
        self.assertEqual(len(result["protocols"]), 1)
        # Empty endpoint may be None or empty string
        endpoint = result["protocols"][0]["endpoint"]
        self.assertFalse(endpoint)  # Both None and "" are falsy


class TestParseAdprotocolsJson(unittest.TestCase):
    def test_parse_basic(self):
        data = {
            "entity": "Test DSP",
            "type": "dsp",
            "domain": "testdsp.com",
            "protocols": [
                {"protocol": "openrtb", "version": "2.6", "role": "buyer", "status": "active"},
                {"protocol": "adcp", "version": "1.0", "role": "buyer", "endpoint": "https://adcp.testdsp.com", "status": "active"},
            ]
        }
        result = parse_adprotocols_json(json.dumps(data))
        self.assertEqual(result["entity_name"], "Test DSP")
        self.assertEqual(len(result["protocols"]), 2)

    def test_parse_invalid_json(self):
        result = parse_adprotocols_json("not json")
        # Should return a result with no protocols (graceful failure)
        self.assertEqual(result.get("protocols", []), [])


class TestKnownProtocols(unittest.TestCase):
    def test_returns_list(self):
        protocols = get_known_protocols()
        self.assertIsInstance(protocols, list)
        self.assertGreater(len(protocols), 10)

    def test_has_required_fields(self):
        protocols = get_known_protocols()
        for p in protocols:
            self.assertIn("id", p)
            self.assertIn("name", p)
            self.assertIn("maintainer", p)
            self.assertIn("description", p)

    def test_includes_key_protocols(self):
        protocols = get_known_protocols()
        ids = [p["id"] for p in protocols]
        for expected in ["adcp", "aamp", "artf", "openrtb", "mcp", "a2a", "openadtrace"]:
            self.assertIn(expected, ids)


class TestScanDomain(unittest.TestCase):
    def test_scan_nonexistent_domain(self):
        result = scan_domain("this-domain-definitely-does-not-exist-xyz123.com", timeout=3)
        self.assertEqual(result["domain"], "this-domain-definitely-does-not-exist-xyz123.com")
        # Should not crash, should return structured result
        self.assertIn("checks", result)

    def test_scan_google(self):
        result = scan_domain("google.com", timeout=5)
        self.assertEqual(result["domain"], "google.com")
        self.assertIn("checks", result)
        self.assertIn("ads_txt", result["checks"])

    def test_scan_empty_domain(self):
        result = scan_domain("", timeout=3)
        # Should return structured result (may have error key or just empty results)
        self.assertIsInstance(result, dict)
        self.assertEqual(result.get("domain", ""), "")


if __name__ == "__main__":
    unittest.main()
