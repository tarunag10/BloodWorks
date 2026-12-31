# Contributing

```sh
export PATH="$HOME/.blood/bin:$PATH"
export BLOOD_CC="$HOME/.local/clang18/bin/clang"
blood pkg lock && blood pkg fetch
blood check && blood lint && blood test && blood test --engine native
blood bench
python3 scripts/fleet_ledger.py   # refresh docs/FLEET_VERIFICATION.md + catalog.json
```

- `packages/core` stays pure (no host capabilities); applications pin it by immutable revision.
- Keep every member check/lint/test green; CI must be green for the pushed HEAD before recording a change in the catalog.
- Record version, HEAD and CI evidence in `catalog.json` and regenerate the ledger.
