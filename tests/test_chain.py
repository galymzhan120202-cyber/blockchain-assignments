import unittest
import os

from blockchain.chain import load, add_record, get_pending
from blockchain.block import block_hash
from blockchain.merkle import merkle_root

TEST_FILE = "test_chain.json"


class TestChain(unittest.TestCase):

    def setUp(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def tearDown(self):
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)

    def test_genesis_created(self):
        data = load(TEST_FILE)
        self.assertEqual(len(data["blocks"]), 1)
        genesis = data["blocks"][0]
        self.assertEqual(genesis["index"], 0)
        self.assertEqual(genesis["prev_hash"], "0" * 64)

    def test_add_record(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        self.assertIn("Alice -> Bob: 30", get_pending(TEST_FILE))

    def test_saved_between_loads(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        add_record("Bob -> Carol: 10", TEST_FILE)
        data = load(TEST_FILE)
        self.assertEqual(len(data["pending"]), 2)

    def test_block_hash_is_header_hash(self):
        block = load(TEST_FILE)["blocks"][0]
        self.assertEqual(block["hash"], block_hash(block))

    def test_changed_record_changes_root(self):
        block = load(TEST_FILE)["blocks"][0]
        block["records"][0] = "Hacked record"
        self.assertNotEqual(merkle_root(block["records"]), block["merkle_root"])


if __name__ == "__main__":
    unittest.main()