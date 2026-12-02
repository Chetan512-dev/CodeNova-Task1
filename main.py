
import hashlib
import secrets
import hmac

def generate_hash(text, algorithm):
    data = text.encode()

    if algorithm == "sha256":
        result = hashlib.sha256(data).hexdigest()
    elif algorithm == "sha512":
        result = hashlib.sha512(data).hexdigest()
    else:
        print("Invalid algorithm!")
        return

    print("\n========== HASH RESULT ==========")
    print("Algorithm :", algorithm.upper())
    print("Hash      :", result)
    print("=================================")

    return result


def hash_file(filename, algorithm):
    try:
        with open(filename, "rb") as file:
            data = file.read()

        if algorithm == "sha256":
            result = hashlib.sha256(data).hexdigest()
        elif algorithm == "sha512":
            result = hashlib.sha512(data).hexdigest()
        else:
            print("Invalid algorithm!")
            return

        print("\n========== FILE HASH ==========")
        print("File      :", filename)
        print("Algorithm :", algorithm.upper())
        print("Hash      :", result)
        print("===============================")

    except FileNotFoundError:
        print("Error: File not found!")
def generate_salt():
    salt = secrets.token_bytes(16)

    print("\n========== SALT GENERATED ==========")
    print("Salt (hex):", salt.hex())
    print("Salt size :", len(salt), "bytes")
    print("====================================")
    return salt.hex()

    
def derive_key():
    password = input("Enter your password: ")

    salt = secrets.token_bytes(16)

    iterations = 600000

    key = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        iterations,
        dklen=32
    )

    print("\n========== PBKDF2 KEY ==========")
    print("Salt       :", salt.hex())
    print("Iterations :", iterations)
    print("Key length :", len(key), "bytes")
    print("Derived Key:", key.hex())
    print("================================")

def calculate_hmac(message, secret_key):
    key = secret_key.encode()
    data = message.encode()

    return hmac.new(
        key,
        data,
        hashlib.sha256
    ).hexdigest()


def verify_hmac(message, secret_key, expected):
    actual = calculate_hmac(message, secret_key)

    return hmac.compare_digest(
        actual,
        expected.strip().lower()
    )


def hmac_tool():
    print("\n1. Generate HMAC")
    print("2. Verify HMAC")

    choice = input("Choose an option: ")

    message = input("Enter your message: ")
    secret_key = input("Enter your secret key: ")

    if choice == "1":
        result = calculate_hmac(message, secret_key)

        print("\n========== HMAC RESULT ==========")
        print("Algorithm : HMAC-SHA256")
        print("HMAC      :", result)
        print("=================================")

    elif choice == "2":
        expected = input("Enter the HMAC to verify: ")

        if verify_hmac(message, secret_key, expected):
            print("\nHMAC VERIFIED: Message is authentic.")
        else:
            print("\nHMAC VERIFICATION FAILED!")

    else:
        print("Invalid choice!")


def verify_file_integrity(filename, expected_hash):
    try:
        sha256 = hashlib.sha256()

        with open(filename, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        actual_hash = sha256.hexdigest()

        print("\n========== FILE INTEGRITY ==========")
        print("File          :", filename)
        print("Expected Hash :", expected_hash)
        print("Current Hash  :", actual_hash)

        if hmac.compare_digest(
            actual_hash,
            expected_hash.strip().lower()
        ):
            print("\nFILE INTEGRITY VERIFIED!")
            print("File has not changed.")
        else:
            print("\nFILE INTEGRITY FAILED!")
            print("File contents have changed.")

        print("====================================")

    except FileNotFoundError:
        print("Error: File not found!")








def main():
    print("\nCODE NOVA - CRYPTOGRAPHIC HASH UTILITY")
    print("--------------------------------------")

    print("1. Hash Text")
    print("2. Hash File")
    print("3. Generate Secure Salt")
    print("4. PBKDF2 Key Derivation")
    print("5. HMAC Generation and Verification")
    print("6. File Integrity Verification")

    mode = input("Choose an option: ")

    if mode == "3":
        generate_salt()

    elif mode == "4":
        derive_key()

    elif mode == "5":
        hmac_tool()

    elif mode == "6":
        filename = input("Enter file path: ")
        expected_hash = input("Enter original SHA-256 hash: ")
        verify_file_integrity(filename, expected_hash)

    else:
        print("\n1. SHA-256")
        print("2. SHA-512")

        choice = input("Choose algorithm: ")

        if choice == "1":
            algorithm = "sha256"
        elif choice == "2":
            algorithm = "sha512"
        else:
            algorithm = None

        if mode == "1" and algorithm:
            text = input("Enter text to hash: ")
            generate_hash(text, algorithm)

        elif mode == "2" and algorithm:
            filename = input("Enter file path: ")
            hash_file(filename, algorithm)

        else:
            print("Invalid option or algorithm!")


if __name__ == "__main__":
    main()
