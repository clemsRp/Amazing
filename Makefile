NAME = a_maze_ing.py
EXEC = python3
DEBUGER = pdb

wheel:
	$(EXEC) -m build --outdir .

install:
	pip install mlx-2.2-py3-none-any.whl; \
	pip install mazegen-1.0.0-py3-none-any.whl

uninstall:
	pip uninstall mlx-2.2-py3-none-any.whl; \
	pip uninstall mazegen-1.0.0-py3-none-any.whl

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

.PHONY: wheel install uninstall run debug lint clean