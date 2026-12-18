# This file contains AI-generated lines (marked [AI]); the rest is written by Nygmat Galymzhan.
import unittest  # [AI]

from myhash.sha256 import sha256, bit_difference


class TestSHA256(unittest.TestCase):  # [AI]

    def test_empty(self):  # [AI]
        self.assertEqual(  # [AI]
            sha256(""),  # [AI]
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",  # [AI]
        )  # [AI]

    def test_abc(self):  # [AI]
        self.assertEqual(  # [AI]
            sha256("abc"),  # [AI]
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",  # [AI]
        )  # [AI]

    def test_56_chars(self):
        self.assertEqual(
            sha256("abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"),
            "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1",
        )

    def test_bytes_same_as_text(self):
        self.assertEqual(sha256(b"abc"), sha256("abc"))

    def test_avalanche(self):
        diff = bit_difference(sha256("abc"), sha256("abd"))
        self.assertTrue(100 < diff < 156)


if __name__ == "__main__":  # [AI]
    unittest.main()  # [AI]