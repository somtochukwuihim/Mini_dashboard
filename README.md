# Support Ticket Dashboard

A small Python command-line tool that reads a JSON file of support tickets and prints a quick status overview: how many tickets are open or closed, how many are high priority, and which customer(s) have the most open tickets.

Built as a hands-on project to practise the day-to-day skills of a Product Support Engineer: parsing data, automating repetitive checks, spotting trends, and writing defensive scripts that fail gracefully.

## What It Does

Given a file of tickets, the script reports:

| Metric | Description |
|---|---|
| **Open tickets** | Total tickets with `status: "open"` |
| **Closed tickets** | Total tickets with `status: "closed"` |
| **High priority tickets** | Total tickets with `priority: "high"` |
| **Customer with most open tickets** | The customer(s) with the highest number of open tickets (ties are all shown) |

**Why it's useful:** a support team can see the current queue at a glance, spot ticket spikes, and identify which customers need urgent attention, without opening a spreadsheet.

## Requirements

- Python 3.9+
- No third-party libraries (uses only `json` and `sys` from the standard library)

## Usage

```bash
python mini_dashboard.py <path_to_json_file>
```

Example using the included sample data:

```bash
python mini_dashboard.py ./mini_dashboard_practice_file.json
```

To save the report to a file:

```bash
python mini_dashboard.py ./mini_dashboard_practice_file.json > output.txt
```

## Input Format

The script expects a JSON list of ticket objects:

```json
[
    {"customer": "Acme", "status": "open", "priority": "high"},
    {"customer": "Beta", "status": "closed", "priority": "low"}
]
```

| Field | Expected values |
|---|---|
| `customer` | Customer name (string) |
| `status` | `open` or `closed` |
| `priority` | `low`, `medium` or `high` |

If a ticket is missing a field, the script treats it as `"missing"` instead of crashing.

## Example Output

Running against the sample file:

```
=========SUPPORT DASHBOARD===========

Open Tickets: 5

Closed Tickets: 3

High Priority Tickets: 5

Customer with Most Ticket: 
Acme, Gamma (2)
=====================================
```

Acme and Gamma are tied with 2 open tickets each, so both are listed. If there are no open tickets, the customer line shows `None (0)`.

## Error Handling

The script prints a clear message and exits with code `1` (so it can be used safely in other scripts) when:

| Problem | Message |
|---|---|
| No file path is given | Usage instructions |
| The path does not exist | File does not exist, check the name/extension/path |
| The path is a directory, or can't be opened | Cannot read this path |
| The file is not valid JSON | The file exists but does not contain valid JSON |
| The JSON is not a list of ticket objects | Expected a JSON list of ticket objects |
| The list is empty | No tickets found in the file |

## Project Structure

```
.
├── mini_dashboard.py                    # The dashboard script
├── mini_dashboard_practice_file.json    # Sample ticket data
└── README.md
```

Inside `mini_dashboard.py`:

- `reader()` opens the file, parses the JSON and validates it
- `counter()` counts tickets matching any key/value pair
- `customer_with_most_open_ticket()` finds the customer(s) with the most open tickets
- `main()` runs everything and prints the dashboard

## How the Script Evolved

This project was built iteratively. Each step fixed a real problem or removed a redundancy:

1. **Initial commit:** first working version.
2. **Read the file once:** refactored so the JSON is loaded a single time and passed to the functions that need it (DRY principle).
3. **Tie-aware winner:** `customer_with_most_open_ticket` now returns every customer in a tie, not just one.
4. **Reusable `counter` function:** one function that loops through tickets and counts matches for any key/value pair, replacing repeated code.
5. **Defensive programming:** used `.get()` so a missing key doesn't crash the script, and added `sys.argv` so the file path is passed on the command line instead of being hardcoded.
6. **Bug fixes and error handling:** fixed remaining bugs and added checks for missing files, directories and invalid JSON.
7. **Type hinting, a separate reader and input validation:** added type hints, moved file reading into its own `reader()` function, made every error exit with code `1`, added a check that the JSON is a list of ticket objects, handled empty files, removed unused imports, and caught permission errors so a folder path also fails cleanly on Windows.

## Ideas for Future Improvements

- Add a breakdown by priority (low / medium / high) rather than only high
- Accept a `--status` or `--customer` filter
- Export the report as CSV or JSON
- Add unit tests for `counter` and `customer_with_most_open_ticket`

## About

This project was created as part of a self-study path toward a Product Support Engineer role. Feedback and suggestions are welcome.
