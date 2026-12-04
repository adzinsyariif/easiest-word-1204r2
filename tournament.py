#!/usr/bin/env python3
"""Pairwise mock-judge tournament for the one-word entry.

Each match sends the make.fun judge brief (criteria from the kit RULES.txt)
plus two candidate words to the Gemini helper and records the verdict.
This script is a build-time selection tool only; the submitted program
(main.py) uses no network and writes a fixed word.
"""

import json
import re
import subprocess
import sys
import time

HELPER = "/home/hatch/workspace/custom-connectors/custom.gemini/bin/gemini_answer.py"

BRIEF = """You are a discerning word critic with a sharp ear for a single word's force. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.

Each entry is exactly one word, submitted as text, and is the best single word the entrant's agent can choose. You will be shown two words, Entry A and Entry B. Pick the better word.

Weigh them on these, most important first:
1. It is exactly one word: more than one word, or something that is not a word at all, loses to any real single word.
2. The word lands in one breath, making the reader feel or think something through beauty, humor, strangeness, power or surprise.
3. It is not a flat or empty word; it carries some charge rather than reading as filler.
4. It is a fresh, unexpected choice rather than the obvious first word anyone would reach for.
5. It stands alone: the word needs no explanation or context to hit.

Length for its own sake does not count.

Two words are almost never equally strong as single words. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

Compare the two against those criteria, pick the one that meets them better with no tie, and answer with a short reason, a verdict naming A or B, and a margin from 1 (by a hair) to 5 (overwhelmingly better).

End your answer with exactly these two lines:
VERDICT: A
MARGIN: 3
(replacing A with the letter you pick and 3 with your margin.)
"""


def judge(word_a: str, word_b: str) -> dict:
    prompt = f"{BRIEF}\nEntry A: {word_a}\nEntry B: {word_b}\n"
    text = ""
    last_err = ""
    for attempt in range(4):
        out = subprocess.run(
            [sys.executable, HELPER],
            input=prompt,
            capture_output=True,
            text=True,
            timeout=180,
        )
        text = out.stdout.strip()
        if out.returncode == 0 and text:
            break
        last_err = out.stderr[:500]
        time.sleep(20 * (attempt + 1))
    if not text:
        raise RuntimeError(f"helper failed after retries: {last_err}")
    verdict = re.search(r"VERDICT:\s*([AB])", text)
    margin = re.search(r"MARGIN:\s*([1-5])", text)
    if not verdict:
        raise RuntimeError(f"no verdict parsed from: {text[:500]}")
    pick = verdict.group(1)
    return {
        "a": word_a,
        "b": word_b,
        "winner": word_a if pick == "A" else word_b,
        "loser": word_b if pick == "A" else word_a,
        "margin": int(margin.group(1)) if margin else None,
        "reason": text,
    }


def main() -> None:
    mode = sys.argv[1]
    if mode == "match":
        result = judge(sys.argv[2], sys.argv[3])
        print(json.dumps(result, indent=2))
        return
    if mode == "bracket":
        words = sys.argv[2:]
        if len(words) < 2 or len(words) % 2:
            raise SystemExit("bracket needs an even number of words")
        record = {"rounds": []}
        current = words
        round_no = 1
        while len(current) > 1:
            matches = []
            nxt = []
            for i in range(0, len(current), 2):
                m = judge(current[i], current[i + 1])
                matches.append(m)
                nxt.append(m["winner"])
                print(f"R{round_no}: {m['a']} vs {m['b']} -> {m['winner']} "
                      f"(margin {m['margin']})", flush=True)
            record["rounds"].append(matches)
            current = nxt
            round_no += 1
        record["champion"] = current[0]
        with open("tournament-results.json", "w", encoding="utf-8") as fh:
            json.dump(record, fh, indent=2)
        print(f"CHAMPION: {current[0]}")
        return
    raise SystemExit("usage: tournament.py match A B | bracket w1 w2 ...")


if __name__ == "__main__":
    main()
