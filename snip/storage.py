from __future__ import annotations
import json
import time
import uuid
from pathlib import Path
from typing import Dict, Iterator, List, Optional


class Storage:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)

    def add(self, *, title: str, lang: str, tags: List[str], notes: str, content: str) -> Dict:
        item = {
            "id": uuid.uuid4().hex[:12],
            "title": title,
            "lang": lang,
            "tags": tags,
            "notes": notes,
            "content": content,
            "created_at": int(time.time()),
        }
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
        return item

    def iter(self) -> Iterator[Dict]:
        with self.path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                yield json.loads(line)

    def get(self, id_: str) -> Optional[Dict]:
        for it in self.iter():
            if it.get("id") == id_:
                return it
        return None

    def search(self, q: str) -> List[Dict]:
        def score(it):
            t=it.get("title","" ).lower(); n=it.get("notes","" ).lower();
            c=it.get("content","" ).lower(); ql=q.lower(); sc=0
            if ql in t: sc+=3
            if ql in n: sc+=2
            if ql in c: sc+=1
            return sc
        ql = q.lower()
        res: List[Dict] = []
        for it in self.iter():
            hay = "\n".join([
                it.get("title", ""),
                it.get("notes", ""),
                ",".join(it.get("tags", [])),
                it.get("content", ""),
            ]).lower()
            if ql in hay:
                res.append(it)
        return res

