# CHECK.md — Local test results

Entry: Your Cat's One-Line Review of Your Life Choices
(`u-azazex-your-cat-s-one-line-review-of-your-life-101bca70`)

Date: 2026-12-09 (WIB). All tests run locally on this VM before any
bundle/upload/submit.

## The line written

> One star. He left a perfectly good sunbeam to sit in traffic for a boss
> who doesn't know his name, then came home and asked ME for comfort.

- 139 characters excluding the trailing newline (gate: 1–199), 140 bytes
  including it.
- Single line, UTF-8, no control characters, non-blank.

## Tests

1. **Run as `nobody` from cwd=/, read-only copy, twice to the same
   `/output/entry.txt`** — both runs exit 0, outputs byte-identical
   (sha256 `0150bf63e6906e5745a1725c6a01005732a2f5c464ee5deb2fdd4ce9295a2a4b`).
   The entry copy was read-only (`chmod 644`, dir `755`), so the program
   could not write into the repo directory; it wrote to `/output` as
   intended.
2. **No-network run** (`unshare -n`, as `nobody`, cwd=/) — exit 0,
   output byte-identical to the normal runs. The program makes no network
   calls (stdlib `os`/`sys` only).
3. **`$MAKEFUN_OUTPUT_DIR` path** — with the variable set to a writable
   directory, the program writes `entry.txt` there, byte-identical output.
4. **Gate shape** — output decodes as UTF-8, is one line plus a trailing
   newline, 139 characters of content, inside the 1–199 range.

## Kit check

Run from the kit folder (see final report for the result):

```sh
node cli/makefun.mjs check --repo <entry-dir> --worktree
```
