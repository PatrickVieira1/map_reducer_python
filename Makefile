install:
	pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check src tests

run:
	python -m mapreduce_wordcount.cli data/beyond-good-and-evil.txt --top 20
