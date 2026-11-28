# Local development API and CLI

Run from `repository root`. Python 3 standard library, no external dependencies.

```sh
python3 app.py operations
python3 app.py demo <operation>
python3 app.py run <operation> --json '{}'
python3 app.py serve --port 8104
curl http://127.0.0.1:8104/v1/operations
python3 -m unittest discover -s tests -v
```

POST JSON to `/v1/<operation>`; GET /health and /v1/operations. Loopback only; no public deployment, authentication or production guarantees. Put a reviewed authenticated gateway in front before remote access.

## Integration opportunities
Aztec Empires project revenue splits; Aztec Tribes contractor milestone approvals; NFN campaign commission accounting. No actual custody or transfer.

## Requirements source
https://docs.gno.land/builders/getting-started/
