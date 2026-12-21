import os
import plistlib
import unittest

_PLIST = os.path.join(os.path.dirname(__file__), "..", "launchd", "com.dual-review.watch.plist")


class TestLaunchdPlist(unittest.TestCase):
    def test_working_directory_is_pinned(self):
        # launchd defaults cwd to "/"; a reviewer that hunts for files from there walks the
        # whole disk and trips the macOS Desktop/Documents prompts.
        with open(_PLIST, "rb") as f:
            plist = plistlib.load(f)
        self.assertIn("WorkingDirectory", plist)
        self.assertNotEqual(plist["WorkingDirectory"], "/")


if __name__ == "__main__":
    unittest.main()
