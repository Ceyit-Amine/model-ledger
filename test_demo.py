import unittest
import demo


class Acceptance(unittest.TestCase):
    def test_tracking(self):
        baseline, fitted = demo.train(".")
        self.assertNotEqual(baseline[0], fitted[0])
        self.assertEqual(baseline[1], fitted[1])
        self.assertLess(fitted[2], baseline[2])
        self.assertLess(fitted[2], 1)
        from hashlib import sha256
        from pathlib import Path
        digest = sha256(Path("demo.py").read_bytes()).hexdigest()
        for key in (baseline[0], fitted[0]):
            self.assertEqual(demo.mlflow.get_run(key).data.params["source_sha256"], digest)
