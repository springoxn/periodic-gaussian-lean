import hashlib
import json
import re
import sys
from pathlib import Path

expected = json.loads(Path('endpoint-signatures.json').read_text(encoding='utf-8'))
output = sys.stdin.read()
signatures = {}
for match in re.finditer(r'^@?([\w.]+)\s*: [^\n]*(?:\n[ \t]+[^\n]*)*', output, re.M):
    normalized = ' '.join(match[0].split())
    signatures[match[1]] = hashlib.sha256(normalized.encode()).hexdigest()[:16]
axioms = {
    name: {item.strip() for item in listing.split(',')}
    for name, listing in re.findall(r"^'([\w.]+)' depends on axioms: \[([^\]]*)\]", output, re.M)
}
permitted = {'propext', 'Classical.choice', 'Quot.sound'}
if signatures != expected:
    sys.exit(f'Endpoint signature drift: {signatures}')
if axioms != dict.fromkeys(expected, permitted):
    sys.exit(f'Unexpected transitive axiom footprint: {axioms}')
for name in expected:
    print(f'PASS {name}: {", ".join(sorted(permitted))}')
