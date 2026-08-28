---
name: write-right-skill
description: Use when writing or rewriting any prose that will be published, such as blog posts, articles, ebooks, landing page and website copy, emails, social posts, CTAs, product copy, README files and documentation. Writes at a ninth-grade reading level, or simplified technical English for procedures, strips every known AI writing pattern, and writes the finished text into the file the session is working on. Do not use for commit messages, code comments, internal notes or chat replies.
---

# Write right

One skill for everything that gets published. It drafts, measures, edits and files the
text. It does not print the text back into the chat and it does not put its own notes
into the file.

## When to use this

Blog posts, articles, ebooks. Landing pages and website copy. Emails and outreach.
Social posts and CTAs. Public README files and documentation. Any copy that goes inside
a website or tool being built.

**Do not use this for:** commit messages, code comments, internal notes, `HANDOFF.md`
entries, chat replies, or anything that stays private.

**This is not an SEO skill.** `references/blog-correct.md` checks the writing, not the search work.
Keyword research, title tags, meta descriptions, schema, the real sitemap and answer
engine visibility all sit outside this skill. For a blog that has to rank, run the SEO
planning before this skill and the SEO finishing pass after it.

## Prerequisites

Check these first. If one is missing, say which and stop.

- [ ] A target file. The session decides where the text goes. This skill writes into
      that file, it does not choose a location. If no target has been named, ask for it.
- [ ] A format profile: `blog`, `article`, `ebook`, `landing`, `email`, `social`, `docs`
      or `technical`.
- [ ] A language: `en`, `nl` or `de`.
- [ ] `python3` on the path.

## Steps

1. **Frame the job.** Write down in one line what the piece claims and who acts on it
   after reading. Collect the facts, numbers, names and sources that have to appear.
   Ask only for what is missing and blocking. Do not ask questions you can answer from
   the project.

2. **Classify.** Pick the format profile and the language. Decide whether the text is
   technical: install and assembly steps, safety instructions, operating and maintenance
   procedures, equipment specifications, API documentation. Marketing copy about a
   technical product is not technical text. When it sits on the edge, ask once. Never
   guess.

3. **Draft.** Call the `write-right-drafter` agent with the brief, the profile, the
   language, and the path to this skill folder. It returns the draft and a short notes
   block. Keep the notes out of the file.

   If that agent is not available, read `AGENT.md` in this folder and follow it yourself.
   Agent definitions load when a session starts, so a freshly installed agent is missing
   until the next session. The rules are the same either way.

4. **Measure.** Run the linter on the draft:

   ```bash
   python3 <skill folder>/scripts/lint.py <draft path> --lang <en|nl|de> \
       --profile <profile> --format json
   ```

   Write the draft to a scratch file first if you need one. Read every hard failure with
   its line number.

5. **Edit.** Fix every hard failure. Work through them in the order of the ladder in
   `references/precedence.md`. Then run the two questions on the result:

   - What in this text still reads as machine written?
   - Rewrite those parts.

   Answer the first in a few words to yourself, then do the rewrite. For a blog,
   article, ebook or docs page, also run the seven checks in `references/blog-correct.md` and fix
   what fails.

   Watch for the opposite failure while you edit. Cutting is not the goal. When a cut
   removes the subject of a sentence or its conversational frame, put it back.

6. **Measure again.** Run the linter on the edited text. The de-slop pass rewrites
   sentences and can put a long one or a banned word back, so the numbers you report
   have to come from after the last edit.

   If hard failures remain, edit and measure once more. After the second round, stop.
   Deliver what you have and name the checks that still fail.

7. **File it.** Write the prose into the target file, in the format that file needs.
   Markdown for a markdown file, the component's own syntax for a component, plain text
   for plain text.

   **The file gets the prose and nothing else.** No scorecard, no lint output, no notes
   about what changed, no comments, no front matter unless the format itself requires it.

8. **Report.** Print the scorecard and the file path in the chat. Do not reprint the
   text.

## Output format

In the chat, this and nothing more:

```
<path/to/file.md>

  <LANG>  |  <profile>  |  <n> words, <n> sentences

  <metric>: <value>   cap <value>
  sentences: mean <n>, spread <n>, longest <n>

  pass  banned words        0 hits
  pass  banned phrases      0 hits
  pass  banned structures   0 hits
  pass  no em dash          0
  pass  no landing sentence 0
  ...

  SEO       6/7   internal links: needs the sitemap
  Sources   4 claims, 4 cited, 0 dropped

  PASS, 0 hard failures
```

Add one line for Orwell's sixth rule if the drafter used it, saying which rule was broken
and why.

Add one line for anything still failing after the second edit round.

## Failure handling

- **No target file.** Ask for it. Do not write into a scratch file and call it done.
- **No voice profile.** Say so once in the report and write in a plain direct voice.
  Never invent a voice profile.
- **A claim with no source.** Drop the claim, keep the rest, and list it in the report.
  Never invent a citation, a statistic or a study.
- **Still failing after two edit rounds.** Deliver and name the failures. Do not loop.
- **Never lengthen anything to satisfy a check.** Every cap is a ceiling. A short mean
  sentence length, or a narrow spread, is not a failure and gets no edit. The linter
  reports both as information. Reading level is fixed by splitting a sentence or shortening
  a word, never by adding one.
- **Reading level over the cap but under the rewrite line.** Report the number and ship.
  The formulas are estimates and mangling a sentence to satisfy a rounding error makes
  the text worse.
- Never silently skip a step. If a step cannot run, say which one and why.
