install:
	uv sync

run-brain-games:
	uv run brain-games

rebuild:
	# remove deprecated build archive .dist/
	rm -rf dist/
	# rebuild new *.whl with updated src/code 
	uv build
	# reinstall new build into OS
	uv tool install --reinstall dist/*.whl

lint:
    uv run ruff check src