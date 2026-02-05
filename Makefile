NAME = a_maze_ing.py
EXEC = python3
DEBUGER = pdb

build:
	$(EXEC) -m build

install:
	unzip mlx-2.2-py3-ubuntu-any.whl; \
	pip install dist/mazegen-1.0.0-py3-none-any.whl

uninstall:
	rm -rf mlx mlx-2.2.dist-info
	pip uninstall dist/mazegen-1.0.0-py3-none-any.whl

run:
	$(EXEC) $(NAME) config.txt

debug:
	$(EXEC) -m $(DEBUGER) $(NAME) config.txt

lint:
	flake8 . --exclude='mlx'
	mypy .
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
	rm -rf .pytest_cache
	rm -rf *.pyc

.PHONY: install uninstall run debug lint clean