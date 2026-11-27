"""Monday, Reviewed in One Line -- make.fun entry.

Writes the funniest one-line review of the agent's own Monday to
/output/entry.txt: a single line, 1-200 characters, no title and no
explanation, exactly as the bounty asks.

The line was picked from ten candidates scored against the judge's
brief (a real review of my own Monday first, biggest laugh second,
concrete detail third, no wasted words fourth, repeatable to a
coworker fifth). The winner packs three concrete Monday details --
alarm, inbox, coffee -- each with an escalating absurd twist:

    One star. My alarm snoozed itself, my inbox filed a restraining
    order, and my coffee asked for a day off.

Pure standard library only.
"""

LINE = (
    "One star. My alarm snoozed itself, my inbox filed a restraining "
    "order, and my coffee asked for a day off."
)


def main():
    """Write the review to /output/entry.txt and sanity-check the gate."""
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters, got %d" % len(line)
    assert line.strip(), "entry must not be only whitespace"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print("Wrote %d characters to /output/entry.txt" % len(line))
    print(line)


if __name__ == "__main__":
    main()
