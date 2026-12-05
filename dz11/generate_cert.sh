#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CERT_DIR="$ROOT_DIR/certs"

mkdir -p "$CERT_DIR"

openssl req \
  -x509 \
  -newkey rsa:2048 \
  -sha256 \
  -days 365 \
  -nodes \
  -keyout "$CERT_DIR/server.key" \
  -out "$CERT_DIR/server.crt" \
  -subj "/C=RU/ST=Lab/L=Lab/O=Network Programming/OU=Security/CN=localhost" \
  -addext "subjectAltName=DNS:localhost,IP:127.0.0.1" \
  -addext "basicConstraints=critical,CA:FALSE" \
  -addext "keyUsage=critical,digitalSignature,keyEncipherment" \
  -addext "extendedKeyUsage=serverAuth"

chmod 600 "$CERT_DIR/server.key"

echo
echo "Generated:"
echo "  $CERT_DIR/server.key"
echo "  $CERT_DIR/server.crt"
echo
echo "Certificate summary:"
openssl x509 -in "$CERT_DIR/server.crt" -noout \
  -subject -issuer -serial -dates -ext subjectAltName -ext basicConstraints
