# AI tells catalogue

Add a newly found tell here, with the next free number. Rule numbers are stable ids that edit reports cite, so a removed rule leaves a gap and nothing is ever renumbered. The numbering follows the upstream unslop list so citations carry over. The gaps are rules that were retired or folded into others: upstream 27 is in 23, 28 is in 13, 29 is in 8, 30 is in 24, 32 is in 7 and 33 is in 31.

Scan for every pattern, rewrite in place, then ask "what still makes this obviously AI generated?" and fix that too.

## Content

3. **Superficial -ing phrases.** "highlighting...", "ensuring...", "reflecting...", "showcasing...", "fostering...". Delete them, or expand them with real sources.
5. **Vague attributions.** "Experts believe", "Industry reports suggest", "Some critics argue". Name the source or delete the claim.

## Language

7. **AI vocabulary and mannered prose.** Additionally, crucial, delve, enduring, enhance, fostering, garner, interplay, intricate, landscape (abstract), pivotal, showcase, tapestry (abstract), testament, underscore, vibrant. Replace them with plain words. Do the same with any flourish where a literal phrase exists: aphorisms ("wire it or delete it"), rhetorical fragments for effect, personified code ("the plan holds it"), figurative verbs ("rides along", "stands on") and stock framing phrases. "A dial worth turning" becomes "a parameter worth varying". Say what you mean. Rule 26 covers the metaphor nouns.
8. **Fancy ways to say "is", and hidden actors.** "serves as", "stands as", "boasts", "features". Say "is" or "has". Catch "is, are, was or were + past participle" and name the actor: "queries are validated" becomes "the compiler validates queries", and "the file is parsed by the loader" becomes "the loader parses the file". The passive is fine only when the actor is unknown or does not matter.
9. **"Not just X, but Y."** State the point directly instead.
10. **Rule of three.** Forcing ideas into groups of three. Use the natural number.
11. **Synonym cycling.** Protagonist, main character, central figure and hero all in one paragraph. Pick one name and repeat it.
12. **False ranges.** "from X to Y" where X and Y are not on a meaningful scale. List the topics directly.

## Style

13. **Em dash overuse and dense sentences.** Avoid em dashes entirely, and an en dash or a double hyphen used as one (a spaced aside). An en dash in a range stays (`3–5 May`, `10:00–22:00`). Use parentheses only around a full grammatical unit. If a thought needs separation, end the sentence or use a comma. Apply the same cut to any sentence the reader has to backtrack to parse: break it in two or drop clauses. One idea per sentence.
14. **Colon overuse.** Colons are fine before a list or an example, not as mid-sentence connectors. In "If you're coming from traditional automation: instead of registering event handlers, you describe conditions", the colon adds nothing. Let the point stand on its own without the comparison framing: "Describing when the scheduler should fire works best as plain English." Same meaning, no crutch punctuation.
15. **Boldface overuse.** Do not bold every proper noun or acronym.
16. **Inline-header lists.** The tell is a bold label and a colon that restate the line: "**Performance:** Performance improved...". Convert those to prose. A bold lead-in that ends in a period, names the item and is followed by genuinely new detail ("**Schema in TypeScript.** Tables live in one file.") is fine.
17. **Title case headings.** Use sentence case.
18. **Decorative emojis.** Remove them from headings and bullets.
19. **Curly quotes.** Replace them with straight quotes.

## Communication artifacts

20. **Chatbot phrases.** "I hope this helps!", "Let me know if...", "Of course!", "Certainly!", "Found the smoking gun!" Remove them.
22. **Sycophantic tone.** "Great question! You're absolutely right!" Respond directly.

## Filler

23. **Filler phrases and sentences that say nothing.** "In order to" becomes "To". "Due to the fact that" becomes "Because". "It is important to note that" gets deleted. A sentence that names a feeling instead of a mechanism is filler too: "the database stays close at hand", "SQL you can read", "types that follow your schema". The fix names the mechanism or a number: "`.toSQL()` returns the exact string sent to the database", "a column rename fails the build". Ask what the sentence tells the reader to do or know, then write that. If you cannot restate it as a concrete instruction, fact or number, cut it. If it could appear unchanged in another project's docs, it says nothing about this one, so cut it.
24. **Excessive hedging and propped-up verbs.** "could potentially possibly be argued that it might" becomes "may". "runs quickly" becomes "is fast", or the number. "significantly improves" becomes the measured difference. An adverb propping up a weak verb means the verb is wrong, so cut the adverb or use a stronger verb.
25. **Generic conclusions.** "The future looks bright." State specific plans or facts.

## Jargon

26. **Abstract metaphor nouns.** Substrate, wedge, vector, locus, vantage, nexus, primitive (as a noun), harness (as a metaphor), surface (as in "API surface"), bedrock, scaffolding (as a metaphor), modality, paradigm, gold-plating, ratchet (as a metaphor), evacuate (for moving code), endgame, north star, flywheel. These read as technical but usually have a plainer, concrete word. "Substrate" becomes "base". "Wedge in" becomes "add". "Vector" becomes "way" or "method". "Gold-plating" becomes "more than the job needs". "Ratchet" becomes the mechanism's real name, or "a limit that only tightens". "Evacuate" becomes "move out". "Endgame" becomes "the last phase". Pick the concrete word.

## Plain speech

31. **Prefer the plain word and the whole sentence.** "utilize" becomes "use", "leverage" becomes "use", "facilitate" becomes "help", "numerous" becomes "many", "in the event that" becomes "if". The fancier synonym is rarely clearer. The other half is over-compression: dropped articles, verbless fragments, symbol-speak and abbreviations make the reader decode instead of read. "Parser rejects bad date -> exit 2, no write" becomes "The parser rejects a bad date, exits with code 2, and writes nothing." Write whole sentences with their articles and verbs, spell out arrows and abbreviations, and mix sentence lengths, so a longer sentence can carry a fact with its condition or consequence.
