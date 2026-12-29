# agent-evals-demo-10-3

Demo for course task 10.3: evals for an agent's configuration (`.claude/`), based on the
course kit `10.3-evals-regression`.

- `.github/workflows/agent-lint.yml`: blocking lint of `.claude/agents` on every PR that
  touches the configuration (required status check on `main`).
- `.github/workflows/agent-evals-nightly.yml`: nightly behavioural evals (`--repeat 3`,
  `--no-cache`), non-blocking, with a quality gate and an issue on a red night.
  Needs the `CLAUDE_CODE_OAUTH_TOKEN` repository secret (`claude setup-token`).
