import unittest
import os

from blockchain.chain import load, add_record, get_pending, mine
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

    # ---------- Task 3: chain.json ----------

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

    # ---------- Task 4: mining ----------

    def test_mined_hash_starts_with_00(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        block = mine("Miner1", TEST_FILE)
        self.assertTrue(block["hash"].startswith("00"))

    def test_reward_is_first(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        block = mine("Miner1", TEST_FILE)
        self.assertEqual(block["records"][0], "reward -> Miner1: 50")
        self.assertEqual(block["records"][1], "Alice -> Bob: 30")

    def test_links_to_previous(self):
        genesis = load(TEST_FILE)["blocks"][0]
        block = mine("Miner1", TEST_FILE)
        self.assertEqual(block["index"], 1)
        self.assertEqual(block["prev_hash"], genesis["hash"])

    def test_pending_cleared(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        add_record("Bob -> Carol: 10", TEST_FILE)
        mine("Miner1", TEST_FILE)
        self.assertEqual(get_pending(TEST_FILE), [])
        self.assertEqual(len(load(TEST_FILE)["blocks"]), 2)

    def test_mined_hash_is_correct(self):
        add_record("Alice -> Bob: 30", TEST_FILE)
        block = mine("Miner1", TEST_FILE)
        self.assertEqual(block["hash"], block_hash(block))
        self.assertEqual(block["merkle_root"], merkle_root(block["records"]))

    def test_mine_without_pending(self):
        block = mine("Miner1", TEST_FILE)
        self.assertEqual(block["records"], ["reward -> Miner1: 50"])
        self.assertTrue(block["hash"].startswith("00"))


if __name__ == "__main__":
    unittest.main()