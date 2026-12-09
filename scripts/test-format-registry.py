import copy
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("registry", Path(__file__).with_name("verify-format-registry.py"))
registry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(registry)

class RegistryTests(unittest.TestCase):
    def test_actual_marker_and_refusal_cases(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            repo = root / "producer"
            repo.mkdir()
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            (repo / "sample.json").write_text(json.dumps({"nested": {"format": "one/1"}}))
            subprocess.run(["git", "-C", str(repo), "add", "sample.json"], check=True)
            subprocess.run(["git", "-C", str(repo), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture"], check=True)
            entry = {"id": "one/1", "producer": "producer", "fixture": "sample.json",
                     "selector": ["nested", "format"], "marker": "one/1", "conversion": "none"}
            data = {"registry_version": 1, "entries": [entry]}
            self.assertEqual(registry.verify(data, root)[0]["id"], "one/1")
            for change in ({"marker": "other/1"}, {"conversion": "automatic"}, {"fixture": "../escape.json"}, {"producer": ".."}):
                bad = copy.deepcopy(data)
                bad["entries"][0].update(change)
                with self.assertRaises(ValueError):
                    registry.verify(bad, root)
            with self.assertRaises(ValueError):
                registry.verify({"registry_version": 1, "entries": [entry, entry]}, root)

if __name__ == "__main__":
    unittest.main()
