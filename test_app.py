import unittest
from leadforge import Pipeline


class LeadTests(unittest.TestCase):
    def setUp(self):
        self.pipe = Pipeline(":memory:")
        self.addCleanup(self.pipe.db.close)
        self.pipe.handle(2, "/apply Private order", 1)

    def test_owner(self):
        self.pipe.handle(1, "/set 1 won", 1)
        self.assertIn("[won]", self.pipe.handle(1, "/list", 1))

    def test_guest(self):
        self.pipe.handle(2, "/set 1 lost", 1)
        self.assertNotIn("Private order", self.pipe.handle(2, "/show 1", 1))
        self.assertIn("[new]", self.pipe.handle(1, "/show 1", 1))

    def test_invalid_stage(self):
        self.pipe.handle(1, "/set 1 missing", 1)
        self.assertIn("[new]", self.pipe.handle(1, "/list", 1))

