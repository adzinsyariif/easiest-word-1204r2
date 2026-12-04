# Tournament notes — choosing the one word

Method: 16 candidate words in a single-elimination bracket, then head-to-head
challenges for the winner. Every match was judged by a mock judge
(`gemini-3.1-flash-lite` via the Gemini helper) briefed with the exact judge
criteria from the competition kit, in order:

1. Exactly one real word.
2. Lands in one breath — beauty, humor, strangeness, power or surprise.
3. Not flat or empty; carries charge.
4. Fresh, unexpected — not the obvious first word anyone would reach for.
5. Stands alone, no explanation or context needed.

Candidates were chosen to avoid the most-guessed "beautiful word" picks
(serendipity, petrichor, ethereal, luminous, ineffable, ephemeral,
mellifluous, sonder, wanderlust, komorebi, saudade) because byte-identical
entries share one rate and the earlier receipt places above its copies.
The word from this entrant's previous, excluded entry was also avoided.

## Candidates (16)

maelstrom, brouhaha, threnody, afterglow, psithurism, kerfuffle,
widdershins, chrysalis, borborygmus, susurrus, limerence, defenestration,
fernweh, labyrinth, tsundoku, catawampus

## Round 1

| Match | Winner | Margin |
|---|---|---|
| maelstrom vs brouhaha | maelstrom | 2 |
| threnody vs afterglow | afterglow | 2 |
| psithurism vs kerfuffle | psithurism | 4 |
| widdershins vs chrysalis | widdershins | 2 |
| borborygmus vs susurrus | susurrus | 2 |
| limerence vs defenestration | limerence | 2 |
| fernweh vs labyrinth | fernweh | 3 |
| tsundoku vs catawampus | catawampus | 2 |

(The first bracket run stopped after match 4 when the helper call failed;
matches 5–8 were then run individually with the same brief. Winners and
margins above are from the actual verdicts; full reason texts for matches
5–8 are in `match-r1-*.json`.)

## Quarterfinals

| Match | Winner | Margin |
|---|---|---|
| maelstrom vs afterglow | maelstrom | 2 |
| psithurism vs widdershins | widdershins | 2 |
| susurrus vs limerence | susurrus | 2 |
| fernweh vs catawampus | fernweh | 2 |

## Semifinals

| Match | Winner | Margin |
|---|---|---|
| maelstrom vs widdershins | widdershins | 2 |
| susurrus vs fernweh | fernweh | 2 |

## Final

| Match | Winner | Margin |
|---|---|---|
| widdershins vs fernweh | **fernweh** | 2 |

Bracket champion: **fernweh** — "the ache of longing for a place one has
never been", praised by the mock judge for emotional precision and depth.

## Head-to-head challenges (revisions)

The bracket champion was then challenged, because a single-elimination
bracket with a noisy mock judge can crown the wrong word:

| Challenge | Match | Winner | Margin |
|---|---|---|---|
| 1 | fernweh vs murmuration (fresh challenger) | fernweh | 2 |
| 2 | fernweh vs moonstruck (fresh challenger) | fernweh | 2 |
| 3 | widdershins vs fernweh (swapped-order rematch of the final) | **widdershins** | 2 |
| 4 | widdershins vs cataclysm (fresh challenger) | **widdershins** | 2 |

Challenge 3 flipped the final: with the order swapped (as the real judge
also plays each pair in both orders), the mock judge picked widdershins —
"a fantastic, sharp-edged word that evokes a specific, slightly sinister
kinetic action… the weight of folklore and a distinct, jarring rhythm".
Widdershins then had to win one more challenge to become the final word,
and did (challenge 4, vs cataclysm: "a rare, rhythmic delight… archaic
and deliberate. It captures the imagination immediately").

## Final word: widdershins

- A real single word (Scots: counter-clockwise, contrary to the sun's course).
- Lands through strangeness and sound: three sharp syllables, folklore weight.
- Charged, not filler: it implies motion against the natural order.
- Fresh: far from the obvious beautiful-word guesses, so collision with
  another entry's exact bytes is unlikely.
- Stands alone: even without the definition, the sound itself is the hit.

Full verdict texts: `tournament-results.json`, `match-r1-*.json`,
`challenge-*.json`. Runner: `tournament.py`.
