"""Offline portfolio lab. Only the selected JSON file is read."""
import json
from pathlib import Path
import sys
from html import escape


def label(row, key):
    value = row.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty {key}")
    return value


def review(rows):
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        raise ValueError("Expected a nonempty array of objects")
    results = []
    from collections import Counter
    buckets = Counter()
    for r in rows:
        user, stamp = label(r, "account"), r["epoch"]
        if type(stamp) is not int or stamp < 0 or r["result"] not in ("success", "failure"):
            raise ValueError("Expected epoch seconds and a normalized result")
        key = (user, stamp // 300 * 300)
        buckets[key] += int(r["result"] == "failure")
    for (user, start), count in sorted(buckets.items()):
        results.append((f"{user} / {start}", "Review" if count >= 3 else "Clear",
                        f"{count} failures. Check account history and expected retries."))
    return results


TITLE = 'Authentication event review'


def report(results):
    summary = " · ".join(f"{state} {sum(r[1] == state for r in results)}"
                         for state in ("Review", "Unknown", "Clear"))
    cards = "".join(f'<article class="{status}"><b>{status}</b><h2>{escape(item)}</h2>'
                    f'<p>{escape(reason)}</p></article>'
                    for item, status, reason in results)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title><style>
body{{background:#071012;color:#edf6f4;font:17px/1.55 system-ui;max-width:960px;margin:5% auto;padding:1rem}}
main{{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(min(100%,265px),1fr))}}
article{{padding:1rem;background:#102227;border-top:3px solid currentColor;overflow-wrap:anywhere}}
h2,p{{color:#edf6f4}}header,.Clear{{color:#7fe7dc}}.Review{{color:#efb866}}.Unknown{{color:#ced2e0}}
@media print{{*{{color:black!important;background:white!important}}article{{break-inside:avoid}}}}
</style><header>VIDRARCH / OFFLINE REVIEW</header><h1>{TITLE}</h1>
<h2>{summary}</h2><main>{cards}</main><p>Clear applies only to the rule tested. Confirm context before any change.</p></html>"""


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: python review.py [input.json]")
    source = Path(sys.argv[1] if len(sys.argv) == 2 else "sample.json")
    try:
        output = review(json.loads(source.read_text(encoding="utf-8-sig")))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        sys.exit(f"Invalid input: {exc}")
    with Path("report.html").open("x", encoding="utf-8") as file:
        file.write(report(output))
    print("Created report.html")
