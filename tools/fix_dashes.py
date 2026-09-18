# -*- coding: utf-8 -*-
"""Normalize non-ASCII punctuation (en/em dashes, curly quotes) in verified_facts
so WhatsApp replies don't show ??? glitches."""
import asyncio, asyncpg

REPL = [("–", "-"), ("—", "-"), ("’", "'"),
        ("‘", "'"), ("“", '"'), ("”", '"'), ("…", "...")]


async def main():
    conn = await asyncpg.connect("postgresql://rapidtruth:rapidtruth@localhost:5432/rapidtruth")
    total = 0
    for bad, good in REPL:
        res = await conn.execute(
            "UPDATE verified_facts SET content = replace(content, $1, $2) WHERE content LIKE '%'||$1||'%'",
            bad, good)
        # res like 'UPDATE n'
        try:
            total += int(res.split()[-1])
        except Exception:
            pass
    # report any remaining non-ascii
    rows = await conn.fetch("SELECT content FROM verified_facts")
    bad_rows = [r["content"] for r in rows if any(ord(c) > 127 for c in r["content"])]
    await conn.close()
    print(f"rows updated: {total}")
    print(f"facts still containing non-ASCII: {len(bad_rows)}")
    for c in bad_rows[:5]:
        print("   ", c[:80])


asyncio.run(main())
