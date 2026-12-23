import unittest

import app


class ExampleTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(app.health(" demo "), {"app": "demo", "status": "ok"})
        with self.assertRaises(ValueError):
            app.health(" ")
