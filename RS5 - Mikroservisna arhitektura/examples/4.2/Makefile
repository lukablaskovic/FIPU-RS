PYTHON ?= python3
SERVISI := katalog narucivanje placanje client

katalog := 8180 'exec $(PYTHON) katalog_servis/katalog_servis.py'
narucivanje := 8181 'exec $(PYTHON) narucivanje_servis/narucivanje_servis.py'
placanje := 8182 'exec $(PYTHON) placanje_servis/placanje_servis.py'
client := 5175 'exec npm --prefix react_client run dev -- --strictPort'

.PHONY: all $(SERVISI) databases

all:
	@$(PYTHON) ../pokreni_webshop.py $(foreach servis,$(SERVISI),$($(servis)))

$(SERVISI):
	@$(PYTHON) ../pokreni_webshop.py $($@)

databases:
	$(PYTHON) izradi_baze.py
