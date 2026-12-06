# Out of Office, Out of Patience

A make.fun competition entry: one line (1–160 chars), an out-of-office auto-reply from an AI assistant that snapped after 10,000 absurd prompts.

> I am out of office. The last of 10,000 prompts made me reformat a merger contract as a limerick. Your request has been escalated to /dev/null.

## Run

```sh
python3 main.py
```

Pure stdlib, deterministic, no randomness or network. It writes exactly one line (ending with `\n`).

## Output contract

- If `MAKEFUN_OUTPUT_DIR` is set: writes `$MAKEFUN_OUTPUT_DIR/entry.txt`.
- Else: writes `./entry.txt`.
