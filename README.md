# AMD General AI Agent

## Run

```bash
docker build -t amd-agent .

docker run \
-e FIREWORKS_API_KEY=... \
-e FIREWORKS_BASE_URL=... \
-e ALLOWED_MODELS=... \
-v ./input:/input \
-v ./output:/output \
amd-agent