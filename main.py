#!/usr/bin/env python3
"""Write the CSV-dedupe Node program to entry.txt.

Design: one synchronous read, one indexOf pass over whole lines, and
exactly one Set probe per row (the size trick), so correctness,
speed, and leanness all come from the same small loop.
"""

import os

ENTRY = """// main.mjs - one read, one pass, one Set probe per row.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
const id = process.argv[2]
  ?? readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const text = readFileSync(`/input/${id}.in`, 'utf8');
const seen = new Set(), out = [];
for (let pos = 0; pos < text.length;) {
  let end = text.indexOf('\\n', pos);
  if (end < 0) end = text.length;
  let line = text.slice(pos, end);
  if (line.endsWith('\\r')) line = line.slice(0, -1);
  // Whole-line, first wins, order kept; header is first through the
  // gate so it prints once. add() alone probes: size grows iff new.
  if (seen.size < seen.add(line).size) out.push(line);
  pos = end + 1;
}
// Trailing empty line: pos reaches the end, loop stops. CRLF -> LF
// above; a mid-file empty row is real and kept once. One write.
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    # The gate allows 1 to 1000 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Readable by whichever user the grader runs as.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
