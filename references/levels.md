# Reading levels

A person reading at a ninth-grade level should get through the text once and understand
it. That is the whole goal. The formulas below are a way to check, not the goal itself.

## Caps by profile

| Profile | English (FK grade) | Dutch (Douma) | German (Wiener) | Max sentence | Mean sentence, ceiling |
|---|---|---|---|---|---|
| blog, article, ebook | 9 or lower | 60 or higher | 9 or lower | 25 words | 18 |
| landing, web copy | 9 or lower | 60 or higher | 9 or lower | 22 words | 16 |
| email, outreach | 9 or lower | 60 or higher | 9 or lower | 22 words | 16 |
| social | 11 or lower | 50 or higher | 11 or lower | none | none |
| docs, README | 9 or lower | 60 or higher | 9 or lower | 25 words | 18 |
| technical (STE) | 8 or lower | n/a | n/a | 20 procedural, 25 descriptive | 16 |

Dutch and German have no ninth grade in the American sense. Douma 60 and above is the B1
band, which is where Dutch government and news writing sits. Wiener outputs a school year
directly, so 9 means the same thing it means in English.

## The formulas

**Flesch-Kincaid grade, English**

```
0.39 * (words / sentences) + 11.8 * (syllables / words) - 15.59
```

**Flesch-Douma, Dutch**

```
206.84 - 0.77 * (syllables per 100 words) - 0.93 * (words / sentences)
```

Higher is easier. 90 to 100 is very easy, 60 to 70 is plain, below 50 is hard.

**Wiener Sachtextformel 1, German**

```
0.1935 * MS + 0.1672 * SL + 0.1297 * IW - 0.0327 * ES - 0.875
```

MS is the percentage of words with three or more syllables. SL is the mean sentence
length in words. IW is the percentage of words longer than six characters. ES is the
percentage of one-syllable words. The result is a school year between 4 and 15.

## Never write toward a number

Every number in this file is a ceiling or a floor. None of them is a target to aim at.

A sentence is as long as the thought needs and not one word longer. If the mean lands at
9 words because that is how the piece came out, that is finished work, not a problem to
correct. Shorter is never a failure.

**Never add a word to a sentence to move a metric.** Never lengthen a sentence for
variety. Never pad a paragraph to raise the spread of sentence lengths. A text that has
been stretched to look varied reads worse than the flat version it replaced, and the
stretching is its own tell.

The spread of sentence lengths is reported and nothing more. There is no minimum. It
exists so a human can see a metronome forming, not so anything can be written toward it.

Cut only where the cut carries no meaning with it. When cutting removes the subject of a
sentence or its conversational frame, the cut went too deep and goes back.

## What moves the number

Two things, and only two: how long the sentences are, and how many syllables the words
have. So there are only two ways to fix a bad score.

**Split a sentence.** Find the longest sentence and cut it in two at the conjunction.
This is the fastest fix and costs nothing.

**Swap a long word for a short one.** This is Orwell's second rule with a number attached.

| Long | Short |
|---|---|
| approximately | about |
| utilise | use |
| demonstrate | show |
| purchase | buy |
| sufficient | enough |
| commence | start |
| terminate | end, stop |
| additional | more |
| requirement | what you need |
| implementation | building it |
| functionality | what it does |
| individuals | people |

Dutch: `desalniettemin` becomes `toch`. `gedurende` becomes `tijdens`. `teneinde` becomes
`om`. `bewerkstelligen` becomes `zorgen voor`.

German: `Möglichkeit` becomes `Chance`. `durchführen` becomes `machen`. `beinhaltet`
becomes `hat`. `Zielsetzung` becomes `Ziel`.

## What does not move the number, and matters anyway

The formulas cannot see whether a sentence makes sense. A text can score grade 7 and be
incomprehensible. Two checks the formulas miss:

**One idea per sentence.** Two ideas joined by a comma read as one confusing idea.

**The subject near the verb.** `The valve that sits behind the third panel on the left
side of the housing, which was replaced last year, leaks.` Short words, terrible sentence.

## Enforcement

Reading level is a target, not a gate. Report it every time. Rewrite only when the text
lands two or more grades over the cap, or ten or more Douma points under the floor.

Grade 9.4 ships. Grade 11.2 goes back.

The reason is that the formulas are estimates built on syllable counting heuristics, and
they drift on loanwords, brand names and compound nouns. German compounds drift worst.
Treating an estimate as a hard gate produces text that has been mangled to satisfy a
rounding error.

## Technical text

Technical text uses the ASD-STE100 rules in `ste100.md` instead of a reading-level target
alone. The sentence caps there are hard, because in a procedure a long sentence is a
safety problem, not a style problem.
