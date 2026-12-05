PYTHON ?= python

hash:
	$(PYTHON) scripts/hash_compare.py "hello world" --key "secret-key"

cert:
	bash scripts/generate_cert.sh

inspect:
	$(PYTHON) scripts/inspect_cert.py certs/server.crt

server:
	$(PYTHON) scripts/https_server.py

audit:
	$(PYTHON) scripts/audit_tls.py example.com

test:
	$(PYTHON) -m unittest discover -s tests -v

all:
	$(MAKE) hash
	$(MAKE) cert
	$(MAKE) inspect
	$(MAKE) test
