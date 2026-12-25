# Candidates (judged: on-subject mug texting at 3 PM for a refill,
# joke lands with a specific turn, mug voice, tight, clean):
# 1. "hi it's me ur mug, i'm empty, pls refill"
#    -> generic complaint, no turn. Reject.
# 2. "3 PM. I'm empty, you're slumped, and the coffee machine is RIGHT THERE. We can fix both of us."
#    -> on-subject, decent turn, but caps shout and machine detail dilutes.
# 3. "It's 3 PM and I've been holding air since lunch. One refill and I'll stop judging your posture."
#    -> specific ("holding air"), dramatic desk-mug voice, posture turn. Strongest.
# 4. "hey. empty mug here. you've checked your phone 40 times and me zero. coffee. now. please."
#    -> funny grievance, but phone stat is invented and ending is flat.
# 5. "3:00 PM: I am 100% ceramic, 0% coffee. This ratio is a cry for help. Refill me?"
#    -> neat ratio joke, voice more robot than thirsty mug.
# 6. "You've refilled your water bottle twice. I've had one coffee and a dream. It's 3 PM. Fix this."
#    -> jealous-mug angle is good, water bottle may not be on every desk.
# 7. "hi, your mug. currently: empty. also currently: watching you yawn into your keyboard. refill?"
#    -> vivid desk scene, but two "currently" beats slow the punch.
# 8. "3 PM status: no coffee, cold ring on your desk, dramatic sighs. One refill ends this trilogy."
#    -> cold ring is specific; "trilogy" ending is clever but less mug-voiced.
#
# Winner: candidate 3. Revision pass (tighten, move the laugh to the
# last words, make the refill ask explicit and urgent):
#   "3 PM: I've been holding air since lunch. Refill me before your posture files a formal complaint."
# Changes: dropped "It's/and", "judging" -> "files a formal complaint"
# (funnier, more dramatic), refill ask now drives the sentence.
# Final text is 96 characters, within the 160-character limit.
import os

TEXT = "3 PM: I've been holding air since lunch. Refill me before your posture files a formal complaint."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
