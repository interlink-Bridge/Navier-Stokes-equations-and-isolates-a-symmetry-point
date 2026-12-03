PYTHON ?= python

verify:
	$(PYTHON) verification/check_thresholds.py

pdf:
	cd paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

clean:
	cd paper && latexmk -C
