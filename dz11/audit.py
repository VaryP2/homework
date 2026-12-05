import argparse
import re
import socket
import ssl
import subprocess
import sys
from datetime import datetime, timezone


def run_openssl(host: str, port: int, timeout: int) -> str:
    command = [
        "openssl",
        "s_client",
        "-connect",
        f"{host}:{port}",
        "-servername",
        host,
        "-showcerts",
    ]

    completed = subprocess.run(
        command,
        input="",
        text=True,
        capture_output=True,
        timeout=timeout + 5,
    )

    return completed.stdout + "\n" + completed.stderr


def parse_certificates(raw: str) -> list[str]:
    pattern = r"BEGIN CERTIFICATE.*END CERTIFICATE"
    return re.findall(pattern, raw, flags=re.DOTALL)


def inspect_pem(pem: str) -> dict[str, str]:
    command = [
        "openssl",
        "x509",
        "-noout",
        "-subject",
        "-issuer",
        "-serial",
        "-dates",
        "-ext",
        "subjectAltName",
    ]

    completed = subprocess.run(
        command,
        input=pem,
        text=True,
        capture_output=True,
        check=False,
    )

    result = {}
    for line in completed.stdout.splitlines():
        if "=" in line and not line.startswith("X509v3"):
            key, value = line.split("=", 1)
            result[key.strip()] = value.strip()

    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit TLS certificate and server chain."
    )
    parser.add_argument("host")
    parser.add_argument("--port", type=int, default=443)
    parser.add_argument("--timeout", type=int, default=5)
    args = parser.parse_args()

    print(f"TLS audit: {args.host}:{args.port} ")

    context = ssl.create_default_context()
    try:
        with socket.create_connection(
            (args.host, args.port),
            timeout=args.timeout,
        ) as raw_socket:
            with context.wrap_socket(
                raw_socket,
                server_hostname=args.host,
            ) as tls_socket:
                print(f"TLS version: {tls_socket.version()}")
                cipher = tls_socket.cipher()
                print(f"Cipher:       {cipher[0] if cipher else 'unknown'}")
                print(
                    "Peer verified: yes "
                    "(certificate accepted by local trust store)"
                )
                print(f"Peer subject:  {tls_socket.getpeercert().get('subject')}")
                print(f"Peer issuer:   {tls_socket.getpeercert().get('issuer')}")
    except ssl.SSLCertVerificationError as exc:
        print("Peer verified: no")
        print(f"Verification error: {exc}")
    except (OSError, ssl.SSLError) as exc:
        print(f"TLS connection error: {exc}")
        sys.exit(1)

    print("\n Certificate chain")
    try:
        raw = run_openssl(args.host, args.port, args.timeout)
    except FileNotFoundError:
        print("OpenSSL executable not found.")
        sys.exit(1)
    except subprocess.TimeoutExpired:
        print("OpenSSL timed out.")
        sys.exit(1)

    certificates = parse_certificates(raw)
    print(f"Certificates received from server: {len(certificates)}")

    if not certificates:
        print("No PEM certificates found in s_client output.")
        print("\nRaw OpenSSL output:")
        print(raw)
        sys.exit(1)

    for index, pem in enumerate(certificates, start=1):
        info = inspect_pem(pem)
        print(f"\n Certificate {index}")
        print(f"Subject: {info.get('subject', 'unknown')}")
        print(f"Issuer:  {info.get('issuer', 'unknown')}")
        print(f"Serial:  {info.get('serial', 'unknown')}")
        print(f"Valid from: {info.get('notBefore', 'unknown')}")
        print(f"Valid until: {info.get('notAfter', 'unknown')}")

        if index == 1 and "notAfter" in info:
            expires = datetime.strptime(
                info["notAfter"], "%b %d %H:%M:%S %Y %Z"
            ).replace(tzinfo=timezone.utc)
            remaining = expires - datetime.now(timezone.utc)
            print(f"Remaining validity: {remaining}")

    print("\n Interpretation")
    if len(certificates) == 1:
        print(
            "The server returned one certificate. This may be a self-signed "
            "certificate or a server that does not send intermediates."
        )
    else:
        print(
            "The server returned multiple certificates. The first is the "
            "leaf/server certificate; following certificates are candidates "
            "for the presented chain."
        )

    print(
        "\nNote: the exact trust result depends on the local CA store. "
        "A server may present a valid-looking chain while still failing "
        "verification on a machine without the required root CA."
    )


if __name__ == "__main__":
    main()
