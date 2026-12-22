# GRACE metric: library, unit tests and reproduction of the paper's tables (CPU only).
#
# Build:  docker build -t osrr/tohoku-nlp__grace:demo .
# Run:    docker run --rm osrr/tohoku-nlp__grace:demo
#
# The run executes the unit tests, the parameter-explorer notebook (headless) and
# docker/reproduce_tables.py, which recomputes Tables I-III and the rank
# correlations of the IROS 2026 paper and ends with "[demo] RESULT: PASS" or "FAIL".
#
# To keep the redrawn figures (Figs. 1-3) and the scores as CSV:
#   mkdir -p out && chmod a+w out
#   docker run --rm -e OUTPUT_DIR=/out -v "$PWD/out:/out" osrr/tohoku-nlp__grace:demo
FROM python:3.12-slim-bookworm

ENV PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1 PYTHONDONTWRITEBYTECODE=1 \
    MPLBACKEND=Agg

RUN pip install \
    hatchling==1.27.0 pytest==8.4.2 numpy==2.3.3 matplotlib==3.10.6 \
    ipywidgets==8.1.7 nbconvert==7.16.6 ipykernel==6.30.1

WORKDIR /opt/grace
COPY . .
# Upstream pyproject.toml does not parse: the "classifiers" list has no closing bracket.
# Close it in the image only when that is still the case.
RUN python -c "import tomllib; tomllib.load(open('pyproject.toml', 'rb'))" 2>/dev/null \
    || sed -i 's/^dependencies = \[\]/]\n&/' pyproject.toml
RUN pip install --no-build-isolation --no-deps .

RUN useradd --create-home demo
USER demo
CMD ["bash", "docker/run_demo.sh"]
