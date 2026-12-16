import unittest

from release_tag import release_tag


class ReleaseTagTests(unittest.TestCase):
    def test_initial_marketplace_upgrade(self):
        self.assertEqual(release_tag("1.0.1", "2.0.0"), "v2.0.0")

    def test_no_change(self):
        self.assertEqual(release_tag("2.0.0", "2.0.0"), "")

    def test_numeric_order(self):
        self.assertEqual(release_tag("2.9.9", "2.10.0"), "v2.10.0")

    def test_reject_downgrade_or_invalid_version(self):
        for version in ("1.9.9", "2.0", "2.0.1-rc1", "2.0.01"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                release_tag("2.0.0", version)
