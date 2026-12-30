# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Interroger LegiMaroc (https://www.sgg.gov.ma/legimaroc/), moteur plein texte du BO (fr et ar).

Propre au Maroc : reste dans scripts/ (core/docs/conventions/core-et-surcharges.md).
API notée dans docs/notes/sources-bo.md. Sortie courte : une ligne par texte ou par BO.

    uv run scripts/legimaroc.py texte 05-89            # textes du sommaire : langue, BO, date, numéro, URL
    uv run scripts/legimaroc.py texte 2-07-235 --titre  # avec le titre (tronqué)
    uv run scripts/legimaroc.py pages "assurance volontaire" --lang fr --bo 3389
    uv run scripts/legimaroc.py texte 05-89 --csv /tmp/x.csv

Le numéro d'un texte se cherche avec tirets (« 05-89 ») : les deux éditions sortent. Les pages
rendues par `pages` sont celles de l'index (à confirmer sur l'image : page imprimée ≠ page PDF).
"""

from __future__ import annotations

import argparse
import csv
import http.cookiejar
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.sgg.gov.ma/legimaroc"
UA = "Mozilla/5.0 (X11; Linux x86_64)"


class LegiMaroc:
    def __init__(self, timeout: int = 60):
        self.timeout = timeout
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())
        )
        self.token = self._get("session")["token"]

    def _get(self, chemin: str, **params) -> dict:
        url = f"{BASE}/api/{chemin}"
        if params:
            url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": f"{BASE}/"})
        if getattr(self, "token", None):
            req.add_header("X-BO-Session", self.token)
        # LegiMaroc limite le débit (HTTP 429) : reprises espacées, puis message clair.
        for attente in (15, 60, None):
            try:
                with self.opener.open(req, timeout=self.timeout) as r:
                    return json.load(r)
            except urllib.error.HTTPError as e:
                if e.code != 429:
                    raise
                delai = int(e.headers.get("Retry-After") or attente or 0)
                if attente is None or delai > 120:
                    sys.exit(
                        f"LegiMaroc : trop de requêtes (HTTP 429) ; réessayer dans {delai or 'quelques minutes'} s,"
                        " sans boucle serrée (un balayage de BO par --bo déclenche la limite)."
                    )
                print(f"LegiMaroc : HTTP 429, nouvelle tentative dans {delai} s", file=sys.stderr)
                time.sleep(delai)
        raise AssertionError("inaccessible")

    def textes(self, q: str, limite: int = 200) -> tuple[list[dict], int]:
        items, offset, total = [], 0, 0
        while len(items) < limite:
            d = self._get("liste", q=q, offset=offset, limit=50)
            items += d.get("items", [])
            total = d.get("total") or total
            if not d.get("more") or not d.get("items"):
                break
            offset += 50
        return items[:limite], total or len(items)

    def pages(self, q: str, lang: str | None = None, bo: str | None = None) -> dict:
        return self._get("fulltext", q=q, lang=lang, bo=bo)


def _bo(it: dict) -> str:
    return f"{it['num']}{' bis' if it.get('bis') else ''}"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("texte", help="textes du sommaire dont le numéro ou le titre contient q")
    t.add_argument("q")
    t.add_argument("--lang", choices=["fr", "ar"])
    t.add_argument("--titre", action="store_true", help="afficher le titre (tronqué à 100 car.)")
    t.add_argument("--largeur", type=int, default=100, help="longueur du titre affiché")
    t.add_argument("--limite", type=int, default=200)
    t.add_argument("--csv", help="écrire tous les champs dans ce CSV")
    g = sub.add_parser("pages", help="pages de BO où q paraît (plein texte)")
    g.add_argument("q")
    g.add_argument("--lang", choices=["fr", "ar"])
    g.add_argument("--bo", help="numéro du BO")
    g.add_argument("--max", type=int, default=20, help="BO affichés au plus")
    a = p.parse_args(argv)

    lm = LegiMaroc()
    if a.cmd == "texte":
        items, total = lm.textes(a.q, a.limite)
        if a.lang:
            items = [i for i in items if i.get("lang") == a.lang]
        if a.csv:
            champs = ["lang", "num", "bis", "date_bo", "cat", "numero", "date_txt", "url", "title"]
            with open(a.csv, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=champs, extrasaction="ignore")
                w.writeheader()
                w.writerows(items)
        for i in sorted(items, key=lambda i: (i.get("date_bo") or "", i.get("lang"))):
            ligne = f"{i['lang']}  BO {_bo(i):>9}  {i.get('date_bo')}  {i.get('cat') or '':8} {i.get('numero') or '':12} {i.get('url')}"
            if a.titre:
                ligne += f"\n      {(i.get('title') or '')[: a.largeur]}"
            print(ligne)
        print(f"== {len(items)} texte(s) affiché(s) sur {total} pour « {a.q} »")
    else:
        d = lm.pages(a.q, a.lang, a.bo)
        for grp in d.get("groups", [])[: a.max]:
            pages = ", ".join(str(pg[0]) for pg in grp.get("pages", []))
            print(f"{grp['lang']}  BO {_bo(grp):>9}  {grp.get('date_bo')}  p. {pages or '-'}  {grp.get('url')}")
        print(
            f"== {d.get('total_bo')} BO, {d.get('total_pages')} page(s) pour « {a.q} »"
            f"{' (plafonné)' if d.get('capped') else ''} ; {min(a.max, len(d.get('groups', [])))} BO affiché(s)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
