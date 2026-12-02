import unittest

from jarvis.assistant import AssistantEngine


class AssistantEngineTests(unittest.TestCase):
    def setUp(self):
        self.language = "English"
        self.assistant = AssistantEngine(lambda: self.language)

    def test_help_command(self):
        self.assertIn("Available commands", self.assistant.handle("help"))

    def test_unknown_command_is_safe(self):
        result = self.assistant.handle("do something unexpected")
        self.assertIn("don't know", result)

    def test_exit_command_returns_quit_signal(self):
        self.assertEqual(self.assistant.handle("exit"), "__QUIT__")

    def test_arabic_help(self):
        self.language = "العربية"
        self.assertIn("الأوامر المتاحة", self.assistant.handle("مساعدة"))


if __name__ == "__main__":
    unittest.main()
