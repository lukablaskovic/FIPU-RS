PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
SERVISI := katalog narucivanje placanje client
PROTO := protokoli/placanje.proto
PRIPREMI_PROTO := if [ ! -f protokoli/placanje_pb2.py ] || [ ! -f protokoli/placanje_pb2_grpc.py ] \
	|| [ "$(PROTO)" -nt protokoli/placanje_pb2.py ] || [ "$(PROTO)" -nt protokoli/placanje_pb2_grpc.py ]; then \
		$(PYTHON) -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. $(PROTO); \
	fi

katalog := 8280 'exec $(PYTHON) katalog_servis/katalog_servis.py'
narucivanje := 8281 'exec $(PYTHON) narucivanje_servis/narucivanje_servis.py'
placanje := 8282,50051 'exec $(PYTHON) placanje_servis/placanje_servis.py'
client := 8000 'command -v nginx >/dev/null || { echo "Instalirajte NGINX za pokretanje gatewaya." >&2; exit 1; }; \
	npm --prefix react_client run build && mkdir -p .nginx && \
	exec nginx -e stderr -p "$$PWD/" -c nginx.conf -g "daemon off;"'

.PHONY: all $(SERVISI) databases grpc gateway proto setup

all:
	@$(PYTHON) ../pokreni_webshop.py --priprema '$(PRIPREMI_PROTO)' $(foreach servis,$(SERVISI),$($(servis)))

katalog client:
	@$(PYTHON) ../pokreni_webshop.py $($@)

narucivanje placanje:
	@$(PYTHON) ../pokreni_webshop.py --priprema '$(PRIPREMI_PROTO)' $($@)

grpc: placanje

gateway: client

proto:
	@$(PRIPREMI_PROTO)

setup:
	$(PYTHON) -m venv .venv
	.venv/bin/python -m pip install aiohttp grpcio-tools
	npm --prefix react_client ci
	$(MAKE) proto PYTHON=.venv/bin/python

databases:
	$(PYTHON) izradi_baze.py
