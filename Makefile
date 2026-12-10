install:
	uv sync

run-brain-games:
	uv run brain-games

build:
	uv tool install dist/*.whl