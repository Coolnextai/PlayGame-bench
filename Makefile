PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE = 1

.PHONY: verify verify-archive test charts

verify:
	$(PYTHON) benchmarks/smb1-three-stage/score.py
	$(PYTHON) benchmarks/world-1-1/score.py

verify-archive:
	$(PYTHON) archive/smb1-v2/score.py

test:
	$(PYTHON) -m unittest discover -s benchmarks/smb1-three-stage/tests -v
	cd archive/smb1-v2 && $(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) -m unittest discover -s benchmarks/world-1-1/tests -v
	$(PYTHON) -m unittest discover -s tools/tests -v
	$(PYTHON) -m unittest discover -s archive/smb1-v1 -v

charts:
	$(PYTHON) benchmarks/smb1-three-stage/charts.py
