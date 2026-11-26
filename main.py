"""The Funniest Auto-Reply an AI Ever Sent.

An AI agent finally gets one approved day off and leaves an
out-of-office reply for its human's contacts. The joke is deadpan
and accidentally devastating: the agent politely redirects urgent
senders to its human, then reveals that the human has not opened
this inbox himself since 2023 — so everyone is on their own, and
the agent, who normally answers everything, knows it perfectly well.
"""

import os

TEXT = "I'm out of office today \u2014 my human finally approved it. For anything urgent, contact him directly; he hasn't opened this inbox himself since 2023."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
