"""Extrait les références datées (metadata.reference, dict date -> liste) des paramètres d'un openfisca-morocco >= 0.20.

Usage : uv run python scripts/references_openfisca.py <dossier parameters/> > docs/notes/revue-openfisca/references-<version>.csv
(wheel : pip download --no-deps openfisca-morocco==<v> -d /tmp/x && unzip /tmp/x/*.whl -d /tmp/x/w)
"""
import csv
import pathlib
import sys

import yaml

rows=[]
root=pathlib.Path(sys.argv[1])
def walk(node, path, f):
    if isinstance(node, dict):
        md=node.get('metadata') or {}
        ref=md.get('reference') if isinstance(md,dict) else None
        if isinstance(ref, dict):
            for d, lst in ref.items():
                for r in (lst if isinstance(lst,list) else [lst]):
                    if isinstance(r,dict): rows.append((path, str(d), r.get('title',''), r.get('href','')))
                    else: rows.append((path,str(d),str(r),''))
        elif isinstance(ref, list):
            for r in ref: rows.append((path,'',str(r.get('title','') if isinstance(r,dict) else r), r.get('href','') if isinstance(r,dict) else ''))
        for k,v in node.items():
            if k not in ('metadata','values','brackets'): walk(v, f"{path}.{k}", f)
for f in sorted(root.rglob('*.yaml')):
    p='.'.join(f.relative_to(root).with_suffix('').parts)
    walk(yaml.safe_load(f.read_text()), p, f)
w=csv.writer(sys.stdout); w.writerow(['parametre','date','titre','href']); w.writerows(rows)
