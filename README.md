# hermes-app-template

Package a single-run Python application with uv and Docker. [The entry point](app.py) prints `{"app": "hermes", "status": "ok"}` and exits. Replace the sample function with your workload. This smoke test only checks startup.

## Build and run

```sh
uv sync --locked
uv run --locked python app.py
docker build -t hermes-example .
docker run --rm hermes-example
```

The image runs as UID 10001. When adding modules, update both the Dockerfile and .dockerignore. Run `uv lock` after changing dependencies.

## Try the example

Use Python 3.12 in a fresh virtual environment from the repository root.

```sh
python app.py
python -m unittest -v
```

## Related work

[ontology-shacl-starter](https://github.com/TheAlgoDev/ontology-shacl-starter) · [Thompson Axiomata LLC](https://thompsonaxiomata.com/)
