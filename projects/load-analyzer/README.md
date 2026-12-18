# load-analyzer

Reads a load test results CSV and prints per-endpoint latency percentiles
(p50, p90, p99) and error rate, slowest endpoint first.

## Usage

    python3 load_analyzer.py sample_results.csv

## Example output

    endpoint     count    p50    p90    p99  errors
    /search          4    380   2200   2200   25.0%
    /checkout        3    720   1800   1800   33.3%
    /login           3     95    120    120    0.0%

## Input format

A CSV with a header row and at least these columns:
`endpoint`, `status`, `latency_ms`. Extra columns are ignored.

## How it works

- Percentiles use the nearest-rank method on each endpoint's latencies.
- An error is any 5xx response. 4xx responses count as requests but not errors.
- Endpoints are sorted by p99, worst first.

## Notes

- On small samples, high percentiles land on the slowest request: with
  fewer than about 100 requests per endpoint, p99 is effectively the max.
- Requires Python 3. No third-party packages.