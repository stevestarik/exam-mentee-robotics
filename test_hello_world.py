import unittest

import hello_world


class TestHelloWorld(unittest.TestCase):
    def test_message_includes_version(self):
        hello_world.VERSION = "1.2.3"
        self.assertEqual(
            hello_world.get_message(),
            "Hello World! Running version: 1.2.3",
        )


if __name__ == "__main__":
    unittest.main()
