#!/usr/bin/env python3
"""承認済みの日本語原稿 → EN/NL/DE/ES。忠実な翻訳（内容の追加・削除なし）。`claude -p`。"""
import json, re, subprocess, sys
LANGS = {"en": "English (British spelling)", "nl": "Dutch", "de": "German", "es": "Spanish (European)"}
P = """Translate the approved Japanese article below into {langs}. Faithful translation: keep every fact, number and name; do not add or drop information; adapt idioms naturally for each audience. Keep the Markdown structure (## headings and paragraphs). Lines of the form [[youtube:...]], [[image:URL|caption|credit]], [[x:...]], [[instagram:...]] are media embeds: keep them on their own line, keep the URL and credit unchanged, and translate only the caption text. Romanise Japanese proper nouns with macrons omitted (e.g. Dogo, Ehime). Return ONLY JSON:
{{"en":{{"title":"","description":"","hero_alt":"","body_md":""}},"nl":{{...}},"de":{{...}},"es":{{...}}}}
where description = the lead sentence (max 160 chars) and hero_alt = the translated HERO CAPTION (empty if none).

TITLE: {title}
LEAD: {lead}
HERO CAPTION: {hero}
BODY:
{body}"""
def translate(ja, model="opus", hero_alt=""):
    p = P.format(langs=", ".join(f"{k} ({v})" for k, v in LANGS.items()), title=ja["title"], lead=ja["lead"], hero=hero_alt or "", body=ja["body_md"])
    err = None
    for _ in range(3):   # モデルの返す JSON がたまに崩れるので取り直す（2026-12-29 に 1 本が未公開で残った）
        r = subprocess.run(["claude", "-p", p, "--output-format", "json", "--model", model, "--allowedTools", ""], capture_output=True, text=True, timeout=1200)
        try: raw = json.loads(r.stdout).get("result", "")
        except Exception: raw = r.stdout
        raw = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.M).strip()
        try:
            out = json.loads(raw[raw.find("{"):raw.rfind("}") + 1])
            for L in LANGS:
                assert out.get(L, {}).get("title") and out[L].get("body_md"), f"missing {L}"
            return out
        except (ValueError, AssertionError) as e: err = e
    raise err
if __name__ == "__main__":
    meta = json.load(open(sys.argv[1])); print(json.dumps(translate(meta["ja"]), ensure_ascii=False)[:500])
