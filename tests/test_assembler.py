import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "software" / "assembler"))
from OpCodeAssembler import assemble


class AssemblerTests(unittest.TestCase):
    def test_all_opcodes(self):
        source = "NOP\nLDA F\nADD E\nSUB D\nSTA C\nLDI B\nJMP A\nJC 9\nJZ 8\nOUT\nHLT"
        self.assertEqual(assemble(source), bytes.fromhex("00 1F 2E 3D 4C 5B 6A 79 88 E0 F0"))

    def test_comments_and_case(self):
        self.assertEqual(assemble("; comment\n ldi f ; inline\n\n out"), bytes.fromhex("5F E0"))

    def test_invalid_operands_and_instructions(self):
        for source in ("LDI", "OUT 1", "LDI 10", "LDI -1", "LDI G", "BOGUS", "ADD 1 2"):
            with self.subTest(source=source), self.assertRaises(ValueError):
                assemble(source)

    def test_program_capacity(self):
        self.assertEqual(len(assemble("NOP\n" * 16)), 16)
        with self.assertRaises(ValueError):
            assemble("NOP\n" * 17)

    def test_counter_example(self):
        source = (ROOT / "software" / "examples" / "program.asm").read_text()
        self.assertEqual(assemble(source), bytes.fromhex("51 4E 50 E0 2E 63"))


if __name__ == "__main__":
    unittest.main()
