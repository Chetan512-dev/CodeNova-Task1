
import unittest
import main


class TestCrypto(unittest.TestCase):

    def test_sha256(self):
        result = main.generate_hash("Hello World", "sha256")
        self.assertEqual(
            result,
            "a591a6d40bf420404a011733cfb7b190d62c65bf0bcda32b57b277d9ad9f146e"
        )

    def test_sha512(self):
        result = main.generate_hash("abc", "sha512")
        self.assertEqual(len(result), 128)

    def test_salt(self):
        salt = main.generate_salt()
        self.assertEqual(len(salt), 32)

    def test_hmac_generation(self):
        result = main.calculate_hmac("Hello World", "MySecretKey123")
        self.assertEqual(
            result,
            "136b3da0bd08a4a6b11c086afc61be203fbe5a32865a9e493e4ee76a44f2c238"
        )

    def test_hmac_verification(self):
        expected = main.calculate_hmac("Hello World", "MySecretKey123")
        self.assertTrue(
            main.verify_hmac("Hello World", "MySecretKey123", expected)
        )

    def test_hmac_invalid(self):
        self.assertFalse(
            main.verify_hmac("Hello World", "MySecretKey123", "incorrect")
        )


if __name__ == "__main__":
    unittest.main()
