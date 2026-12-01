# Relay testing materials

Manual tests for the `limits.header_read_timeout` option in [getsentry/relay](https://github.com/getsentry/relay), for issue [#6711](https://github.com/getsentry/relay/issues/6711).

## Screenshots

1. `screenshots/01-code-checks.png` shows `cargo fmt`, `cargo clippy` and the start of `cargo test -p relay-config`.
2. `screenshots/02-unit-tests-and-custom-relay.png` shows the tests passing and the Relay with `header_read_timeout: 10` starting on port 3001.
3. `screenshots/03-default-relay.png` shows the Relay with the default setting starting on port 3000.
4. `screenshots/04-manual-test-results.png` shows the results of tests A to G.

## Test files

- `manual-test/default/config.yml` runs Relay on port 3000 with the default of 5 seconds.
- `manual-test/custom/config.yml` runs Relay on port 3001 with `header_read_timeout: 10`.
- `manual-test/idle_test.py` sends two requests on one connection with a pause between them.
- `manual-test/slow_header_test.py` sends part of a request's headers, waits, then sends the rest.

## How to run

From the Relay repo, on the PR branch:

```sh
cargo build -p relay
./target/debug/relay -c manual-test/default run   # terminal 1
./target/debug/relay -c manual-test/custom run    # terminal 2
```

In a third terminal:

```sh
cd manual-test
python3 idle_test.py 3000 3          # A: default, idle 3s
python3 idle_test.py 3000 7          # B: default, idle 7s
python3 idle_test.py 3001 7          # C: set to 10, idle 7s
python3 idle_test.py 3001 12         # D: set to 10, idle 12s
python3 slow_header_test.py 3000 7   # E: default, slow headers 7s
python3 slow_header_test.py 3001 7   # F: set to 10, slow headers 7s
python3 slow_header_test.py 3001 12  # G: set to 10, slow headers 12s
```

## Results

| Test | Setting | Wait | Result |
|---|---|---|---|
| A | default (5s) | idle 3s | connection still open |
| B | default (5s) | idle 7s | Relay closed the connection |
| C | 10s | idle 7s | connection still open |
| D | 10s | idle 12s | Relay closed the connection |
| E | default (5s) | slow headers 7s | Relay closed the connection |
| F | 10s | slow headers 7s | got `200 OK` |
| G | 10s | slow headers 12s | Relay closed the connection |
