import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).resolve().parents[1] / "conversion_loss_check.py"
SPEC = importlib.util.spec_from_file_location("conversion_loss_check", PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

ENUM = "public enum KqlLossReason { None = 0, Narrowed = 1, Malformed = 2, }"
TYPES = 'Carriers = new Dictionary<string, Type>(StringComparer.Ordinal) { ["real"] = typeof(double), ["guid"] = typeof(Guid), }.ToFrozenDictionary(StringComparer.Ordinal);'
WIRE = '''
if (loss.DeclaredType is not ("real" or "guid")) { }
if (loss.Reason is "Narrowed") { }
else if (loss.Reason is "Malformed") { }
'''


class ConversionLossCheckTests(unittest.TestCase):
    def test_matching_contract(self):
        MODULE.compare(ENUM, TYPES, WIRE)

    def test_new_reason_fails(self):
        with self.assertRaisesRegex(ValueError, "loss reason mismatch"):
            MODULE.compare(ENUM.replace("Malformed = 2,", "Malformed = 2, Other = 3,"), TYPES, WIRE)

    def test_unknown_wire_type_fails(self):
        with self.assertRaisesRegex(ValueError, "scalar type mismatch"):
            MODULE.compare(ENUM, TYPES, WIRE.replace('"guid"', '"string"'))

    def test_unrecognised_source_shape_fails(self):
        with self.assertRaises(ValueError):
            MODULE.compare(ENUM, TYPES, "unrelated source")

    def test_collection_reason_not_a_conversion_reason(self):
        with self.assertRaisesRegex(ValueError, "loss reason mismatch"):
            MODULE.compare(ENUM, TYPES, WIRE.replace('"Malformed"', '"AccessDenied"'))
