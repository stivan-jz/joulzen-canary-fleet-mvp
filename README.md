# Canary Fleet

A small local fleet registry with two coding tasks in [ISSUES.md](ISSUES.md).
The baseline intentionally has bugs. The GitHub workflow
`.github/workflows/canary-ci.yml` runs only public tests. In a LAB-101 demo it
checks LAB-101; a fresh LAB-102 demo starts with LAB-101 fixed and checks both
issues.

```bash
python app.py
```

Open <http://127.0.0.1:8731>. Try `  van  17  ` in the preview and page through
the fleet. Editing `fleet.py` changes the API behavior without restarting the
server. Refresh the browser after the change. For LAB-101, run its public test:

```bash
python -m unittest discover -s tests -p test_issue_101.py -v
```

The full suite still fails on the unfinished LAB-102 feature at that stage.
For LAB-102, run `python -m unittest discover -s tests -v`; its GitHub workflow
uses the same full suite.

Records added in the browser are temporary and reset when the server stops.
