ifeq ($(OS),Windows_NT)
PYTHON ?= .venv/Scripts/python.exe
else
PYTHON ?= .venv/bin/python
endif

.PHONY: data baselines quantum cascade evaluate diagnostics report test serve demo all
data:
	$(PYTHON) -m src.data.prepare
quantum: data
	$(PYTHON) -m src.hybrid.qsvm
baselines: data
	$(PYTHON) -m src.baselines.train
cascade:
	$(PYTHON) -m src.hybrid.cascade
evaluate:
	$(PYTHON) -m src.evaluate.final
diagnostics:
	$(PYTHON) -m src.diagnostics.run
	$(PYTHON) -m src.diagnostics.scaling
report:
	$(PYTHON) -m src.evaluate.report
test:
	$(PYTHON) -m pytest tests -q
serve:
	$(PYTHON) -m uvicorn src.serve.api:app --host 0.0.0.0 --port 8000
demo:
	$(PYTHON) -m streamlit run app/streamlit_demo.py
all: data
	$(PYTHON) -m src.hybrid.qsvm
	$(PYTHON) -m src.baselines.train
	$(PYTHON) -m src.hybrid.cascade
	$(PYTHON) -m src.evaluate.final
	$(PYTHON) -m src.diagnostics.run
	$(PYTHON) -m src.diagnostics.scaling
	$(PYTHON) -m src.evaluate.report
