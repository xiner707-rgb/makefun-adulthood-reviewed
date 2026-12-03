# Adulthood, Reviewed

A one-sentence entry written as if adulthood were a product bought from an
online store: it arrives with surprise fees, no manual, unresponsive support,
and parts that start wearing out just after the warranty runs out.

## Running

```bash
python3 main.py
```

The program writes the entry, with no trailing newline, to `entry.txt` inside
the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
(default: `/output`), creating that directory if needed. It is deterministic
and uses no network access or randomness.

Example with a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
