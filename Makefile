all:
	make build
	make test

build:
	make requirements

test:
	make test_runner

requirements:
	pip install -r requirements.txt

build_requirements:
	pip install -r requirements.txt

setup:
	python3 setup.py

run:
	python3 -m src.__main__

integration:
	make test_integration

clean:
	rm -rf build dist *.egg-info

.PHONY: all build test requirements build_requirements setup run integration clean
