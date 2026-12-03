import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import holdoutvault

class HoldoutVaultTests(unittest.TestCase):
    def test_training_cannot_read(self):
        vault = holdoutvault.Vault()
        vault.seal("final", "unseen question")
        with self.assertRaises(PermissionError):
            vault.read_for_training("final")

    def test_exam_can_read(self):
        vault = holdoutvault.Vault()
        vault.seal("final", "unseen question")
        self.assertEqual(vault.exam("final"), "unseen question")

    def test_missing_exam_raises(self):
        with self.assertRaises(KeyError):
            holdoutvault.Vault().exam("missing")

    def test_reseal_rejected(self):
        vault = holdoutvault.Vault()
        vault.seal("final", "one")
        with self.assertRaises(FileExistsError):
            vault.seal("final", "two")

if __name__ == "__main__":
    unittest.main()
