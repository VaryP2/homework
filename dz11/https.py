
import argparse
import http.server
import pathlib
import ssl


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body = (
            "TLS lab server is working.\n"
            f"Path: {self.path}\n"
            "Protocol: HTTPS\n"
        ).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"[HTTPS] {self.address_string()} - {fmt % args}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run local HTTPS server.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8443)
    parser.add_argument(
        "--cert",
        default="certs/server.crt",
        help="PEM certificate path",
    )
    parser.add_argument(
        "--key",
        default="certs/server.key",
        help="PEM private key path",
    )
    args = parser.parse_args()

    cert = pathlib.Path(args.cert)
    key = pathlib.Path(args.key)

    if not cert.exists() or not key.exists():
        raise SystemExit(
            "Certificate not found. Run: bash scripts/generate_cert.sh"
        )

    httpd = http.server.ThreadingHTTPServer(
        (args.host, args.port),
        Handler,
    )

    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile=str(cert), keyfile=str(key))

    httpd.socket = context.wrap_socket(
        httpd.socket,
        server_side=True,
    )

    print(f"HTTPS server: https://{args.host}:{args.port}/")
    print(f"Certificate:   {cert}")
    print("Minimum TLS:   1.2")
    print("Press Ctrl+C to stop.")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
