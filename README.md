# AI Supervisor — Public Starter

An **offline, standalone demonstration** of evidence-gated task tracking, persistent SQLite state, and idempotent submission. It is an original minimal starter prepared for a future open-source release. **It is not a copy of, or a functional replacement for, the private AI Development Supervisor.** It has no AI provider adapter, MCP connection, live sandboxing, remote project control, or autonomous task execution.

## Demo

Requirements: Python 3.11+.

```bash
python -m pip install -e .
ais-public --database demo.sqlite3 submit example "Confirm exact result" "verified"
ais-public --database demo.sqlite3 verify example "verified"
ais-public --database demo.sqlite3 status
```

To run tests:

```bash
python -m pip install pytest
python -m pytest -q
```

All demo commands operate only on the explicitly selected local SQLite file and make no network requests.

## Roadmap for a safe real release

The private system includes substantial existing work on schedulers, policy boundaries, provider adapters, verification, and recovery. Releasing that existing source requires a deliberate file-by-file review of code, documentation, licenses, and *all Git history*; importing its full history into a public repository is unsafe without completing that review. This starter intentionally imports none of the private repository's source or operational records.

## License

**No public open-source license is claimed yet.** See `LICENSE-PROPOSED-MIT.txt` for the proposed license text. The copyright owner should review and approve it before the repository is described as open source. A public repository without an open-source license is source-available, not necessarily open-source licensed.

## Disclaimer

Independent project, not affiliated with or endorsed by Anthropic, OpenAI, or any model provider.
