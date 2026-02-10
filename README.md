# Docker Assignment 1: Two-Container Stack

## What This Project Does

This project demonstrates a multi-container Docker application using PostgreSQL and Python. The PostgreSQL container initializes a database with trip data, while the Python container connects to it, executes SQL queries to compute statistics (total trips, average fare by city, and top trips by duration), and outputs the results both to the terminal and to a JSON file.

## Project Structure

```
.
├── app/
│   ├── Dockerfile        # Python app container
│   └── main.py           # Query logic and JSON output
├── db/
│   ├── Dockerfile        # PostgreSQL container
│   └── init.sql          # Schema and seed data
├── out/                  # Output directory (created automatically)
│   └── summary.json      # Generated report
├── compose.yml           # Docker Compose configuration
├── Makefile              # Convenience commands
└── README.md
```

## Commands

### Start the Stack

```bash
make up
```

This builds the images and starts both containers. The app waits for the database to be healthy before running.

### Stop the Stack

```bash
make down
```

Stops containers and removes volumes.

### Clean and Restart

```bash
make all
```

Cleans the output directory, rebuilds, and runs the stack.

### Build Only

```bash
make build
```

Builds the app image without starting containers.

### Clean Output

```bash
make clean
```

Stops containers, removes volumes, and clears the `out/` directory.

## Output Location

Results are written to:

```
./out/summary.json
```

## Example Output

```json
{
  "total_trips": 6,
  "avg_fare_by_city": [
    {
      "city": "Charlotte",
      "avg_fare": 16.25
    },
    {
      "city": "New York",
      "avg_fare": 19.0
    },
    {
      "city": "San Francisco",
      "avg_fare": 20.25
    }
  ],
  "top_by_minutes": [
    {
      "city": "San Francisco",
      "minutes": 28,
      "fare": 29.3
    },
    {
      "city": "New York",
      "minutes": 26,
      "fare": 27.1
    },
    {
      "city": "Charlotte",
      "minutes": 21,
      "fare": 20.0
    },
    {
      "city": "Charlotte",
      "minutes": 12,
      "fare": 12.5
    },
    {
      "city": "San Francisco",
      "minutes": 11,
      "fare": 11.2
    },
    {
      "city": "New York",
      "minutes": 9,
      "fare": 10.9
    }
  ]
}
```

## Troubleshooting

### Database Not Ready

The app uses a health check and retry logic to wait for PostgreSQL. If you see "Waiting for database..." messages, this is normal startup behavior. If the app exits with "Could not connect to database", try:

```bash
make down
make up
```

### Permission Denied on `out/` Directory

If you encounter permission errors writing to `out/`:

```bash
sudo chown -R $(whoami) out/
# or
chmod 755 out/
```

### Port Conflicts

If port 5432 is already in use, stop any local PostgreSQL instances or modify the `compose.yml` to use a different port.

### Stale Containers or Volumes

If data seems outdated or containers behave unexpectedly:

```bash
make clean
make up
```

### View Container Logs

```bash
docker compose logs db     # Database logs
docker compose logs app    # Application logs
```

## Configuration

Environment variables (set in `compose.yml`):

| Variable    | Default    | Description                   |
| ----------- | ---------- | ----------------------------- |
| `DB_HOST`   | `db`       | Database hostname             |
| `DB_PORT`   | `5432`     | Database port                 |
| `DB_USER`   | `appuser`  | Database username             |
| `DB_PASS`   | `secretpw` | Database password             |
| `DB_NAME`   | `appdb`    | Database name                 |
| `APP_TOP_N` | `10`       | Number of top trips to return |
