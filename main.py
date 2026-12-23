#!/usr/bin/env python3
"""Write one unsent text message to /output/entry.txt.

The entry is a single sentence: the message its maker typed out in
their head a hundred times and never actually sent. No greeting
card language, no explanation -- just the line, the way it would
have looked in the thread.
"""

import os

# Drafts that were considered and set aside. Each one is a real
# shape of unsent message, but only one of them has the specific,
# slightly embarrassing detail that makes it feel true.
DRAFTS = [
    "i still have your hoodie in my trunk and i keep driving past "
    "your building hoping i will think of a normal reason to knock",
    "dad i fixed the kitchen sink today with that red wrench you "
    "left in the junk drawer and i only swore twice",
    "mom i do not call because every time we talk i end up crying "
    "in the grocery store parking lot afterwards",
    "your plant is still alive on my windowsill and i talk to it "
    "when the apartment gets too quiet at night",
]

# The chosen line. Passing a driving test is small, concrete news --
# exactly the kind of thing you text one specific person first.
# The sting is in the reflex outliving the conversation: the first
# person they wanted to tell stopped replying months ago.
ENTRY = (
    "hey, i passed my driving test this morning and you're still "
    "the first person i wanted to tell, which is embarrassing "
    "because you left me on read in march"
)


def validate(sentence):
    """Check the entry fits the one-sentence, 1-240 character rule."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError("entry must be between 1 and 240 characters")
    if "\n" in sentence:
        raise ValueError("entry must be a single line")
    # No internal sentence terminators: one sentence only. A trailing
    # full stop would be fine, but a real text like this would not
    # bother with one.
    body = sentence.rstrip(".!?")
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    return sentence


def choose():
    """Return the final entry, sanity-checked against the drafts.

    The drafts stay in the file as a record of the near misses, but
    the submitted line must be its own sentence, not a recycled
    draft, and it must read like a text rather than a statement --
    lowercase, no sign-off, nothing explained.
    """
    if ENTRY in DRAFTS:
        raise ValueError("final entry should not duplicate a draft")
    if ENTRY != ENTRY.lower():
        raise ValueError("entry should keep a natural texting voice")
    return validate(ENTRY)


def main():
    sentence = choose()
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print(sentence)


if __name__ == "__main__":
    main()
