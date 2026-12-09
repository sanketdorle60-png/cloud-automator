# Cloud Automator Rules
- Every new automation goes in `automations/<name>.py` with a matching `.github/workflows/<name>.yml`.
- NEVER hardcode API keys; always reference `${{ secrets.<KEY_NAME> }}` in workflow YAML and `os.environ` in Python.
- Run heavy tasks in GitHub Actions cloud runners, NEVER locally on Termux.
- After creating or editing an automation, commit, push (`git push`), and test via `gh workflow run <name>.yml`.
