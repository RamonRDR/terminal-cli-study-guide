"""Frozen reference tooling stays byte-derived from main 5efb161 (Sprint 14)."""
import hashlib
import re
import unittest
from pathlib import Path

from scripts import learning_hub_consumer as consumer

ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / "scripts" / "reference_tooling"
# git blob ids of scripts/<name>.py at 5efb1615bc86330c8740594371e025d20c4ded6d
ORIGINAL = {
    "validate_catalog": "ac8a116efc0b3d9cd015dfb6fb4e9b97bd5b8e05",
    "validate_assessments": "84490659961fadb64b7dde60a5b1603fb05dfdb9",
    "render_assessments": "e20f606c372878fd864ff85ea71c6135afbbf4a7",
    "validate_interviews": "ca203a0f86fbf7ed16b2d852fabcfc410ecc5b11",
    "render_interviews": "ca7c372c58ef2b67e7f54c0aa268bd36376fecd9",
    "validate_mocks": "6faf678e2108546e5ec6d10a6bafe3f7e5790fe7",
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
