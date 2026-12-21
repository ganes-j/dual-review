import os
import subprocess
import sys
import tempfile
import unittest

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib")
PROBE = ("import sys; sys.path.insert(0, %r); import orchestrator as o; "
         "print(o.CONFIG_PATH); print(o.STATE_PATH); print(o.MANUAL_AUDIT_PATH)") % LIB


def paths(env):
    out = subprocess.run([sys.executable, "-c", PROBE], env=env, capture_output=True, text=True, check=True)
    return out.stdout.split()


class LocalPathTests(unittest.TestCase):
    def test_home_override(self):
        with tempfile.TemporaryDirectory() as home:
            config, state, audit = paths(dict(os.environ, DUAL_REVIEW_HOME=home))
            self.assertEqual(config, os.path.join(home, "config", "allowlist.json"))
            self.assertEqual(state, os.path.join(home, "state", "dual-review.json"))
            self.assertEqual(audit, os.path.join(home, "state", "manual-audit.log"))

    def test_default_is_outside_the_skill_folder(self):
        with tempfile.TemporaryDirectory() as fake_home:
            env = dict(os.environ, HOME=fake_home)
            env.pop("DUAL_REVIEW_HOME", None)
            config, _, _ = paths(env)
            self.assertEqual(config, os.path.join(fake_home, ".claude", "dual-review-local", "config", "allowlist.json"))


if __name__ == "__main__":
    unittest.main()
