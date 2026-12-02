VENV = .venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip
MAIN = a_maze_ing.py
CONFIG = config.txt

 MiniLibX wheel from the 42 package: use the one for your distro
# (ubuntu/ or fedora/), after extracting mlx-2.2.tgz in the project folder
MLX= mlx-2.2/ubuntu/mlx-2.2-py3-none-any.whl

.PHONY = install run debug clean lint

install:
	python3 -m venv $(VENV)
	$(PIP) install flake8 mypy $(MLX)

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
# skips the .venv file
	find . -path ./$(VENV) -prune -o -type d -name __pycache__ -prune \
		-exec rm -rf {} +
	rm -rf .mypy_cache

lint:
	$(VENV)/bin/flake8 .
	$(VENV)/bin/mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs