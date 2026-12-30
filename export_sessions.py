"""Ekspor sesi Hermes lama dari state.db ke JSONL format Claude Code (buat 0gm-memory)."""
import json
import re
import sqlite3
import sys

DB = r"D:/Installation Place/HermesDesktopData-v2/profiles/content/state.db"
OUT = sys.argv[1] if len(sys.argv) > 1 else "hermes-sessions.jsonl"
TARGET_CHARS = int(sys.argv[2]) if len(sys.argv) > 2 else 320_000

SECRETS = [
    (re.compile(r"sk-[A-Za-z0-9_\-]{10,}"), "sk-***"),
    (re.compile(r"ghp_[A-Za-z0-9]{10,}"), "ghp_***"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{10,}"), "github_pat_***"),
    (re.compile(r"xox[bap]-[A-Za-z0-9\-]{10,}"), "xox-***"),
    (re.compile(r"AKIA[A-Z0-9]{12,}"), "AKIA***"),
    (re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{5,}"), "jwt-***"),
    (re.compile(r"(?i)(api[_-]?key|token|password|secret)\s*[=:]\s*\S{8,}"), r"\1=***"),
]


def clean(text: str) -> str:
    for rx, rep in SECRETS:
        text = rx.sub(rep, text)
    return text


def main():
    db = sqlite3.connect(DB)
    rows = db.execute(
        "select role, content, timestamp from messages "
        "where session_id = ? and role in ('user','assistant') and content is not null and content != '' "
        "order by id",
        ("local-63afc0cec15285cda12562d75d9ff5e2a837d8826b79f5fa88ebb829f6cf00d7",),
    )
    n = total = 0
    with open(OUT, "w", encoding="utf-8") as f:
        for role, content, ts in rows:
            content = clean(content)
            if role == "assistant":
                rec = {"type": "assistant",
                       "message": {"role": "assistant", "content": [{"type": "text", "text": content}]},
                       "timestamp": ts}
            else:
                rec = {"type": "user", "message": {"role": "user", "content": content}, "timestamp": ts}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
            total += len(content)
            if total >= TARGET_CHARS:
                break
    print(f"{n} pesan, {total} karakter -> {OUT}")


if __name__ == "__main__":
    main()
