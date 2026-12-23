"""Frozen reference tooling stays byte-derived from release v1.0.0 (ad93b00)."""
import hashlib
import re
import unittest
from pathlib import Path

from scripts import learning_hub_consumer as consumer

ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / "scripts" / "reference_tooling"
# git blob ids of scripts/<name>.py at ad93b00caf9038ed333016e95a97ed82289d8ed1
ORIGINAL = {
    "validate_catalog": "ac8a116efc0b3d9cd015dfb6fb4e9b97bd5b8e05",
    "validate_assessments": "2bd2af047f3fc881ffcbd9b1fc5954c82c6a0418",
    "render_assessments": "82b4e1529cfe7f7ebabd307096ff11f03da9fb4a",
    "validate_interviews": "b09974623ca3ab30a70b838c6398c15dc7d49e81",
    "render_interviews": "0061bc44d8c510417cd3d3d07a808b72f910af6f",
    "validate_mocks": "a97725cd286a1fd1c8f46458635027a8a43df261",
    "render_mocks": "493e77b18a5f9f1b26557945d9d846d2e9538ad5",
}
PACKAGE = re.compile(r"\bfrom scripts\.reference_tooling\.(" + "|".join(ORIGINAL) + r")\b")


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def restored(name):
    text = (FROZEN / (name + ".py")).read_bytes().decode("utf-8")
    return PACKAGE.sub(lambda m: "from scripts." + m.group(1), text).encode("utf-8")


class FrozenToolingTests(unittest.TestCase):
    def test_frozen_modules_restore_to_pinned_original_bytes(self):
        self.assertEqual(sorted(p.stem for p in FROZEN.glob("*.py") if p.stem != "__init__"),
                         sorted(ORIGINAL))
        for name, oid in ORIGINAL.items():
            with self.subTest(name=name):
                self.assertEqual(blob(restored(name)), oid)

    def test_any_frozen_byte_change_is_detected(self):
        for name, oid in ORIGINAL.items():
            with self.subTest(name=name):
                self.assertNotEqual(blob(restored(name) + b"\n"), oid)
                self.assertNotEqual(blob(restored(name).replace(b"def ", b"def  ", 1)), oid)

    def test_frozen_modules_import_only_frozen_or_unchanged_helpers(self):
        for name in ORIGINAL:
            text = (FROZEN / (name + ".py")).read_text(encoding="utf-8")
            for module in re.findall(r"\bfrom scripts\.([A-Za-z_.]+) import", text):
                with self.subTest(name=name, module=module):
                    self.assertIn(module, {"validate", "validate_curriculum"} |
                                  {"reference_tooling." + n for n in ORIGINAL})

    def test_consumer_uses_frozen_tooling(self):
        for alias in ("commands", "assessments", "interviews", "mocks"):
            with self.subTest(alias=alias):
                self.assertTrue(getattr(consumer, alias).__name__.startswith("scripts.reference_tooling."))


if __name__ == "__main__":
    unittest.main()
