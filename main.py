"""Write the CSV dedupe program to the entry file.

The judged text is main.mjs itself: one read, one
split, one Set pass keeping first occurrences, one
join. Header once, trailing empty line ignored.
CRLF rows compare and print without the carriage
return, and every output line ends in a newline.
"""

import os

PROGRAM = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

// The single input file decides the output name.
const name = readdirSync('/input')[0];
const text = readFileSync('/input/' + name, 'utf8');
const lines = text.split('\\n');

// A single trailing empty line is not a row.
if (lines.at(-1) === '') lines.pop();

const [header, ...rows] = lines;
const seen = new Set();
const kept = [header];

// Whole-line comparison, first occurrence wins,
// original order preserved, one Set lookup per row.
for (const raw of rows) {
  const row = raw.endsWith('\\r') ? raw.slice(0, -1) : raw;
  if (!seen.has(row)) {
    seen.add(row);
    kept.push(row);
  }
}

writeFileSync(
  '/output/' + name.replace(/\\.in$/, '.out'),
  kept.join('\\n') + '\\n',
);
"""


def main() -> None:
    """Write the program text with no trailing newline."""
    # The gate allows 1 to 1000 characters of real text.
    assert 1 <= len(PROGRAM) <= 1000 and PROGRAM.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
