"""judge_provider.py - the LLM judge for llm-rubric: a separate `claude -p` (haiku).

The executor and the judge stay apart: the judge sees only the rubric and the answer,
never the agent's tools or sandbox. Uses the local Claude Code login, no API key.
"""
import subprocess


def call_api(prompt, options, context):
    r = subprocess.run(["claude", "-p", prompt, "--model", "haiku", "--tools", ""],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
    if r.returncode != 0 or not r.stdout.strip():
        return {"error": f"judge failed (exit {r.returncode}): {r.stderr[-300:]}"}
    return {"output": r.stdout.strip()}
