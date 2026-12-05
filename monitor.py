import json
import time
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from datetime import datetime, timezone

sites = json.loads(Path('sites.json').read_text())
rows = ['# ATLAS Site Health Report', '', datetime.now(timezone.utc).isoformat(), '', '| Site | Status | HTTP | Response (ms) |', '|---|---|---|---|']
failed = False
for url in sites:
    start = time.monotonic()
    code = None
    try:
        with urlopen(Request(url, headers={'User-Agent': 'ATLAS-Health-Monitor/1.0'}), timeout=10) as response:
            code = response.status
    except HTTPError as exc:
        code = exc.code
    except (OSError, ValueError):
        pass
    healthy = code is not None and 200 <= code < 400
    failed |= not healthy
    rows.append(f'| {url} | {"UP" if healthy else "CHECK FAILED"} | {code or "N/A"} | {round((time.monotonic()-start)*1000)} |')
report = '\n'.join(rows) + '\n'
Path('health-report.md').write_text(report)
print(report)
raise SystemExit(int(failed))
