# node-health

A small Python health check for a Linux node. Checks disk usage, network
interfaces, and available memory, prints one line per check, and exits
non-zero if anything is wrong.

## Usage

    python3 node_health.py

## Example output

    [OK] DiskCheck
    [OK] InterfaceCheck
    [FAIL] MemoryCheck: Only 7.4% memory available
    3 checks, 1 failed

## What it checks

- **Disks:** any filesystem at or above 80% used. Read-only and in-memory
  filesystems (squashfs, iso9660, tmpfs) are excluded, since they report
  full by design.
- **Interfaces:** any interface not in the UP state, from `ip -j link`.
  Loopback is skipped, as it always reports UNKNOWN.
- **Memory:** available memory below 10% of total, from `free -m`.

## Exit codes

- `0`: all checks passed
- `1`: at least one check failed, or could not run

A check that cannot run counts as a failure, so a broken check is never
mistaken for a healthy node.

## Design notes

- Commands run through a single `run()` helper that passes arguments as a
  list (never `shell=True`), applies a timeout, and handles a missing
  command, a non-zero exit, and partial output.
- Each check returns `None` (could not run), `[]` (healthy), or a list of
  problem messages. Adding a check is one entry in the `checks` list.
- Requires Python 3 and Linux (`df`, `ip`, `free`). No third-party packages.