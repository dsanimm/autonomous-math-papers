import json
from pathlib import Path
rows=[json.loads(s.split(' ',4)[4]) for s in Path('discovery.txt').read_text().splitlines()[:21]]
Path('certificate.json').write_text(json.dumps([bytes(sorted(a)).hex() for a in rows],indent=2)+'\n')
