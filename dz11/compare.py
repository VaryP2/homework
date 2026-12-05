
import argparse
import hashlib
import hmac


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare SHA-256 and HMAC-SHA256.")
    parser.add_argument("message", help="Message to hash")
    parser.add_argument("--key", required=True, help="Secret HMAC key")
    args = parser.parse_args()

    message = args.message.encode("utf-8")
    key = args.key.encode("utf-8")

    sha256 = hashlib.sha256(message).hexdigest()
    hmac_sha256 = hmac.new(key, message, hashlib.sha256).hexdigest()

    print("SHA-256=")
    print(f"message: {args.message!r}")
    print(f"digest:  {sha256}")
    print(f"length:  {hashlib.sha256(message).digest_size} bytes")

    print("\n HMAC-SHA256 ")
    print(f"message: {args.message!r}")
    print(f"digest:  {hmac_sha256}")
    print(f"length:  {hmac.new(key, message, hashlib.sha256).digest_size} bytes")

    print("\n Comparison ")
    print("Same output size: yes (32 bytes / 256 bits)")
    print("Secret key required by HMAC: yes")
    print("Secret key required by SHA-256: no")
    print(
        "Purpose: SHA-256 is a digest; HMAC-SHA256 provides "
        "message authentication when the key is secret."
    )


if __name__ == "__main__":
    main()
