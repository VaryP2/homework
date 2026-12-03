PYTHON ?= python

install:
	$(PYTHON) -m pip install -r requirements.txt

server:
	$(PYTHON) -m src.grpc_async_demo.server

sync-client:
	$(PYTHON) -m src.grpc_async_demo.sync_client

async-client:
	$(PYTHON) -m src.grpc_async_demo.async_client

benchmark:
	$(PYTHON) -m src.grpc_async_demo.benchmark --requests 10 --delay-ms 100

test:
	$(PYTHON) -m unittest discover -s tests -v
