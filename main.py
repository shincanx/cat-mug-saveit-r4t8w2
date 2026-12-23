"""I Tried to Save It.

The whole defence rests on a costume change. A grey cat sits beside a
coffee mug that is very clearly lying on its side, a glossy brown lake
spreading across the marble counter, and instead of fleeing the scene it
has arrived wearing a little red paramedic vest. Both paws hold tiny
defibrillator paddles against the fallen mug, as though the patient
might yet be revived if everyone stays calm and nobody asks awkward
questions about who was on the counter first.

That is the joke in one glance: the suspect has rebranded himself as
the first responder. His expression does the heavy lifting. He stares
straight at the viewer, chin level, one eyebrow raised, wearing the
offended dignity of a professional whose rescue work is being doubted.
The spill is large, the mug is unmistakably down, and his composure is
far too complete for an innocent bystander who just happened to own
miniature emergency equipment.

This program simply delivers that square picture. The PNG lives next
to this file in the repository, so the code finds it through its own
location rather than trusting whatever directory it happens to be
launched from, then copies the bytes unchanged into the output folder
the runner provides.
"""

import os
from pathlib import Path


def main() -> None:
    # The evidence photograph sits beside this script, wherever the
    # repository has been unpacked for judging.
    source = Path(__file__).parent / "entry.png"

    # The destination belongs to the runner, not to us; honour its
    # folder and create it if this is the first thing written there.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    # Before the paddles come out, confirm the patient really is a PNG.
    # Checking the eight-byte signature catches a truncated or swapped
    # file here, with a clear error, instead of handing the judges a
    # mystery blob and hoping their viewer is feeling generous.
    data = source.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is missing its PNG signature")

    # Copy the picture byte for byte: no re-encoding, no cropping,
    # no last-minute attempts to tidy up the coffee. The paramedic's
    # reputation depends on the scene reaching the judges untouched.
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
