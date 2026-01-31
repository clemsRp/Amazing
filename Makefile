
EXEC = python3
DEBUGER = pdb

CACHE = __pycache__

NAME = a_maze_ing.py

run:
	$(EXEC) $(NAME)

debug:
	$(EXEC) -m $(DEBUGER)$(NAME)

clean:
	rm -rf $(CACHE)

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

.PHONY: run debug clean lint
