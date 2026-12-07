#!/usr/bin/env python3
"""Bygger index.html ud fra data/k*.json og skabelon.html."""
import json, glob, pathlib

rod = pathlib.Path(__file__).parent
kapitler = [json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
            for f in sorted(glob.glob(str(rod / "data" / "k*.json")))]
kapitler.sort(key=lambda k: k["nr"])
REKKEFOLGE = {"Historie": 0, "Eksempel": 1, "Taktik": 2}
for k in kapitler:
    assert set(i["k"] for i in k["items"]) <= set(REKKEFOLGE), k["nr"]
data = json.dumps(kapitler, ensure_ascii=False, indent=1).replace("</", "<\\/")
html = (rod / "skabelon.html").read_text(encoding="utf-8").replace("/*DATA*/[]", data)
(rod / "index.html").write_text(html, encoding="utf-8")
n = lambda t: sum(1 for k in kapitler for i in k["items"] if i["k"] == t)
print(f"{len(kapitler)} kapitler, {n('Historie')} historier, {n('Eksempel')} eksempler, {n('Taktik')} taktikker")
