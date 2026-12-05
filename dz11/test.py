import hashlib
import hmac
import unittest


class CryptoTest(unittest.TestCase):
    def test_sha256(self):
        digest = hashlib.sha256(b"hello").hexdigest()
        self.assertEqual(
            digest,
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
        )

    def test_hmac_sha256(self):
        digest = hmac.new(
            b"key",
            b"The quick brown fox jumps over the lazy dog",
            hashlib.sha256,
        ).hexdigest()

        self.assertEqual(
            digest,
            "f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8",
        )


if __name__ == "__main__":
    unittest.main()
