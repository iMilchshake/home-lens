# home-lens

Local, personal backend that exposes environment and system data through a simple queryable API. Set up your data sources once, then query them from any interface — widgets, dashboards, scripts, whatever.

## Setup

### With uv

```bash
uv sync
uv run uvicorn home_lens.app:app --reload
```

### Without uv

```bash
python -m venv .venv
source .venv/bin/activate
pip install .
uvicorn home_lens.app:app --reload
```

The API is available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.
