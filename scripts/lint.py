#!/usr/bin/env python3
"""Deterministic checker for the write-right-skill.

Reads its word and phrase lists out of ../references/banned.md so the script and the
drafting agent can never disagree about what is banned.

Standard library only. No pip install, no virtualenv.

Usage:
    python3 lint.py FILE [--lang en|nl|de] [--profile blog|landing|social|email|docs|technical]
                         [--format table|json] [--banned PATH]

Exit code 1 when any hard check fails.
"""

import argparse
import json
import os
import re
import sys

# --------------------------------------------------------------------------- profiles

PROFILES = {
    "blog":      {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 25, "mean": (14, 18)},
    "article":   {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 25, "mean": (14, 18)},
    "ebook":     {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 25, "mean": (14, 18)},
    "landing":   {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 22, "mean": (12, 16)},
    "email":     {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 22, "mean": (12, 16)},
    "social":    {"level": 11, "douma": 50, "wiener": 11, "max_sentence": 0,  "mean": (0, 0)},
    "docs":      {"level": 9,  "douma": 60, "wiener": 9,  "max_sentence": 25, "mean": (14, 18)},
    "technical": {"level": 8,  "douma": 60, "wiener": 8,  "max_sentence": 20, "mean": (12, 16)},
}

WORD_RE = re.compile(r"[A-Za-zÀ-ÿ]+(?:['’][A-Za-zÀ-ÿ]+)?")

# --------------------------------------------------------------------- banned.md parse

BLOCK_RE = re.compile(
    r"<!--\s*lint:(?P<kind>[a-z]+):(?P<lang>[a-z]{2})\d*\s*-->\n(?P<body>.*?)\n<!--\s*/lint\s*-->",
    re.DOTALL,
)


def load_banned(path):
    """Return {kind: {lang: [entries]}} parsed out of banned.md."""
    out = {"fillers": {}, "words": {}, "phrases": {}, "regex": {}}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        sys.stderr.write("cannot read banned list: %s\n" % exc)
        return out
    for m in BLOCK_RE.finditer(text):
        kind, lang = m.group("kind"), m.group("lang")
        if kind not in out:
            continue
        entries = [ln.strip() for ln in m.group("body").split("\n") if ln.strip()]
        out[kind].setdefault(lang, []).extend(entries)
    return out


# ------------------------------------------------------------------- markdown cleaning

def read_lines(path):
    if path == "-":
        return sys.stdin.read().split("\n")
    with open(path, encoding="utf-8") as fh:
        return fh.read().split("\n")


def clean(raw_lines):
    """Return [(lineno, text, kind)] with code and markdown syntax removed.

    kind is "heading", "prose" or "skip".
    """
    out = []
    in_code = False
    in_front = False
    for i, line in enumerate(raw_lines, start=1):
        stripped = line.strip()
        if i == 1 and stripped == "---":
            in_front = True
            out.append((i, "", "skip"))
            continue
        if in_front:
            if stripped == "---":
                in_front = False
            out.append((i, "", "skip"))
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_code = not in_code
            out.append((i, "", "skip"))
            continue
        if in_code:
            out.append((i, "", "skip"))
            continue
        if re.match(r"^\s{0,3}#{1,6}\s+", line):
            kind = "heading"
        elif re.match(r"^\s*(?:[-*+]|\d+[.)])\s+", line):
            kind = "list"
        else:
            kind = "prose"
        s = line
        s = re.sub(r"<!--.*?-->", " ", s)
        s = re.sub(r"`[^`]*`", " ", s)
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
        s = re.sub(r"https?://\S+", " ", s)
        s = re.sub(r"^\s{0,3}#{1,6}\s+", "", s)
        s = re.sub(r"^\s{0,3}>\s?", "", s)
        s = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", s)
        s = re.sub(r"^\s*\|.*\|\s*$", " ", s)
        s = s.replace("**", "").replace("__", "")
        out.append((i, s, kind))
    return out


# ------------------------------------------------------------------------- sentences

ABBREV = ["e.g.", "i.e.", "etc.", "vs.", "mr.", "mrs.", "dr.", "prof.", "fig.", "no.",
          "z.b.", "u.a.", "bzw.", "ca.", "bijv.", "o.a.", "d.w.z.", "nr."]


def split_sentences(text):
    holder = text
    for i, ab in enumerate(ABBREV):
        holder = re.sub(re.escape(ab), "\x00%d\x00" % i, holder, flags=re.I)
    holder = re.sub(r"(\d)\.(\d)", lambda m: m.group(1) + "\x01" + m.group(2), holder)
    parts = re.split(r"(?<=[.!?])[\s]+", holder)
    out = []
    for p in parts:
        p = p.replace("\x01", ".")
        for i, ab in enumerate(ABBREV):
            p = p.replace("\x00%d\x00" % i, ab)
        p = p.strip()
        if p:
            out.append(p)
    return out


def words_of(text):
    return WORD_RE.findall(text)


# -------------------------------------------------------------------------- syllables

def syllables_en(word):
    w = word.lower()
    w = re.sub(r"[^a-z]", "", w)
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and n > 1 and not re.search(r"[^aeiouy]le$", w):
        n -= 1
    if re.search(r"[^aeiouy]ed$", w) and n > 1:
        n -= 1
    return max(n, 1)


def syllables_nl(word):
    w = word.lower()
    w = re.sub(r"[^a-zà-ÿ]", "", w)
    if not w:
        return 0
    n = len(re.findall(r"[aeiouyàáäéèêëíïîóöôúüû]+", w))
    if re.search(r"tie$", w):
        n += 1
    if re.search(r"ee(u)?w$", w):
        pass
    return max(n, 1)


def syllables_de(word):
    w = word.lower()
    w = re.sub(r"[^a-zà-ÿ]", "", w)
    if not w:
        return 0
    n = len(re.findall(r"[aeiouyäöüáéèê]+", w))
    if re.search(r"tion", w):
        n += 1
    if re.search(r"ieren", w):
        n += 1
    return max(n, 1)


SYLL = {"en": syllables_en, "nl": syllables_nl, "de": syllables_de}


# ------------------------------------------------------------------------ readability

def readability(lang, words, sentences):
    n_w = len(words)
    n_s = max(len(sentences), 1)
    if n_w == 0:
        return None
    syl = SYLL[lang]
    total_syl = sum(syl(w) for w in words)
    wps = n_w / n_s
    if lang == "en":
        grade = 0.39 * wps + 11.8 * (total_syl / n_w) - 15.59
        return {"metric": "Flesch-Kincaid grade", "value": round(grade, 1), "direction": "lower"}
    if lang == "nl":
        score = 206.84 - 0.77 * (total_syl / n_w * 100) - 0.93 * wps
        return {"metric": "Flesch-Douma", "value": round(score, 1), "direction": "higher"}
    ms = 100.0 * sum(1 for w in words if syl(w) >= 3) / n_w
    iw = 100.0 * sum(1 for w in words if len(w) > 6) / n_w
    es = 100.0 * sum(1 for w in words if syl(w) == 1) / n_w
    grade = 0.1935 * ms + 0.1672 * wps + 0.1297 * iw - 0.0327 * es - 0.875
    return {"metric": "Wiener Sachtextformel", "value": round(grade, 1), "direction": "lower"}


# ----------------------------------------------------------------------- term matching

def build_segments(entries):
    """Group cleaned lines into flowed segments so a pattern can span a line break.

    Returns [(text, [(start, end, lineno), ...])].
    """
    segments = []
    buf, spans, pos = [], [], 0

    def flush():
        nonlocal buf, spans, pos
        if buf:
            segments.append((" ".join(buf), spans))
        buf, spans, pos = [], [], 0

    for lineno, text, kind in entries:
        t = " ".join(text.split())
        if kind in ("heading", "list"):
            flush()
            if t:
                segments.append((t, [(0, len(t), lineno)]))
            continue
        if not t:
            flush()
            continue
        start = pos
        buf.append(t)
        pos = start + len(t) + 1
        spans.append((start, start + len(t), lineno))
    flush()
    return segments


def line_at(spans, pos):
    for start, end, lineno in spans:
        if start <= pos <= end:
            return lineno
    return spans[0][2] if spans else 0


def find_terms(segments, terms, whole_word):
    hits = []
    for term in terms:
        if whole_word:
            pat = re.compile(r"(?<![\w-])" + re.escape(term) + r"(?![\w-])", re.I)
        else:
            pat = re.compile(re.escape(term), re.I)
        for text, spans in segments:
            for m in pat.finditer(text):
                hits.append({"term": term, "line": line_at(spans, m.start())})
    return hits


def find_regex(segments, patterns):
    hits = []
    for entry in patterns:
        if "::" not in entry:
            continue
        name, pat = entry.split("::", 1)
        try:
            rx = re.compile(pat.strip(), re.I)
        except re.error:
            continue
        for text, spans in segments:
            for m in rx.finditer(text):
                hits.append({"term": name.strip(), "line": line_at(spans, m.start())})
                break
    return hits


# --------------------------------------------------------------------- language checks

VERBISH = {
    "en": set("is are was were be been being am has have had do does did can could will "
              "would shall should may might must get gets got go goes went make makes made "
              "take takes took see sees saw say says said need needs want wants use uses "
              "run runs ran know knows knew think thinks give gives put puts keep keeps "
              "let lets comes come came work works stop stops start starts".split()),
    "nl": set("is zijn was waren ben bent heeft hebben had hadden wordt worden werd werden "
              "kan kunnen kon konden zal zullen zou zouden moet moeten mag mogen doe doet "
              "doen deed deden gaat gaan ging gingen maakt maken maakte zie ziet zien zag "
              "zegt zeggen zei weet weten wist denkt denken geeft geven blijft blijven".split()),
    "de": set("ist sind war waren bin bist hat haben hatte hatten wird werden wurde wurden "
              "kann können konnte soll sollen muss müssen darf dürfen mache macht machen "
              "geht gehen ging sieht sehen sah sagt sagen sagte weiß wissen denkt denken "
              "gibt geben gab bleibt bleiben nimmt nehmen".split()),
}

IMPERATIVES = set(
    "adjust apply attach calculate change check clean close connect continue cut "
    "decrease disconnect drain examine fill find hold increase install keep lift measure "
    "monitor move open operate prevent print pull push read release remove repair replace "
    "set show start stop supply tell test tighten touch turn use wait write add build "
    "call click copy create delete download edit enter exit import paste press run save "
    "select send type update upload".split()
)

WH = {
    "en": ("what", "when", "where", "which", "who", "why", "how"),
    "nl": ("wat", "wanneer", "waar", "welke", "wie", "waarom", "hoe"),
    "de": ("was", "wann", "wo", "welche", "wer", "warum", "wie"),
}

PASSIVE = {
    "en": re.compile(r"\b(?:is|are|was|were|be|been|being)\b\s+(?:\w+ly\s+)?\w+(?:ed|en)\b", re.I),
    "nl": re.compile(r"\b(?:wordt|worden|werd|werden)\b(?:\s+\w+){0,4}\s+ge\w+", re.I),
    "de": re.compile(r"\b(?:wird|werden|wurde|wurden|worden)\b(?:\s+\w+){0,4}\s+ge\w+", re.I),
}

NOMINAL = {
    "en": re.compile(r"\w{4,}(?:tion|sion|ment|ance|ence|ity|ness)\b", re.I),
    "nl": re.compile(r"\w{4,}(?:heid|ing|iteit|schap)\b", re.I),
    "de": re.compile(r"\w{4,}(?:ung|keit|heit|schaft|ität)\b", re.I),
}

NOUNISH = re.compile(
    r"(?:tion|sion|ment|ance|ence|ity|ness|ship|ism|ung|keit|heit|schaft|iteit|heid)$",
    re.I,
)

def _triple(conjunctions):
    return re.compile(
        r"\b[\w’'-]+(?:\s+[\w’'-]+){0,2},\s+[\w’'-]+(?:\s+[\w’'-]+){0,2},?\s+"
        r"(?:" + conjunctions + r")\s+[\w’'-]+",
        re.I,
    )


# One list per language. Sharing them made the Dutch "of" match the English
# "instead of", which flagged clean sentences as three-item lists.
TRIPLE = {
    "en": _triple("and|or"),
    "nl": _triple("en|of"),
    "de": _triple("und|oder"),
}

FUNCTION_WORDS = set(
    "the a an of to in on for with and or but is are was were be by at from as that this "
    "these those it its their his her our your my we you they he she i not no if then than "
    "de het een van in op voor met en of maar is zijn was waren door bij uit als dat dit "
    "der die das ein eine des dem den von zu in auf für mit und oder aber ist sind war "
    "waren durch bei aus als dass".split()
)


def analyse(lang, profile, raw_lines, banned):
    lines = clean(raw_lines)
    segments = build_segments(lines)
    headings = [t for _, t, k in lines if k == "heading" and t.strip()]
    list_items = [t for _, t, k in lines if k == "list" and t.strip()]
    prose = "\n".join(t for _, t, k in lines if k == "prose")
    body = "\n".join(t for _, t, k in lines if k in ("prose", "list"))
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose) if p.strip()]

    sentences = []
    prose_sentences = []
    para_last = []
    for p in paragraphs:
        ss = split_sentences(" ".join(p.split()))
        sentences.extend(ss)
        prose_sentences.extend(ss)
        if len(ss) >= 2:
            para_last.append(ss[-1])
    for item in list_items:
        sentences.extend(split_sentences(" ".join(item.split())))

    words = words_of(body)
    n_words = len(words)
    lengths = [len(words_of(s)) for s in sentences]
    cfg = PROFILES[profile]

    res = {
        "language": lang,
        "profile": profile,
        "words": n_words,
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "checks": [],
        "hits": {},
    }

    def add(name, ok, detail, hard=True):
        res["checks"].append({"check": name, "pass": ok, "detail": detail, "hard": hard})

    # 1 readability
    r = readability(lang, words, sentences)
    if r:
        res["readability"] = r
        if r["direction"] == "lower":
            cap = cfg["level"] if lang == "en" else cfg["wiener"]
            ok = r["value"] <= cap + 2
            add("reading level", ok,
                "%s %.1f, cap %d, rewrite above %d" % (r["metric"], r["value"], cap, cap + 2))
        else:
            floor = cfg["douma"]
            ok = r["value"] >= floor - 10
            add("reading level", ok,
                "%s %.1f, floor %d, rewrite below %d" % (r["metric"], r["value"], floor, floor - 10))

    # 2 sentence length
    if lengths:
        mean = sum(lengths) / len(lengths)
        var = sum((x - mean) ** 2 for x in lengths) / len(lengths)
        sd = var ** 0.5
        res["mean_sentence"] = round(mean, 1)
        res["sd_sentence"] = round(sd, 1)
        res["longest_sentence"] = max(lengths)
        if cfg["max_sentence"]:
            over = [(i + 1, n) for i, n in enumerate(lengths) if n > cfg["max_sentence"]]
            add("sentence length", not over,
                "longest %d words, cap %d, %d over" % (max(lengths), cfg["max_sentence"], len(over)))
            res["hits"]["long_sentences"] = [
                {"sentence": i, "words": n, "text": sentences[i - 1][:90]} for i, n in over
            ]
        # Reported, never a target. Padding a sentence to raise the spread is
        # itself a tell, so the number is information for a human, not a goal.
        add("length variety", True,
            "standard deviation %.1f, mean %.1f, longest %d" % (sd, mean, max(lengths)),
            hard=False)
        runs = 0
        for i in range(len(lengths) - 2):
            w = lengths[i:i + 3]
            if max(w) - min(w) <= 2:
                runs += 1
        budget = max(1, len(lengths) // 8)
        add("no metronome", runs <= budget,
            "%d runs of three near-identical sentence lengths, budget %d" % (runs, budget),
            hard=False)

    # 3 banned terms
    for kind, whole in (("fillers", True), ("words", True), ("phrases", False)):
        terms = banned.get(kind, {}).get(lang, [])
        hits = find_terms(segments, terms, whole)
        res["hits"][kind] = hits
        add("banned %s" % kind, not hits, "%d hits" % len(hits))

    rx_hits = find_regex(segments, banned.get("regex", {}).get(lang, []))
    res["hits"]["structures"] = rx_hits
    add("banned structures", not rx_hits, "%d hits" % len(rx_hits))

    # 4 em dashes
    em = sum(t.count("—") for _, t, _k in lines)
    en_dash = sum(t.count("–") for _, t, _k in lines)
    add("no em dash", em == 0, "%d em dashes, %d en dashes" % (em, en_dash))

    # 5 adverbs beyond the filler list
    if lang == "en":
        fillers = set(banned.get("fillers", {}).get("en", []))
        ly = [w for w in words if w.lower().endswith("ly") and w.lower() not in fillers
              and len(w) > 4]
        res["hits"]["ly_adverbs"] = sorted(set(w.lower() for w in ly))
        add("adverbs", True, "%d -ly words outside the filler list, judge each one"
            % len(ly), hard=False)

    # 6 landing sentences and paragraph pinning
    landing = [s for s in para_last if len(words_of(s)) <= 4]
    res["hits"]["landing_sentences"] = landing
    add("no landing sentence", not landing,
        "%d paragraphs end on 4 words or fewer" % len(landing))

    # 7 fragments
    verbs = VERBISH[lang]
    frags = []
    for sent in prose_sentences:
        ws = words_of(sent)
        # A colon lead-in introduces a list. It is not a fragment.
        if len(ws) > 4 or sent.rstrip().endswith("?") or sent.rstrip().endswith(":"):
            continue
        if any(w.lower() in verbs for w in ws):
            continue
        if ws and ws[0].lower() in IMPERATIVES:
            continue
        frags.append(sent)
    allowed = max(1, n_words // 400)
    res["hits"]["fragments"] = frags
    add("fragment budget", len(frags) <= allowed,
        "%d fragments, budget %d" % (len(frags), allowed))

    # 8 rule of three
    triples = [s[:90] for s in sentences if TRIPLE[lang].search(s)]
    res["hits"]["rule_of_three"] = triples
    add("no rule of three", not triples, "%d three-item lists" % len(triples))

    # 9 passive
    passive = [s[:90] for s in sentences if PASSIVE[lang].search(s)]
    res["hits"]["passive"] = passive
    ratio = len(passive) / max(len(sentences), 1)
    add("active voice", ratio <= 0.10,
        "%d passive sentences, %.0f%% of the text" % (len(passive), ratio * 100))

    # 10 wh- openers
    wh = [s[:70] for s in sentences if words_of(s) and words_of(s)[0].lower() in WH[lang]]
    res["hits"]["wh_openers"] = wh
    wh_ratio = len(wh) / max(len(sentences), 1)
    add("wh- openers", wh_ratio <= 0.10,
        "%d sentences open on a wh- word, %.0f%%" % (len(wh), wh_ratio * 100))

    # 11 nominalisation
    noms = NOMINAL[lang].findall(body)
    density = 100.0 * len(noms) / max(n_words, 1)
    res["hits"]["nominalisations"] = sorted(set(n.lower() for n in noms))[:40]
    add("nominalisation", density <= 2.0,
        "%.1f per 100 words, cap 2.0" % density, hard=False)

    # 12 stacked nouns
    stacks = []
    for s in sentences:
        run = []
        for t in words_of(s):
            if NOUNISH.search(t):
                run.append(t)
            else:
                if len(run) >= 3:
                    stacks.append(" ".join(run))
                run = []
        if len(run) >= 3:
            stacks.append(" ".join(run))
    res["hits"]["noun_stacks"] = stacks
    add("noun stacks", len(stacks) == 0, "%d runs of 3+ stacked nouns" % len(stacks),
        hard=False)

    # 13 formatting
    curly = sum(t.count("“") + t.count("”") + t.count("‘") + t.count("’") for _, t, _k in lines)
    emoji = 0
    for _, t, _k in lines:
        for ch in t:
            if ord(ch) > 0x2190 and ord(ch) not in (0x2018, 0x2019, 0x201C, 0x201D):
                emoji += 1
    add("formatting", curly == 0 and emoji == 0,
        "%d curly quotes, %d emoji or symbols" % (curly, emoji), hard=False)

    # 14 headings
    if headings:
        title_case = []
        for h in headings:
            hw = words_of(h)[1:]
            if len(hw) >= 2:
                caps = sum(1 for w in hw if w[:1].isupper())
                if caps / len(hw) > 0.6:
                    title_case.append(h)
        res["hits"]["title_case_headings"] = title_case
        add("sentence case headings", not title_case,
            "%d of %d headings use title case" % (len(title_case), len(headings)),
            hard=False)

    hard_fails = [c for c in res["checks"] if c["hard"] and not c["pass"]]
    res["hard_failures"] = len(hard_fails)
    res["pass"] = not hard_fails
    return res


# ------------------------------------------------------------------------------ output

def render_table(res):
    out = []
    out.append("")
    out.append("  %s  |  %s  |  %d words, %d sentences, %d paragraphs"
               % (res["language"].upper(), res["profile"], res["words"],
                  res["sentences"], res["paragraphs"]))
    if "readability" in res:
        r = res["readability"]
        out.append("  %s: %.1f" % (r["metric"], r["value"]))
    if "mean_sentence" in res:
        out.append("  sentences: mean %.1f, spread %.1f, longest %d"
                   % (res["mean_sentence"], res["sd_sentence"], res["longest_sentence"]))
    out.append("")
    width = max(len(c["check"]) for c in res["checks"])
    for c in res["checks"]:
        mark = "pass" if c["pass"] else ("FAIL" if c["hard"] else "note")
        out.append("  %-4s  %-*s  %s" % (mark, width, c["check"], c["detail"]))
    out.append("")
    for key, label in (("fillers", "filler"), ("words", "banned word"),
                       ("phrases", "banned phrase"), ("structures", "structure")):
        hits = res["hits"].get(key) or []
        for h in hits[:25]:
            out.append("    line %-4s %s: %s" % (h["line"], label, h["term"]))
        if len(hits) > 25:
            out.append("    ... %d more" % (len(hits) - 25))
    for s in (res["hits"].get("landing_sentences") or [])[:10]:
        out.append("    landing sentence: %s" % s)
    for s in (res["hits"].get("long_sentences") or [])[:10]:
        out.append("    long sentence (%d words): %s" % (s["words"], s["text"]))
    for s in (res["hits"].get("rule_of_three") or [])[:10]:
        out.append("    rule of three: %s" % s)
    out.append("")
    out.append("  %s, %d hard failures" % ("PASS" if res["pass"] else "FAIL",
                                           res["hard_failures"]))
    out.append("")
    return "\n".join(out)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    default_banned = os.path.join(here, "..", "references", "banned.md")

    ap = argparse.ArgumentParser(description="check prose against the write-right rules")
    ap.add_argument("file", help="file to check, or - for stdin")
    ap.add_argument("--lang", default="en", choices=["en", "nl", "de"])
    ap.add_argument("--profile", default="blog", choices=sorted(PROFILES))
    ap.add_argument("--format", default="table", choices=["table", "json"])
    ap.add_argument("--banned", default=default_banned)
    args = ap.parse_args()

    banned = load_banned(args.banned)
    raw = read_lines(args.file)
    res = analyse(args.lang, args.profile, raw, banned)

    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(render_table(res))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
