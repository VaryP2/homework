import argparse
import ssl
import textwrap


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect an X.509 certificate.")
    parser.add_argument("certificate", help="Path to PEM certificate")
    args = parser.parse_args()

    info = ssl._ssl._test_decode_cert(args.certificate)

    print(" Certificate fields ")
    print(f"Subject:     {info.get('subject')}")
    print(f"Issuer:      {info.get('issuer')}")
    print(f"Serial:      {info.get('serialNumber')}")
    print(f"Version:     {info.get('version')}")
    print(f"Valid from:  {info.get('notBefore')}")
    print(f"Valid until: {info.get('notAfter')}")
    print(f"SHA256:      {info.get('sha256Fingerprint')}")

    print("\n Subject Alternative Name ")
    san = info.get("subjectAltName", ())
    if san:
        for kind, value in san:
            print(f"{kind}: {value}")
    else:
        print("not present")

    print("\n Basic constraints / extensions ")
    for key, value in info.items():
        if key not in {
            "subject", "issuer", "serialNumber", "version",
            "notBefore", "notAfter", "sha256Fingerprint", "subjectAltName"
        }:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
