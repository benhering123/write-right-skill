# Banned words, phrases and structures

One list. English, Dutch, German. Every entry appears once.

Merged and deduplicated from four sources: the `stop-slop` reference tables (MIT, Hardik
Pandya, adapted), the taboo list of the forked editorial skill, a rewritten set of
AI-writing checks, and the author's own ban list.

## How to read this file

Blocks fenced by `<!-- lint:KIND:LANG -->` and `<!-- /lint -->` are parsed by
`scripts/lint.py`. Everything outside those blocks is written for the drafting agent.
Editing a list inside a block changes what the linter enforces, immediately. Keep one
entry per line, lower case, no bullets.

| Kind | Matching | Severity |
|---|---|---|
| `fillers` | whole word, case-insensitive | hard fail |
| `words` | whole word, case-insensitive | hard fail |
| `phrases` | substring, case-insensitive | hard fail |
| `regex` | Python regex, `name :: pattern` | hard fail |

**Technical exception.** A listed word used in its technical sense inside technical text
is allowed: `optimize` in a paragraph about compilers, `landscape` in a paragraph about
land. The linter still reports it. The agent may overrule it and must say so in one line
on the scorecard.

---

## 1. Filler intensifiers

Deleted always, in every language, in every register. They add emphasis and no meaning.

<!-- lint:fillers:en -->
really
just
literally
genuinely
honestly
simply
actually
deeply
truly
fundamentally
inherently
inevitably
interestingly
importantly
crucially
very
quite
rather
somewhat
extremely
incredibly
absolutely
completely
totally
<!-- /lint -->

<!-- lint:fillers:nl -->
eigenlijk
gewoon
echt
letterlijk
simpelweg
uiteraard
natuurlijk
ontzettend
enorm
gigantisch
heel
zeer
best
redelijk
volledig
compleet
absoluut
<!-- /lint -->

<!-- lint:fillers:de -->
wirklich
einfach
buchstäblich
ehrlich gesagt
tatsächlich
grundsätzlich
letztlich
durchaus
quasi
sozusagen
natürlich
selbstverständlich
sehr
ziemlich
äußerst
absolut
völlig
komplett
<!-- /lint -->

**Note on `simpelweg`.** The voice profile lists it as a signature construction. The ban
list outranks the voice profile. It goes.

---

## 2. Corporate verbs

Verbs that describe an action without naming one.

<!-- lint:words:en -->
leverage
elevate
streamline
empower
harness
facilitate
spearhead
supercharge
skyrocket
turbocharge
amplify
curate
foster
revolutionize
underscore
showcase
unlock
delve
garner
align
utilize
ideate
<!-- /lint -->

<!-- lint:words:nl -->
ontsluiten
benutten
stroomlijnen
versterken
faciliteren
valoriseren
verankeren
optimaliseren
maximaliseren
realiseren
<!-- /lint -->

<!-- lint:words:de -->
optimieren
skalieren
maximieren
realisieren
ermöglichen
unterstreichen
widerspiegeln
etablieren
implementieren
<!-- /lint -->

Replace with a verb that names the action. `We leverage data` becomes `We read the sales
figures every Monday`.

---

## 3. Adjectives that claim importance

<!-- lint:words:en2 -->
robust
seamless
cutting-edge
game-changing
groundbreaking
innovative
holistic
transformative
comprehensive
pivotal
nuanced
dynamic
scalable
best-in-class
world-class
state-of-the-art
next-generation
vibrant
intricate
enduring
renowned
breathtaking
stunning
must-visit
crucial
key
vital
<!-- /lint -->

<!-- lint:words:nl2 -->
baanbrekend
naadloos
innovatief
holistisch
transformatief
alomvattend
kantelmoment
toonaangevend
ongekend
cruciaal
essentieel
<!-- /lint -->

<!-- lint:words:de2 -->
bahnbrechend
nahtlos
ganzheitlich
innovativ
wegweisend
zukunftsweisend
maßgeschneidert
hochmodern
revolutionär
entscheidend
essenziell
<!-- /lint -->

A thing is important because of what it does. Show what it does and delete the adjective.

---

## 4. Throat-clearing openers

Announcements that precede the point. Cut them and start at the point.

<!-- lint:phrases:en -->
here's the thing
here's what
here's why
here's how
here's the problem
the uncomfortable truth is
it turns out
the real question is
let me be clear
the truth is
i'll say it again
i'm going to be honest
can we talk about
let's talk about
let's dive into
let's explore
in today's world
in today's digital
when it comes to
in a world where
the reality is
make no mistake
picture this
imagine this
have you ever wondered
at its core
first things first
<!-- /lint -->

<!-- lint:phrases:nl -->
in de huidige tijd
als het gaat om
laten we duiken in
laten we het hebben over
de realiteit is
de waarheid is
het is belangrijk om te weten
stel je voor
heb je je ooit afgevraagd
om te beginnen
in essentie
<!-- /lint -->

<!-- lint:phrases:de -->
in der heutigen zeit
in der heutigen welt
wenn es um
lass uns eintauchen
die wahrheit ist
die realität ist
stell dir vor
hast du dich jemals gefragt
zunächst einmal
im kern
<!-- /lint -->

---

## 5. Filler transitions

Connective tissue between ideas that already connect.

<!-- lint:phrases:en2 -->
additionally
moreover
furthermore
it's worth noting
it is worth noting
in conclusion
to summarize
in summary
that being said
having said that
with that in mind
in light of this
on the other hand
by the same token
in this regard
needless to say
as we'll see
that said
<!-- /lint -->

<!-- lint:phrases:nl2 -->
daarnaast
bovendien
desalniettemin
het is vermeldenswaard
samenvattend
dat gezegd hebbende
in het licht van
aan de andere kant
kortom
tot slot
<!-- /lint -->

<!-- lint:phrases:de2 -->
darüber hinaus
zusätzlich
des weiteren
außerdem
es ist erwähnenswert
zusammenfassend
abschließend
nichtsdestotrotz
in diesem zusammenhang
auf der anderen seite
<!-- /lint -->

Test: delete the bridge sentence. If the paragraph still works, it was filler.

---

## 6. Weak closers and generic endings

<!-- lint:phrases:en3 -->
at the end of the day
the bottom line is
in a nutshell
all in all
when all is said and done
the takeaway here is
moving forward
going forward
the future looks bright
exciting times
a step in the right direction
let that sink in
full stop.
period.
this matters because
here's why that matters
and that's okay
<!-- /lint -->

<!-- lint:phrases:nl3 -->
aan het eind van de dag
de moraal van het verhaal
al met al
het komt erop neer
de toekomst ziet er rooskleurig uit
een stap in de goede richting
laat dat even bezinken
<!-- /lint -->

<!-- lint:phrases:de3 -->
am ende des tages
unter dem strich
alles in allem
auf den punkt gebracht
die zukunft sieht rosig aus
ein schritt in die richtige richtung
lass das mal sacken
<!-- /lint -->

---

## 7. Hedging and performative uncertainty

<!-- lint:phrases:en4 -->
it could be argued that
one might say
it's possible that
there's a case to be made
it remains to be seen
only time will tell
some would say
in many ways
to some extent
more often than not
arguably
potentially
<!-- /lint -->

<!-- lint:phrases:nl4 -->
het valt te beargumenteren dat
je zou kunnen zeggen
het is mogelijk dat
de tijd zal het leren
in zekere zin
tot op zekere hoogte
mogelijk
wellicht
<!-- /lint -->

<!-- lint:phrases:de4 -->
man könnte argumentieren
es ist möglich, dass
die zeit wird es zeigen
in gewisser weise
bis zu einem gewissen grad
möglicherweise
vermutlich
<!-- /lint -->

Say it or cut it. Real uncertainty gets stated once, with the reason for it.

---

## 8. Vague attribution

<!-- lint:phrases:en5 -->
experts say
experts argue
experts believe
studies show
research suggests
many believe
some argue
some critics argue
it is widely accepted
observers have noted
industry reports
scientists agree
research has shown
<!-- /lint -->

<!-- lint:phrases:nl5 -->
experts zeggen
onderzoek toont aan
studies laten zien
wetenschappers zijn het erover eens
men zegt
het is algemeen bekend
<!-- /lint -->

<!-- lint:phrases:de5 -->
experten sagen
studien zeigen
forschung deutet darauf hin
wissenschaftler sind sich einig
man sagt
es ist allgemein bekannt
<!-- /lint -->

Name the person. Cite the study with its year and where it ran. If you cannot, cut the
claim. Never invent a citation.

---

## 9. Business jargon, with replacements

| Avoid | Use |
|---|---|
| navigate (challenges) | handle, deal with |
| unpack | explain, take apart |
| lean into | accept, do more of |
| landscape (figurative) | field, market, situation |
| game-changer | say what changed |
| double down | commit, do more of |
| deep dive | look closely at |
| take a step back | reconsider |
| moving forward | next, from now on |
| circle back | come back to |
| on the same page | agreed |
| move the needle | change the number |
| low-hanging fruit | the easy part |
| bandwidth | time, capacity |
| touch base | talk |
| value proposition | what it is worth to them |

<!-- lint:phrases:en6 -->
deep dive
dive into
circle back
move the needle
low-hanging fruit
take it to the next level
best-in-class
touch base
value proposition
paradigm shift
synergy
<!-- /lint -->

<!-- lint:phrases:nl6 -->
duiken in
naar een hoger niveau tillen
de spijker op de kop
het laaghangend fruit
korte lijntjes
<!-- /lint -->

---

## 10. Meta-commentary and chatbot artifacts

Text about the text. Delete all of it.

<!-- lint:phrases:en7 -->
in this section
the rest of this article
let me walk you through
i want to explore
plot twist
spoiler
you already know this
but that's another post
i hope this helps
let me know if
would you like me to
great question
you're absolutely right
certainly!
of course!
as an ai
as of my last update
based on available information
while specific details are limited
<!-- /lint -->

<!-- lint:phrases:nl7 -->
in dit hoofdstuk bespreken we
laat me je meenemen
ik hoop dat dit helpt
laat het me weten
goede vraag
je hebt helemaal gelijk
<!-- /lint -->

<!-- lint:phrases:de7 -->
in diesem abschnitt
lass mich dich mitnehmen
ich hoffe, das hilft
lass es mich wissen
gute frage
du hast völlig recht
<!-- /lint -->

---

## 11. Vague declaratives

A sentence that announces importance without naming the thing.

<!-- lint:phrases:en8 -->
the reasons are structural
the implications are significant
the stakes are high
the consequences are real
this is the deepest problem
this is genuinely hard
this is what leadership looks like
actually matters
plays a crucial role
plays a key role
serves as a reminder
is a testament to
marks a turning point
reflects broader
setting the stage for
left an indelible mark
<!-- /lint -->

<!-- lint:phrases:nl8 -->
speelt een cruciale rol
is een bewijs van
markeert een keerpunt
weerspiegelt een bredere
de gevolgen zijn groot
<!-- /lint -->

<!-- lint:phrases:de8 -->
spielt eine entscheidende rolle
zeugt von
markiert einen wendepunkt
spiegelt einen breiteren
die folgen sind gravierend
<!-- /lint -->

Name the implication. Then the sentence about implications is unnecessary.

---

## 12. False agency

An object given a human verb, so no person has to be named.

<!-- lint:phrases:en9 -->
the data tells us
the data shows us
the numbers tell
the market rewards
the culture shifts
the conversation moves
the decision emerges
the complaint becomes
the evidence suggests
the research reveals
technology enables
the system ensures
<!-- /lint -->

Name the human. `The team fixed it that Thursday` beats `the complaint becomes a fix`.
Where no specific person fits, put the reader in the seat with `you`.

---

## 13. Structures

Matched by pattern. Each is a defect regardless of the words used.

<!-- lint:regex:en -->
binary contrast :: \bnot\s+(?:because|about|just|only|merely|that)\b[^.?!]{0,60}\b(?:but|it's|its|it is)\b
it is not X it is Y :: \bit(?:'s| is)\s+not\b[^.?!]{0,50}\bit(?:'s| is)\b
isn't X it's Y :: \b(?:isn't|is not|aren't|are not|wasn't|weren't)\b[^.?!]{0,50}\bit(?:'s| is)\b
the X isn't Y :: \bthe\s+(?:question|answer|problem|issue|point|goal|real)\s+(?:isn't|is not)\b
not just but :: \bnot\s+just\b[^.?!]{0,50}\bbut\b
not only but :: \bnot\s+only\b[^.?!]{0,50}\bbut\b
stops being starts being :: \bstops?\s+being\b[^.?!]{0,40}\bstarts?\s+being\b
false range :: \bfrom\s+\w+[^.?!]{0,40}\bto\s+\w+[^.?!]{0,20},\s*from\b
that's it that's the :: \bthat(?:'s| is)\s+it\.\s*that(?:'s| is)\s+the\b
copula avoidance :: \b(?:serves|stands|functions)\s+as\s+(?:a|an|the)\b
copula avoidance boasts :: \bboasts\s+(?:a|an|over|more)\b
what if reframe :: (?:^|[.!?]\s)what if\b
think about it :: \bthink about it\b
in other words :: \bin other words\b
<!-- /lint -->

<!-- lint:regex:nl -->
niet maar :: \bniet\s+(?:om|omdat|alleen|zozeer)\b[^.?!]{0,70}\bmaar\b
dat is geen :: \bdat is\b[^.?!]{0,40}\bgeen\b
het gaat niet om :: \bhet gaat niet om\b[^.?!]{0,50}\bmaar\b
niet alleen maar ook :: \bniet alleen\b[^.?!]{0,50}\bmaar ook\b
met andere woorden :: \bmet andere woorden\b
denk er eens over na :: \bdenk er (?:eens )?over na\b
<!-- /lint -->

<!-- lint:regex:de -->
nicht sondern :: \bnicht\s+(?:nur|weil|wegen|etwa)\b[^.?!]{0,70}\bsondern\b
nicht X sondern Y :: \bnicht\b[^.?!]{0,50}\bsondern\b
mit anderen worten :: \bmit anderen worten\b
denk mal darüber nach :: \bdenk(?:e)? (?:mal )?darüber nach\b
<!-- /lint -->

### 13.1 Binary contrast

`Not X, it's Y.` `The question isn't X, it's Y.` `It feels like X. It's actually Y.`
If Y is the point, write Y. Delete the negated half.

### 13.2 Negative listing

`Not a X. Not a Y. A Z.` The reader does not need the runway. Write Z.

### 13.3 Negative parallelism and negative anaphora

`Not only X but also Y.` `It's not just about X, it's about Y.` Repeated negation at the
start of consecutive sentences. All out.

### 13.4 Choppy counter sentence

A sentence whose whole content negates the sentence before it in mirrored form. `The
metrics improved. The stopwatch didn't.` Merge it into the previous sentence with `but`,
or drop it when the contrast is already clear.

### 13.5 Dramatic fragmentation

`Speed. Quality. Cost. That's it. That's the tradeoff.` Fragments stacked for effect.
See the fragment ruling in `precedence.md`.

### 13.6 Rhetorical setups

`What if I told you...` `Here's what I mean:` `Think about it:` `And that's okay.`
These announce an insight instead of delivering one.

### 13.7 Summary beats and paragraph pinning

Ending a paragraph by restating what the paragraph already said. Ending every paragraph
with a short punchy line. Both out. Vary how paragraphs end, and let some end mid-thought.

### 13.8 Setup and payoff

Writing a sentence whose only job is to make the next sentence land. Cut the setup.

### 13.9 Parallel sentence structure inside a paragraph

Three sentences in a row built the same way. `The tool serves as a catalyst. The
assistant functions as a partner. The system stands as a foundation.` Rebuild two of the
three differently.

### 13.10 Parataxis

Short independent clauses laid end to end with no subordination, for rhythm. Reads as
performance. Subordinate one clause to another or merge them.

### 13.11 Rule of three

Three-item lists used to sound complete. Use two items, or four, or one. Applies to
adjectives, nouns, verbs and clauses.

### 13.12 Stacked noun phrases

`Customer engagement optimisation strategy`. Three or more nouns in a row. Break it into
a verb and an object.

### 13.13 Nominalisation

A verb turned into a noun. `the implementation of` becomes `we built`. `the mixing of the
resin` becomes `when you mix the resin`. Watch `-tion`, `-ment`, `-ance`, `-ing` as a
noun, Dutch `-ing` and `-heid`, German `-ung`, `-keit`, `-heit`.

### 13.14 Passive voice

Find the actor and put them at the front. `Mistakes were made` becomes `The night shift
skipped the checksum`.

### 13.15 Wh- openers

Sentences starting with What, When, Where, Which, Who, Why, How become a crutch. `What
makes this hard is the calibration` becomes `The calibration is the hard part`.

### 13.16 Narrator from a distance

`Nobody designed this.` `People tend to.` `This happens because.` Put the reader in the
room instead.

### 13.17 Superficial -ing analysis

A participle phrase bolted onto a sentence to add depth. `..., highlighting the
community's connection to the land.` Delete the phrase or turn it into a fact.

### 13.18 Elegant variation

Cycling synonyms for the same thing across a paragraph: protagonist, main character,
central figure, hero. Pick one name and repeat it.

### 13.19 Challenges and future prospects

`Despite these challenges, X continues to thrive.` A formulaic section that says nothing.
Replace with the specific problem and what someone did about it.

### 13.20 Over-shortening

The opposite failure. Cutting so hard that sentences lose their subject and read as
bullet points. `Fast delivery. Clean product. Good taste.` A sentence needs someone or
something doing something. When cutting removes the conversational frame, the cut went
too deep.

---

## 14. Formatting

| Banned | Why | Instead |
|---|---|---|
| Em dash | The clearest single tell | Comma, full stop, or rewrite |
| Curly quotes | Pasted from a chat window | Straight quotes |
| Emoji in headings or bullets | Decoration standing in for content | Nothing |
| Bold on phrases inside sentences | Mechanical emphasis | Nothing, or restructure |
| Title Case In Headings | Machine habit | Sentence case |
| Bulleted lists of **Header:** sentence | Outline pretending to be prose | Write the paragraph |

Em dash count must be zero. This is checked, not judged.

---

## Attribution

The phrase and structure tables adapt material from
[stop-slop](https://github.com/hardikpandya/stop-slop) by Hardik Pandya, MIT licensed.
The AI-writing checks were written from scratch for this skill; the idea of cataloguing
them was taken from the Wikipedia project on signs of AI writing.
