# Canary Fleet

A small local fleet registry with two coding tasks in [ISSUES.md](ISSUES.md).
The baseline intentionally has bugs. The GitHub workflow
`.github/workflows/canary-ci.yml` runs only the public tests.

```bash
python app.py
```

Open <http://127.0.0.1:8731>. Try `  van  17  ` in the preview and page through
the fleet. Editing `fleet.py` changes the API behavior without restarting the
server. Refresh the browser after the change. To run the public tests:

```bash
python -m unittest discover -s tests -v
```

Records added in the browser are temporary and reset when the server stops.
