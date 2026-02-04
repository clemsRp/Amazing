NAME = a_maze_ing.py
EXEC = python3
DEBUGER = pdb

install:
	unzip dist/mazegen-1.0.0-py3-none-any.whl
	unzip mlx-2.2-py3-ubuntu-any.whl

run:
	$(EXEC) $(NAME) config.txt

debug:
	$(EXEC) -m $(DEBUGER) $(NAME) config.txt

lint:
	flake8 . --exclude=mlx
	mypy . --exclude-dir 'mlx' \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	flake8 . --exclude=mlx
	mypy . --strict --exclude-dir 'mlx'

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
	rm -rf .pytest_cache
	rm -rf *.pyc

.PHONY: install run debug lint lint-strict clean