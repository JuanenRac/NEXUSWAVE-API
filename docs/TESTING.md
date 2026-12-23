# Tests

```bash
python -m unittest discover -s tests
```

| File | What it checks |
|---|---|
| `test_contract_files.py` | versions, references and the description of the chain status |
| `test_refs.py` | the resolution of references |
| `test_api_doc.py` | [API.md](API.md) matches the contract files and every operation has a summary |

The contract files are not validated against the OpenAPI or AsyncAPI meta-schemas.
