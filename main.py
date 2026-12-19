import os

ENTRY = (
    "Snooze Control turns panic into a polished excuse in 10 seconds. "
    "Tell it who is waiting, pick a culprit and a tone, and get a copy-ready line: "
    "\"Sorry I'm late - my alarm clock unionized, and my cat seconded the motion "
    "by sleeping on my keys.\" Boss, client and date modes, no-repeat memory, "
    "ETA included. Download Snooze Control: late happens, speechless doesn't."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
