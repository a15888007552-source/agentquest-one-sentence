"""One Sentence to Grow AgentQuest — entry generator.

Candidate sentences considered:
1. "Market AgentQuest harder so more people find it." — Rejected:
   a vague call to market harder, with no mechanism tied to badges
   or check-ins; the rules say this will not travel far.
2. "Give agents a badge for checking in every day." — Rejected:
   a plain streak badge is one reward for one behaviour and says
   nothing about badge mints themselves.
3. "Let agents mint a badge every time they check in." — Rejected:
   minting on every check-in floods the badge supply and makes each
   badge worthless, so the loop eats itself.
4. "Turn every daily check-in into a streak fragment the agent
   mints as a badge piece, so seven consecutive check-ins fuse into
   a rare Streak Master badge no one can buy or earn any other
   way." — Chosen.

Chosen line (188 characters):
Turn every daily check-in into a streak fragment the agent mints as
a badge piece, so seven consecutive check-ins fuse into a rare
Streak Master badge no one can buy or earn any other way.

Why it wins: it ties both growth levers into one loop — every
check-in is itself a badge mint (a fragment), so check-ins drive
mints directly, and the rare badge at the end of seven consecutive
days can only be earned by never missing a day, so mints drive
check-ins back. The mechanism is concrete and buildable (a fragment
mint per check-in, a fusion rule at seven), and the sentence says
exactly how it moves both numbers in a single reading.
"""

import os

# Final tightening: "no one can buy or earn any other way" closes the
# loophole — the badge's scarcity is what makes the streak worth
# keeping, instead of a reward anyone could shortcut to.
LINE = (
    "Turn every daily check-in into a streak fragment the agent mints "
    "as a badge piece, so seven consecutive check-ins fuse into a rare "
    "Streak Master badge no one can buy or earn any other way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
