.PHONY: help install test lint format clean dist upload

help:
	@echo "Saxophone Separator - Available commands:"
	@echo ""
	@echo "  install      - Install dependencies"
	@echo "  install-dev  - Install with development dependencies"
	@echo "  test         - Run tests"
	@echo "  lint         - Run linter (flake8)"
	@echo "  format       - Format code with black"
	@echo "  format-check - Check code formatting"
	@echo "  clean        - Remove build artifacts"
	@echo "  dist         - Build distribution packages"
	@echo "  upload       - Upload to PyPI"
	@echo "  example      - Run example script"
	@echo ""

install:
	pip install -r requirements.txt

install-dev: install
	pip install pytest black flake8 pytest-cov twine build pre-commit
	pre-commit install

test:
	pytest --cov=sax_separator --cov-report=term-missing

lint:
	flake8 sax_separator/ cli.py tests/ --max-line-length=88 --extend-ignore=E203

format:
	black sax_separator/ cli.py tests/ example.py

format-check:
	black --check sax_separator/ cli.py tests/ example.py

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

dist: clean
	python -m build

upload: dist
	twine upload dist/*

example:
	python example.py
