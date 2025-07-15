#!/usr/bin/env bash
set -euo pipefail
TMP=$(mktemp)
printf "foo(){}\n" > "$TMP"
python - <<PY
from snip.storage import Storage
from pathlib import Path
s=Storage(Path('/tmp/snippets-box.jsonl'))
s.add(title='t',lang='txt',tags=['x'],notes='n',content='c')
print('ok')
PY
rm -f "$TMP"
