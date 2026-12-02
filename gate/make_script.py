"""Write a gated-script file in the house layout from a compact JSON spec (2 Dec, batch 2).
python3 gate/make_script.py <spec.json> -> writes spec['path']. Every field check.py reads is in the spec; nothing is invented here."""
import json, sys
s = json.load(open(sys.argv[1]))
def table(rows, head):
    return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(r) + " |" for r in rows)
fm = "\n".join(f"{k}: {v}" for k, v in s['front'].items())
gate = "\n".join(f"- {k}: {v}" for k, v in s['gate'].items())
script = "\n\n".join(s['script'])
out = f"""---
{fm}
---

# {s['gate']['OST']}

## Gate fields
{gate}

## The gap
{s['gap']}

## Line-one gap test (P186)
{table(s['line_one'], ['Test', 'Answer'])}

## The 4 questions (P194)
{table(s['four'], ['Question', 'Answer'])}

## Stack
{s['stack']}

## Script

{script}

## Caption
{s['caption']}

## Pinned comment
{s['pinned']}

## Facts check
{table(s['facts'], ['Claim', 'Source', 'Status'])}

## Humanizer (P169, P202)
{table(s['humanizer'], ['Check', 'Result'])}

## Captivating (P206, P207, P228, P235, P244, P248, P256)
{s['captivating']}

## Scorecard (SCRIPT-SCORECARD.md)
{table(s['scorecard'], ['#', 'Marker', 'Score', 'The line'])}

## Known risks
{s['risks']}
"""
open(s['path'], 'w').write(out)
print('wrote', s['path'])
