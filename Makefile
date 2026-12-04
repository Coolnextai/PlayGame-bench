PYTHON ?= python3
export PYTHONDONTWRITEBYTECODE = 1

.PHONY: verify test

verify:
	$(PYTHON) benchmarks/short-tasks/score.py
	$(PYTHON) benchmarks/world-1-1/score.py

test:
	cd benchmarks/short-tasks && $(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) -m unittest discover -s benchmarks/world-1-1/tests -v
	$(PYTHON) -m unittest discover -s tools/tests -v
	$(PYTHON) -m unittest discover -s archive/smb1-v1 -v
