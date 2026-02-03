NAME = a_maze_ing.py
EXEC = python3
DEBUGER = pdb

install:
	$(EXEC) -m pip install -r requirements.txt

run:
	$(EXEC) $(NAME) config.txt

debug:
	$(EXEC) -m $$(DEBUGER) (NAME) config.txt

lint:
	flake8 .
	mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
	rm -rf .pytest_cache
	rm -rf *.pyc

.PHONY: install run debug lint lint-strict clean