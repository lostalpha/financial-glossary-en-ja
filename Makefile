.PHONY: help install validate build stats prompt collect extract test clean

help:
	@echo "Targets:"
	@echo "  install   Install Python dependencies"
	@echo "  validate  Validate all term YAML against the schema"
	@echo "  build     Regenerate build/ artifacts (JSON, prompts, stats)"
	@echo "  stats     Print coverage statistics"
	@echo "  prompt    Print the neutral EN->JA translation system prompt"
	@echo "            (STYLE=gpif make prompt for a house style)"
	@echo "  collect   Fetch bilingual sources into the corpus"
	@echo "  extract   Propose new term candidates from the corpus"
	@echo "  test      Run the test suite"

install:
	pip install -r requirements.txt pytest

validate:
	python -m src.cli validate

build:
	python -m src.cli build

# Regenerate the packed Markdown glossary (GLOSSARY.md) + all artifacts.
glossary: build
	@echo "Wrote GLOSSARY.md"

stats:
	python -m src.cli stats

STYLE ?=
prompt:
	@python -m src.cli prompt $(if $(STYLE),--style $(STYLE),)

collect:
	python -m src.cli collect

extract:
	python -m src.cli extract

test:
	python -m pytest tests/ -q

clean:
	rm -rf build/ data/raw/ data/corpus/*.jsonl
