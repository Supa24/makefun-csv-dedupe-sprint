"""Fastest CSV Dedupe Sprint in Node: writes the main.mjs program."""

PROGRAM = """import { readdirSync, readFileSync, writeFileSync } from 'node:fs';

for (const file of readdirSync('/input')) {
  if (!file.endsWith('.in')) continue;
  const lines = readFileSync(`/input/${file}`, 'utf8').split(/\\r?\\n/);
  if (lines.at(-1) === '') lines.pop();
  const seen = new Set();
  const rows = lines.filter((line, i) => i === 0 || (!seen.has(line) && seen.add(line)));
  writeFileSync(`/output/${file.slice(0, -3)}.out`, rows.length ? rows.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
