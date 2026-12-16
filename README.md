# Network Monitoring Tool

A dependency-free Python network monitor for checking host reachability, testing TCP ports, measuring connection latency, recording uptime history, and viewing results in a local browser dashboard.

## Features

- Check host reachability by attempting HTTPS (port 443), then HTTP (port 80).
- Check a specific TCP port and measure successful connection time in milliseconds.
- Run one-off checks or continuous scheduled monitoring at a configurable interval.
- Stop continuous monitoring safely with Ctrl+C; choose a finite run count or monitor indefinitely.
- Persist every result in a local SQLite database.
- Calculate per-target uptime percentages and average successful latency.
- View overall uptime, target summaries, and recent checks in a browser dashboard.
- Filter recent dashboard results by target and UP/DOWN status.
- Configure connection timeout, monitoring interval, history database, and dashboard host/port.
- Run automated unit tests with Python's standard library and GitHub Actions.

> Host checks use TCP connectivity, not ICMP ping or a full HTTP request. A host may be online while both tested ports are blocked.

## Requirements

- Python 3.9 or later
- No third-party packages required

## Getting started

```bash
git clone https://github.com/inshalashraf/network-monitoring-tool.git
cd network-monitoring-tool
python -m monitor.cli example.com
```

Check a host and a specific TCP port:

```bash
python -m monitor.cli example.com --port 22
```

Set a custom timeout and history database:

```bash
python -m monitor.cli example.com --timeout 5 --history data/network_history.db
```

## Continuous monitoring

Run 10 monitoring cycles, five seconds apart:

```bash
python -m monitor.cli example.com --interval 5 --count 10
```

Monitor continuously until you press Ctrl+C:

```bash
python -m monitor.cli example.com --interval 30 --count 0
```

Each cycle checks the host (and the optional TCP port), prints the result, and appends it to SQLite. The final historical summary includes all recorded checks in the selected database.

## Local dashboard

Start the dashboard:

```bash
python -m monitor.dashboard
```

Open **http://127.0.0.1:8000** in your browser. The dashboard displays:

- Number of monitored targets and total checks
- Overall uptime percentage
- Per-target uptime, successful check count, and average latency
- The 50 most recent results, including failures and error messages
- Filters for an individual target and UP/DOWN status

Use the same database file as the CLI:

```bash
python -m monitor.dashboard --database network_history.db --port 8000
```

The dashboard refreshes every 30 seconds. It reads history only; the CLI performs checks. By default, the server binds to localhost so the dashboard is not exposed to your network.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
network-monitoring-tool/
├── .github/workflows/tests.yml
├── monitor/
│   ├── __init__.py
│   ├── checks.py
│   ├── cli.py
│   ├── dashboard.py
│   ├── history.py
│   └── scheduler.py
└── tests/
    ├── test_checks.py
    ├── test_dashboard.py
    ├── test_history.py
    └── test_scheduler.py
```

## Scope and safety

Use this tool only to monitor systems and networks you own or are authorised to test. It performs basic availability checks; it is not a vulnerability scanner or a substitute for a production monitoring platform. Continuous checks should use a sensible interval to avoid generating unnecessary traffic.
