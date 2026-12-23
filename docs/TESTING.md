# Tests

```bash
python -m unittest discover -s tests
```

| File | What it checks |
|---|---|
| `test_contract_files.py` | versions, references and the description of the chain status |
| `test_refs.py` | the resolution of references |
| `test_contract_rules.py` | the version prefix, that no published operation disappears, deprecation notices, the roles of each operation, a schema for every answer and the rate limits |
| `test_api_doc.py` | [API.md](API.md) matches the contract files and every operation has a summary |

NEXUSWAVE-SERVER runs a test that starts its server, calls every operation and compares each status and body with this contract.

The contract files are not validated against the OpenAPI or AsyncAPI meta-schemas.
