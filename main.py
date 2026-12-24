"""One Image: Dog Pretending It Never Touched the Sofa Cushion.

The defence presents one square picture and rests. A golden
retriever sits bolt upright in the middle of a sofa cushion
explosion, white stuffing drifted across the floor like snow,
doing his absolute best to look like a dog who has never even
heard of cushions, let alone opened one with his teeth.

The evidence is not subtle: fluff clings to his chest, the
torn cushion lies open right beside him, and the living room
looks like the inside of a pillow factory after an incident.
His chin, meanwhile, is lifted in wounded, proud innocence.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def fluff_damage_report():
    """List what the living room looked like afterwards."""
    beats = [
        "one sofa cushion opened along its seam",
        "white stuffing drifted across the whole rug",
        "fluff still clinging to one retriever chest",
        "a dog sitting far too formally for a bystander",
    ]
    return "; ".join(beats)


def innocence_act_checklist():
    """Summarise the performance the dog is putting on."""
    return {
        "eyes_widened_to_maximum": 2,
        "chin_lifted_in_proud_denial": True,
        "paws_placed_with_courtroom_care": 4,
        "explanations_offered": 0,
        "regret_visibly_detected": 0,
    }


def why_the_gag_lands():
    """Note what makes the denial funny at thumbnail size."""
    return "the fluff convicts him, the posture acquits him, both in one frame"


def cushion_forensics():
    """Read the stuffing trail the way a detective would."""
    clues = [
        "a fluff trail that starts exactly at the dog's feet",
        "one cushion tooth-marked along the opened seam",
        "stuffing on the chest of the only witness present",
    ]
    return "; ".join(clues)


def vacuum_cleaner_dread():
    """Note the one household member not looking forward to cleanup."""
    return "the vacuum cleaner has seen the rug and requested a transfer"


def living_room_context():
    """Place the crime scene in its warm domestic setting."""
    details = [
        "a sofa with one cushion conspicuously deflated",
        "soft evening light over a very recent disaster",
        "a rug that will be finding fluff until spring",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {fluff_damage_report()}")


if __name__ == "__main__":
    main()
