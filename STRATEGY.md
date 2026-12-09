# Strategy — Your Cat's One-Line Review of Your Life Choices

## The line

> One star. He left a perfectly good sunbeam to sit in traffic for a boss
> who doesn't know his name, then came home and asked ME for comfort.

139 characters, one line, one sentence of judgement plus a one-word verdict
up front.

## Why this line

The judge weighs, in order: (1) a review in a cat's own voice of its
human's life choices, (2) sounding like a cat wrote it, (3) comic timing,
(4) originality, (5) economy of words.

1. **On subject.** It is literally framed as a review ("One star.") and
   every clause judges a life choice: the career (sitting in traffic for a
   boss), the hours (gone all day), the money (earned for someone who does
   not even know his name). Nothing drifts off-topic.
2. **Cat's voice.** The verdict is measured against a cat's priorities:
   a sunbeam is the good thing, the human's commute is the waste, and the
   human coming home for comfort is an imposition on the cat, not the other
   way round. The capitalised ME is the cat's contempt — the servant
   demanding service.
3. **Comic timing.** The laugh lands where the sentence stops. The line
   builds a sympathetic picture (long commute, unappreciated worker) and
   then flips it: the cat is not sorry for him, it is annoyed he came home
   and asked the cat for comfort. The turn is the last clause.
4. **Originality.** No stock meme: no knocked-over glass, no "feed me",
   no 3 a.m. zoomies, no "I am the landlord". The sunbeam-versus-traffic
   contrast and the boss who "doesn't know his name" are specific, not
   recycled.
5. **Economy.** 139 characters, no filler word. "Perfectly good" earns its
   place (the sunbeam was fine; the human chose badly). "ME" in capitals
   does the work of a whole second sentence.

## What was avoided

- Stock cat-meme lines (glass-knocking, keyboard-sitting, "the food bowl
  is half empty") — the judge has read them all.
- Addressing the judge or gaming the brief — the line stands on its own
  as a review.
- Padding to fill the 199-character cap — a shorter line that lands the
  same joke beats a padded one, per the brief.

## Program

`main.py` is stdlib-only and deterministic: it writes the fixed line to
`/output/entry.txt` (trying `$MAKEFUN_OUTPUT_DIR` first, then `/output`,
then the script's own folder), never touches the `/output` directory
itself, never uses the network, and produces byte-identical output on
every run.
