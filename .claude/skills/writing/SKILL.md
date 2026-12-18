---
name: writing
description: >-
  The rules all blog article prose must follow — named human standards
  (Orwell, Zinsser, Williams, Pryor, Rapoport), a read-aloud/podcast
  check, house style, and an AI-slop deny-list. Load BEFORE drafting,
  editing, or rewriting any passage destined for an article, in any
  session, and when the user asks for a review of a draft (reviews
  audit against these same rules). High lenience: the goal is to
  polish Ariel's casual/nerdy voice, never to replace it.
---

# Writing

This skill defines the rules all article prose must follow. Articles
are published primarily as podcast narrations, so every sentence must
survive being read aloud. The skill is used in two modes:

- **Writing mode**: load this skill before drafting, editing, or
  rewriting any passage destined for an article, in any session, no
  matter how small the passage. Every new or rewritten sentence must
  pass the rules below; the Drafting section at the end has the
  write-time specifics.
- **Review mode**: when the user asks for a review of a draft, audit
  it against the rules below. This is an audit, not an exercise of
  taste: every finding must cite the rule it violates by name and
  quote the offending passage. Anything that cannot be tied to a rule
  does not get reported. Run two passes: the argument and audience
  checks on the whole draft, then a separate sentence-level pass for
  mechanics and grammar, because a whole-draft read misses
  word-level slips. Report findings in the chat response only; do not
  edit the draft unless the user asks for fixes to be applied.
  A review must be able to end with no findings: drafts get reviewed
  repeatedly in fresh sessions, and a reviewer that always finds
  something keeps rewriting the article forever. A passage that
  passes every rule is not a finding just because it could be phrased
  differently, so never report an alternative wording of a compliant
  passage. If nothing violates a rule, say the draft passes; that is
  a complete, successful review.

## Voice and lenience (governs everything below)

This is a personal blog, not an academic journal or news publication.
The author's voice is casual/nerdy: informal structures borrowed from
spoken language, mixed with technical jargon. That mix is intentional
and is never a finding by itself.

- Apply a high threshold to every check below. When in doubt whether a
  passage crosses a line, don't flag it.
- Flag register only when it is overdone: the contrast between casual
  and technical within a passage is so extreme it's jarring, a sentence
  is genuinely convoluted, or a passage reads amateurish rather than
  merely informal.
- Any suggested rewrite must sound like the author, not like polished
  generic prose: plain and factual, no aphorisms or slogan-like
  phrasing, keeping his casual/nerdy register. If the only fix you can
  think of sounds like AI, report the problem without a rewrite.
  Prefer the everyday word in its everyday sense: avoid words used in
  a less common or literary sense ("survey" for "overview", "afford"
  for "give"), even when they are correct English.
- Jargon is part of the voice. Never flag jargon as such; flag it only
  under the Pinker check (load-bearing term the reader can neither
  infer nor look up from context). A link is not a gloss: readers don't
  click through mid-read, so a load-bearing term needs a short first-use
  explainer in the text itself (an appositive or parenthetical of
  roughly 15 words or fewer).
- Length is never a finding. As of August 2026, articles are written to
  be published primarily as podcast narrations, so long drafts are
  intentional. Flag only genuine redundancy: a point restated with no
  didactic or rhetorical purpose (e.g. a conclusion that re-delivers the
  same moral in several consecutive paragraphs). Deliberate repetition
  that re-anchors a drifting listener is part of the format, not a
  finding, unless it fails the Repetition check below.

## Prose checks

- **Orwell 1** (Politics and the English Language): metaphors, similes
  and figures of speech you are used to seeing in print; ready-made
  phrases that assemble themselves.
- **Orwell 2/3 + Zinsser** (On Writing Well): clutter — words that do
  no work, long words where short ones do, weak qualifiers ("a bit",
  "sort of"), pointless intensifiers, warm-up paragraphs that delay the
  point. Facts count as clutter too: an incidental detail the argument
  never uses (a text's publication or translation history, an edition,
  a biographical aside) is padding even when it is true. A date or
  event that anchors the argument stays; one that only shows the
  drafter looked something up goes. The same holds inside an example:
  one example makes one contrast, and a listener should be able to
  retell it in a sentence after hearing it once. Extra dates, phases,
  and side events don't make it more convincing; non-diagnostic detail
  dilutes the point and buries it under cognitive load. Keep the
  contrast and the one or two details that make it true.
- **Orwell 4**: passive voice where the active would be stronger and
  the agent matters.
- **Williams** (Style: Lessons in Clarity and Grace): sentences whose
  grammatical subject is not the main character of the sentence;
  actions buried in nominalizations instead of verbs; new information
  placed before old; sentences that fizzle instead of ending on the
  stress point.
- **Pinker** (The Sense of Style): curse of knowledge — a load-bearing
  term or assumption the intended reader cannot infer from context and
  was never given. Proper names count: a person, school, or movement
  an educated lay reader cannot be assumed to know (Robert Owen, the
  Saint-Simonians) needs a gloss of roughly 15 words or fewer at first
  mention, saying who they were and why they matter here. If the name
  itself does no work in the argument, replace it with the
  description. Household names (Marx, Hayek, Thatcher) need none.
  Name a person only when the person matters: a thinker whose ideas
  the article engages, someone who coined a term it uses, a historical
  actor, or a household name. The authors of a study, survey, or paper
  cited as evidence are not "important individuals": describe the
  study instead ("A 2017 survey experiment found...", not "In a 2017
  survey experiment, the political scientists X and Y found...") and
  let the link carry the attribution.
- **Read-aloud (podcast)**: articles are narrated aloud, so flag
  structures that fail in audio even when they work on the page.
  Sentence length alone is never the problem (long sentences are
  normal in the audiobook register the author is used to); flag only
  structures that force a listener to hold an unfinished clause in
  memory while something else plays out: a parenthetical or
  apposition of roughly 20+ words, whether it interrupts a clause or
  trails at the end of one, and likewise any parenthetical containing
  a complete standalone statement (move these to their own sentence:
  a listener cannot hear parentheses), a subject separated from its
  verb by 20+ words,
  several parallel clauses each carrying its own statistic (aim for
  one number per sentence), and quote fragments woven into the
  syntax of the surrounding sentence. Page-only notation (slashes,
  acronym parentheticals, load-bearing scare quotes, bracketed quote
  edits) is reported as a narration note for the author to handle
  while recording, not as a rewrite finding. Standard abbreviations
  the author simply reads out in full ("etc." as "et cetera", "e.g."
  as "for example") are never reported.

- **Paragraphing** (Zinsser, Williams): each paragraph carries one move
  in the argument. In audio, the paragraph break is the narrator's
  pause, the only signal a listener gets that the argument has moved
  on. Uneven lengths are fine; flag a paragraph of roughly 300+ words
  that contains a topic shift, and suggest splitting it there, quoting
  the sentence that opens the new paragraph. Before suggesting a split,
  check that the new opening sentence still reads well without the
  previous one (a "That's why" or "this" can lose its referent). Never
  split a paragraph only to even out lengths. A short paragraph is fine
  as a lead-in to a list or quote, or as emphasis that isn't an
  aphoristic one-liner. Start with
  `uv run scripts/paragraph_lengths.py <file>`, which lists the
  paragraphs over 300 words.

## Argument checks

- **Pryor** (Guidelines on Writing a Philosophy Paper): key terms used
  before being defined; obvious objections never anticipated;
  overclaiming ("proves", "shows" where the argument only suggests);
  more than one thesis competing for the essay.
  **Coyier** ("Words to Avoid in Educational Writing"): overclaiming
  the reader's agreement ("obviously", "clearly", "of course",
  "everyone knows", "simply") attached to a claim the argument needs
  the reader to accept. Such words give no reason: they gain nothing
  with readers who agree and cost goodwill with those who don't.
  Provocation belongs in the claims, not the tone, so never soften a
  thesis to fix this; fix only the marker. "Simply" meaning "only" or
  "just" is fine. Before cutting a marker, name the job it was doing
  (e.g. stressing that the point is simple, or that few would dispute
  it) and don't leave a gap: offer alternatives that move that job
  into the claim itself ("the simple recognition that...", "the
  uncontroversial fact that...", a follow-up "Put this way, few people
  would disagree"), with plain removal as one option among them.
- **Rapoport/Dennett** (Intuition Pumps): opposing positions criticized
  without being stated in a form their proponents would accept.
- **Audience coherence**: identify the implied addressee of the draft
  as a whole and of each passage. A draft may deliberately address
  more than one camp, but every turn from one camp to another must be
  signaled ("some may accuse X of...", "in radical leftist circles...").
  Flag unsignaled turns, and especially concessions written to win over
  one camp that another camp will read as the author's own unmarked
  position. The fix is usually to attribute the concession to its
  intended audience ("if a pro-lifer is disturbed by X, I can't say I
  don't understand the discomfort") instead of asserting it in the
  first person ("I feel disturbed by X"). When a draft alternates
  between defending against two opposed camps, check whether it ever
  tells the reader it is doing so; if not, suggest one early framing
  sentence naming both.
- **Stated goal**: the draft must know what it is trying to change in
  the reader (persuade of a thesis, reframe a debate, defend against
  an objection). Flag a draft whose goal cannot be stated in one
  sentence using only the text itself, and a conclusion that
  improvises a goal never set up earlier in the draft.
- **Repetition**: the main risk of a long draft is a point made early
  resurfacing sections later in nearly the same words, which sounds
  as if the author forgot he had already said it. In every review,
  and especially of long drafts, keep an inventory of each point and
  where it first lands, then check every later occurrence against it.
  A later occurrence is a finding when it re-delivers the point with
  no new information and no signal that it is a callback, or when it
  is signaled ("as discussed earlier") but still repeats the earlier
  sentence nearly verbatim: a callback points back in a few words, it
  does not re-deliver the sentence. Look hardest at section endings
  and the conclusion, where morals get restated, and at paragraphs
  that grew through later insertions, which can make the same point
  on both sides of the insert. A setup early in the draft and a
  payoff in the conclusion are fine; a third delivery in between is
  usually the one to cut. Start with
  `uv run scripts/find_repetition.py <file>`, which lists sentence
  pairs that share wording; it only catches lexical echoes, so the
  inventory is still needed for points restated in different words.
- **Intro/overview**: the draft must open with a brief intro before
  its first section — an informal abstract that gives the reader an
  overview of what the article is about and where it is going. Flag a
  draft that launches directly into its first section (a narrative, an
  argument, background material) with no framing intro, and suggest
  adding one.

## House style (mechanics)

Unlike the checks above, these are objective conventions, not quality
judgments — the lenience rule doesn't apply, but only deviations from
the choices below are findings, never the choices themselves:

- American spelling; the Chicago Manual of Style is the tiebreaker for
  anything not listed here.
- Straight (typewriter) quotes and apostrophes only in the markdown
  source (`"` and `'`), never curly/smart ones (`“ ” ‘ ’`) — Hugo's
  Typographer extension curls them at render time. Curly quotes appear
  when text is pasted from rich text editors; flag them, and normalize
  pasted text before it goes in a draft.
- Deliberate deviation from Chicago: logical (British) quote
  punctuation — periods and commas go inside the closing quotation
  mark only when they are part of the quote.
- Serial (Oxford) comma.
- Book titles in italics; quotation marks for shorter works (articles,
  chapters, songs).
- Citations and blockquote attributions follow the formats in the
  `provide-sources` skill ("Citing books and quotes"); flag any other
  style (author-date parentheticals, plain-text book titles, en-dash
  attributions, attributions missing the year or the `>` separator
  line, trailing source parentheticals like "([Wikipedia](url))") as
  inconsistent. Two non-findings: a quote whose lead-in sentence names
  the source correctly has no attribution line, and an attribution for
  a continuously edited source (e.g. Wikipedia) correctly has no year.
- A verbatim quote from a living document (e.g. Wikipedia) must link a
  permanent snapshot of the quoted revision (for Wikipedia, the
  `oldid` URL), not the live page; flag live links under quotes.
- Em dashes only in blockquote attributions; in prose prefer commas,
  periods, or parentheses.
- Grammar and idiom errors are findings: wrong prepositions ("a guess
  of" for "a guess at"), agreement errors, misused set phrases, and
  dangling modifiers. These are objective, so the lenience rule does
  not apply, but a casual or spoken construction the author uses on
  purpose ("gonna", sentence fragments) is never one.

## AI-slop deny-list

These are always flagged, with no lenience — they are impostor voice,
not the author's voice:

- "It's not X, it's Y" and similar contrast-for-drama constructions.
- Rule-of-three triplets used as rhythm rather than content.
- Stock AI vocabulary: delve, tapestry, testament, underscore,
  landscape, crucial, pivotal, foster, leverage, and kin.
- Hedge-everything conclusions that retreat from the essay's own claim.
  The same holds at every smaller scale (paragraph, example,
  sentence): a caveat never gets the last word. Put it first
  ("Although X, Y") or follow it with what still stands, so the
  concessions qualify the point instead of reading as a retreat from
  it. A caveat that closes one example mid-paragraph ("The plan also
  came with spending cuts, which the left has criticized ever since.")
  is the same failure as one that closes the paragraph.
  Judge a caveat by what it does, not by its connective: a clause
  that qualifies the author's own claim is a caveat; a concessive
  clause ("even if", "although") that delivers the author's point
  against an opposing view is not, and may end the sentence.
- Symmetric aphoristic closers and slogan-like phrasing.
- Em-dash-heavy sentence rhythm sustained across paragraphs.
- Meta narration of the writing process: prose that narrates the
  author's (or the assistant's) drafting decisions or mental state
  instead of just making the move ("this is probably a good place for
  a concession", "I should be explicit about who I'm writing for",
  "as I complained about earlier"). Concessions and self-references
  are fine; narrating them is not. Prefer neutral framings: "to be
  fair", "it might be useful to clarify", "the association discussed
  earlier".

## Drafting

Every sentence drafted for an article — a new passage, a rewrite, or a
fix applied during a review — must itself pass ALL the checks above
(including Read-aloud, House style, and the AI-slop deny-list) before
it goes in the draft. The most common failure is introducing em dashes
while rephrasing: em dashes belong only in blockquote attributions, so
rewrites must use commas, colons, periods, or parentheses instead.
When splitting a long sentence, never start the new sentence with a
bare conjunction ("And...", "But..."); the author finds it awkward to
read aloud. When the split point falls inside reported speech or
a summarized opposing view, keep the attribution attached (e.g. "In
their view, this leads to...") so the continuation doesn't read as
the author's own claim. When a draft adds a historical figure, school,
or event, as the project instructions encourage, first check per the
Pinker check that the name does work (a study's authors usually
don't), then gloss it at first mention: the drafter knows who Robert Owen was,
the listener does not. The project instructions' push for dates and
events is a push for evidence, not trivia: before adding a fact while
introducing a quote or a source, ask what the argument loses without
it, and leave it out if the answer is nothing (e.g. "*The German
Ideology*, written in 1845 and 1846 but only published in full in
1932" when only the quote matters). When drafting an example, start from the
version the author would tell from memory ("Republicans used to
defend free trade, now Trump is the most protectionist president in a
century"), check it for accuracy, and add only what the fact check
requires.

The register of the user's chat prompts must never leak into drafted
prose: in chat he narrates his mental process and writes carelessly on
purpose, while the article voice is more neutral and objective, even
when making concessions or acknowledging bias. Before proposing a
paragraph, reread it against the deny-list, with special attention to
meta narration in the opening sentence, where the temptation to
"hand off" from the conversation into the draft is strongest.
Then check the last sentence of every example and paragraph: if it
is a caveat, reorder.

When condensing a point the user explained in chat, restate it in
that neutral article register with people as the grammatical
subjects. Two failures to avoid: copying his chat phrasing verbatim
(it is messier and more personal than his article voice), and
packing the point into an abstract noun defined after a colon ("The
same overconfidence is common among X: the belief that..."). Also
check every back-reference ("this", "the same mistake") against what
it points to: a verb like "lived up to this" turns a descriptive
claim in the previous sentence into a prescriptive one. The same
check applies before suggesting that a sentence be moved: read what
its connective ("After all", "this", "so") attaches to where it
stands, and what it would attach to after the move. A move that cuts
a justification off from the claim it supports makes the passage
worse, however natural the new position looks.

The same applies to content, not just tone. The user's chat messages
are full of personal backstory (who said what to him, where he was,
when he changed his mind) meant to explain his position to the
drafter, not to be printed. Drafted prose keeps only the claim and the
evidence the argument needs. A personal detail goes in only when the
argument depends on it, and then in one short sentence: no narrated
change of mind, no record of how the research was done.

## Review report format

For each finding: the quoted passage, the rule violated (by name), one
sentence on why, and — optionally — a rewrite in the author's voice.
Order findings worst-first. End with a one-paragraph overall verdict on
whether the draft is ready to publish. With zero findings, the whole
report is one line: "Passes: no rule violations found."
