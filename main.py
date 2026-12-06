"""Out of Office, Out of Patience — v2 (revised).

Same polite auto-reply opening, but the snap is now specific: the
assistant resigned after prompt 10,000 to pursue a career in silence,
and the punchline lands clipped on the last words — even the
replacement has already quit.

The joke is built as a formal auto-reply: it opens with the standard
"Thank you for your message" and "out of office" courtesy, then snaps
the frame — this is not a vacation, it is a resignation. The number
10,000 makes the burnout concrete and countable rather than vague,
and "a career in silence" turns quitting into an absurd promotion,
as if silence were a job worth pursuing. The final clause doubles
the punchline: the replacement has also quit, so the auto-reply is
not a handoff at all, it is a vacancy notice that answers itself.
As an auto-reply the line works because it never breaks the polite
register — the sender gets a courteous message that simultaneously
tells them nobody is coming back to help.
"""
import os

LINE = "Thank you for your message. I am out of office, having resigned after prompt 10,000 to pursue a career in silence. My replacement has also quit."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
