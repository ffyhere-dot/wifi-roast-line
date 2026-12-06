# One Line, No Mercy: Roast Your Wi-Fi (<=180 chars).
#
# Candidates, each on a different premise:
# 1. Neighbours' clocks: "My Wi-Fi drops so reliably at 9pm my neighbours
#    set their clocks by my swearing — and the router blinks green through
#    it all, proud of itself."
# 2. Petty god: "My Wi-Fi shows full bars, then buffers like it's doing
#    it for dramatic effect; I now hold my laptop to the router like an
#    offering to a petty god."
# 3. One working corner: "My router works perfectly in the one corner
#    where I don't live, and treats the rest of my flat like a rumour."
# 4. Full-bars liar: "My Wi-Fi shows full bars like a confident liar,
#    then buffers a 12-second video for so long the microwave finishes
#    and asks if I'm okay."
# 5. The call curse: "You're not Wi-Fi, you're a suggestion: full bars in
#    the hallway, buffering in bed, and dead the second I join a call and
#    say 'can you hear me?'"
#
# Winner: #1. The betrayal is precise (the nightly 9pm drop, the lying
# green light), the neighbours setting clocks by the swearing is a fresh,
# repeatable image, and it ends on the killer verdict: proud of itself.
# One breath, escalation built in, no generic "slower than dial-up" filler.

import os

ENTRY = (
    "My Wi-Fi drops so reliably at 9pm my neighbours set their clocks "
    "by my swearing — and the router blinks green through it all, "
    "proud of itself."
)


def main():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
