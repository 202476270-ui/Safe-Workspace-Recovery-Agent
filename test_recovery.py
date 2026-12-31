"""Additional recovery edge cases. Run with python -m unittest -v test_recovery."""
import os
import unittest
from verify import workspace

class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        box = workspace()
        cls.app = box.__enter__()
        cls.addClassCleanup(box.__exit__, None, None, None)

    def setUp(self):
        self.d = self.app["sampleSet"]()
        self.name = "cache/thumb.tmp"
        self.path = self.d["work"] / self.name
        self.addCleanup(self.d["db"].close)

    def request(self, action):
        return self.app["transfer"](self.d, action, self.name,
                                    action + " " + self.name, [self.name])

    def test_linked_source(self):
        alias = self.d["work"] / "second-name"
        os.link(self.path, alias)
        self.assertTrue(self.request("HOLD").startswith("Blocked"))
        self.assertTrue(self.path.samefile(alias))

    def test_missing_source(self):
        self.path.rename(self.path.with_suffix(".renamed"))
        self.assertTrue(self.request("HOLD").startswith("Blocked"))
        self.assertFalse(self.d["held"])

    def test_tampered_quarantine(self):
        self.assertEqual(self.request("HOLD"), "OK")
        saved = self.d["held"][self.name]
        saved.write_bytes(b"changed synthetic contents")
        self.assertTrue(self.request("RESTORE").startswith("Blocked"))
        self.assertFalse(self.path.exists())
        self.assertTrue(saved.exists())

    def test_duplicate_restore_and_log(self):
        results = [self.request(a) for a in ("HOLD", "RESTORE", "RESTORE")]
        self.assertEqual(results[:2], ["OK", "OK"])
        self.assertTrue(results[2].startswith("Blocked"))
        log = self.d["db"].execute("SELECT result FROM events ORDER BY rowid")
        self.assertEqual([r[0] for r in log], results)
        self.assertEqual(self.app["fingerprint"](self.path), self.d["inventory"][self.name])

if __name__ == "__main__":
    unittest.main()
