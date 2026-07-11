# AMD General AI Agent

## Build

```bash
docker build -t amd-agent .
```

## Run

The evaluation harness mounts:

- /input/tasks.json
- /output/

The application automatically:

1. Reads `/input/tasks.json`
2. Processes every task
3. Writes `/output/results.json`

No manual configuration is required.