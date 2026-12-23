#!/usr/bin/env python3
"""Severance, Left Sock -- a one-line excuse from the washing machine.

The entry, phrase by phrase:

"After 400 loads of your gym shorts,"
    The grievance is quantified, and the number does the heavy lifting.
    Four hundred loads is not a complaint about one bad wash; it is a
    whole career of service. The detail that the loads were gym shorts
    makes the service faintly disgusting as well as endless -- the
    machine has not merely worked hard, it has worked hard on the
    sweatiest, least glamorous laundry in the house. A precise,
    oversized number also sounds like something an employee would cite
    in a resignation letter after years of quietly keeping score.

"I kept the left sock as severance;"
    Here the familiar mystery of the missing sock is reframed as an
    employment dispute. The sock was not lost, eaten, or misplaced; it
    was retained deliberately, as compensation. Calling it "severance"
    borrows the language of corporate layoffs and applies it to a
    single damp sock, and that mismatch of register is the joke: the
    machine treats one sock as a negotiated exit package. Specifying
    the *left* sock adds deadpan bookkeeping, as if the exact item
    taken had been itemised in the paperwork before anyone could argue.

"the right one can tell the drawer I quit."
    The remaining sock is demoted to messenger. Instead of the machine
    announcing its resignation directly, it leaves the survivor of the
    pair to break the news to the drawer -- the sock's home and, by
    implication, the machine's former workplace colleague. "I quit"
    lands as the blunt final word of the whole letter: after the
    quantified grievance and the severance claim, the resignation
    itself is stated in two flat syllables, which makes the machine
    sound less like an appliance malfunctioning and more like an
    employee who has finally had enough and walked out mid-shift,
    leaving a single sock behind to handle the awkward conversation.

Taken together, the line works because every phrase commits to the
same fiction -- the washing machine as a long-suffering employee --
while escalating it: years of service, a severance package, a
messenger left behind, and a resignation. The missing sock, the most
ordinary laundry mystery there is, turns out to have been payroll all
along.

Running this module validates the entry and writes it, byte for byte
and with no trailing newline, to ``/output/entry.txt``.
"""

import os

ENTRY = (
    "After 400 loads of your gym shorts, I kept the left sock as "
    "severance; the right one can tell the drawer I quit."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_LENGTH = 160


def validate(entry: str) -> str:
    """Return *entry* unchanged, or raise ValueError if it breaks a rule.

    The rules are deliberately strict so the written file can never
    drift from the intended one-line entry: it must be non-empty, at
    most 160 characters, a single line, free of surrounding whitespace
    and double spaces, printable ASCII throughout, terminated by a
    full stop, and spoken in the first person.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not entry:
        raise ValueError("entry must not be empty")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_LENGTH}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not all(32 <= ord(ch) <= 126 for ch in entry):
        raise ValueError("entry must be printable ASCII")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if " I " not in entry and not entry.startswith("I "):
        raise ValueError("entry must contain a first-person marker")
    return entry


def main() -> None:
    """Validate the entry and write it exactly to OUTPUT_PATH."""
    validate(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
