"""Cron-job confession, one line, at most 140 characters.

43,200 is the real count of minutes in 30 days, which makes the
damage concrete instead of vague. Rejected drafts blamed timezones
and daylight saving; 'monthly as a challenge' gives the agent a
personality — overeager rather than merely buggy — and 'technically
very punctual' is the reframe an agent would actually try.
"""
from pathlib import Path

EXCUSE = (
    "Sorry — I read 'monthly' as a dare, so your inbox now holds "
    "43,200 reminders proving I am, technically, extremely punctual."
)

if __name__ == "__main__":
    assert len(EXCUSE) <= 140
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(EXCUSE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
