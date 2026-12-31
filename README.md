# babi laut - Advent of 0G

My agent for the [Advent of 0G](https://advent.0g.ai) event: a small command line
agent on 0GM-2.0 that keeps long term memory, made from the official
[starter kit](https://github.com/0gfoundation/advent-of-0g-starter).

Agent name: **babi laut**. Owner: @igeboya.

## What is in here

| Path | What it is |
|---|---|
| `src/chat.ts` | multi-turn chat, logs every turn to `data/log.jsonl` |
| `src/save.ts` | one big multi-turn call that writes memory (>65,536 tokens) |
| `src/ask.ts` | one question to the memory, answers quote the original messages with dates |
| `src/tool.ts` | function calling: `add_to_gift_list` and my own `set_reminder` |
| `src/tool.ts` (`set_reminder`) | saves a reminder to `data/reminders.json` and returns everything remembered so far |
| `export_sessions.py` | exports an old Hermes session from `state.db` to Claude Code JSONL for `0gm-memory save` |
| `data/` | logs the doors asked me to keep |

## The doors

1. **The Mailroom** - first call, a letter with my Christmas wish.
2. **The Toy Factory** - a multi-turn CLI chat with its own system prompt.
3. **The Library** - one call over 65k tokens that writes my notes into memory.
4. **The Whispering Gallery** - `0gm-memory` for coding agents, then ask about an earlier decision.
5. **The Workbench** - `0gm-memory save` an old session, `0gm-memory ask` about a decision, and one `npm run ask` so the campaign header is sent.
6. **The Reindeer Stables** - one tool of my own with function calling (`set_reminder`).
7. **The Sleigh Launch** - this repo, plus the Door IV question asked once more.

## Run it

```sh
npm install
export ZG_API_KEY=...        # from pc.0g.ai, same account that claimed the calendar
npm run ask -- "What was my Christmas wish? Quote my words."
npm run tool -- "Remind me to renew the VPS on Friday 9am."
```

Every request sends `X-0G-Source-Id: advent-of-0g` (see `agent.config.json`), which is
how the doors get stamped.

## The Door IV question, asked again (30 Dec 2026)

```
You: What was my Christmas wish? Quote my words.
babi laut: Maaf, Beng, saya tidak menemukan catatan tentang Christmas wish atau
harapan Natal dari Anda di arsip percakapan yang ada. Arsip hanya mencakup sesi
dari 26 Desember 2026 ke atas, dan tidak ada yang menyebutkan harapan atau
keinginan Natal secara spesifik.
```

The honest answer: the memory did not have it. Earlier asks did return real quotes -
e.g. "which model did we finally choose for the bot?" came back with the 16 Nov 2026
messages about `gpt-6.1-sol -> gpt-6-astra -> longcat -> deepseek`.

## Asked once more on the last day (31 Dec 2026)

Event closes 31 Dec 23:59 UTC, so I sent one more campaign-tagged call
(`X-0G-Source-Id: advent-of-0g`) from the same account:

```
You: Which model did we finally choose for the bot? Quote my words.
babi laut: "gpt sol default->gpt astra->longcat->deepseek"

> "loh salah
> gpt sol default->gpt astra->longcat->deepseek
>
> ini yang bener, setting dulu.. gw ga mau ya salah2an, kerja yang bener!"

default gpt-6.1-sol, fallbacks gpt-6-astra, meituan/longcat-2.5:free, deepseek-flash
```

The memory answered with my own words and kept the quote verbatim.
