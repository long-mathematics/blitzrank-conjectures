PYTHON ?= python3
TECTONIC ?= tectonic

.PHONY: verify paper

verify:
	$(PYTHON) code/verify_density.py
	$(PYTHON) code/verify_certificates.py --large
	$(PYTHON) code/verify_depth_bound.py
	$(PYTHON) code/verify_epoch_extension.py
	$(PYTHON) code/verify_pairwise_bounds.py --full
	$(PYTHON) code/verify_shadow_entropy.py
	$(PYTHON) code/exact_forest.py --check
	$(PYTHON) code/verify_rotation.py
	$(PYTHON) code/verify_transitive_rotation.py

paper:
	cd paper && $(TECTONIC) uniform_counterexample.tex
	cd paper && $(TECTONIC) query_bounds.tex
