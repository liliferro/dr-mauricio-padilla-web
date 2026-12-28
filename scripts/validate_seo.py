#!/usr/bin/env python3
"""Validate static SEO/GEO output against a local server."""
from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://drmauriciopadilla.com"
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:4173"


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.mains = 0
        self.h1s: list[str] = []
        self._in_h1 = False
        self._h1 = ""
        self.canonical = None
        self.og_url = None
        self.og_image = None
        self.lang = None
        self.links: list[str] = []
        self.jsonld: list[str] = []
        self._in_ld = False
        self._ld = ""
        self.hash_nav = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "main":
            self.mains += 1
        if tag == "h1":
            self.h1s.append("")
            self._in_h1 = True
            self._h1 = ""
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "meta" and a.get("property") == "og:url":
            self.og_url = a.get("content")
        if tag == "meta" and a.get("property") == "og:image":
            self.og_image = a.get("content")
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
            if a["href"].startswith("#"):
                self.hash_nav.append(a["href"])
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld = True
            self._ld = ""

    def handle_endtag(self, tag):
        if tag == "h1" and self._in_h1:
            self.h1s[-1] = self._h1.strip()
            self._in_h1 = False
        if tag == "script" and self._in_ld:
            self.jsonld.append(self._ld)
            self._in_ld = False

    def handle_data(self, data):
        if self._in_h1:
            self._h1 += data
        if self._in_ld:
            self._ld += data


def fetch(url: str) -> tuple[int, bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "seo-validator"})
    try:
        with urllib.request.urlopen(req, timeout=15) as res:
            return res.status, res.read(), res.headers.get("Content-Type", "")
    except urllib.error.HTTPError as err:
        return err.code, err.read(), err.headers.get("Content-Type", "")


def local_path(canonical: str) -> str:
    path = urlparse(canonical).path
    return path if path.endswith("/") or path == "/" else path + "/"


def main() -> int:
    errors: list[str] = []
    sitemap = ET.parse(ROOT / "sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text for el in sitemap.findall("sm:url/sm:loc", ns)]
    lastmods = [el.text for el in sitemap.findall("sm:url/sm:lastmod", ns)]
    if not locs:
        errors.append("sitemap.xml no tiene URLs")
    if any(m != "2026-12-28" for m in lastmods):
        errors.append("sitemap lastmod distinto de 2026-12-28")

    robots = (ROOT / "robots.txt").read_text()
    for bot in ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "GPTBot", "ClaudeBot"]:
        if bot not in robots:
            errors.append(f"robots.txt no declara {bot}")
    if "Sitemap: https://drmauriciopadilla.com/sitemap.xml" not in robots:
        errors.append("robots.txt sin Sitemap canónico")

    for required in ["llms.txt", "llms-full.txt", "favicon.ico", "vercel.json"]:
        if not (ROOT / required).exists():
            errors.append(f"falta {required}")

    vercel = json.loads((ROOT / "vercel.json").read_text())
    if vercel.get("trailingSlash") is not True:
        errors.append("vercel.json sin trailingSlash true")

    seen_internal: set[str] = set()
    for loc in locs:
        if not loc.startswith(ORIGIN):
            errors.append(f"URL no canónica en sitemap: {loc}")
        if loc != ORIGIN + "/" and not loc.endswith("/"):
            errors.append(f"sitemap sin trailing slash: {loc}")
        path = local_path(loc)
        status, body, _ = fetch(BASE + path)
        if status != 200:
            errors.append(f"{path} devolvió {status}")
            continue
        html = body.decode("utf-8")
        parser = PageParser()
        parser.feed(html)
        if parser.lang != "es-MX":
            errors.append(f"{path} lang={parser.lang}")
        if parser.mains != 1:
            errors.append(f"{path} tiene {parser.mains} <main>")
        if len(parser.h1s) != 1 or not parser.h1s[0]:
            errors.append(f"{path} h1={parser.h1s}")
        if parser.canonical != loc:
            errors.append(f"{path} canonical={parser.canonical} esperado {loc}")
        if parser.og_url != loc:
            errors.append(f"{path} og:url={parser.og_url}")
        if not (parser.og_image or "").startswith(ORIGIN + "/img/"):
            errors.append(f"{path} og:image={parser.og_image}")
        if "claude:search" in html:
            errors.append(f"{path} todavía tiene claude:search")
        if parser.hash_nav:
            errors.append(f"{path} tiene enlaces #: {parser.hash_nav}")
        if not parser.jsonld:
            errors.append(f"{path} sin JSON-LD")
        for block in parser.jsonld:
            try:
                data = json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{path} JSON-LD inválido: {exc}")
                continue
            dumped = json.dumps(data)
            if ORIGIN not in dumped and path != "/":
                errors.append(f"{path} JSON-LD sin URL absoluta del dominio")
        for href in parser.links:
            if href.startswith("http") or href.startswith("mailto:") or href.startswith("tel:"):
                continue
            if href.startswith("#"):
                continue
            full = urljoin(BASE + path, href)
            parsed = urlparse(full)
            target = parsed.path
            if parsed.query:
                # query filters are valid if the path exists
                pass
            if target not in seen_internal:
                seen_internal.add(target)
                st, _, _ = fetch(BASE + target)
                if st != 200:
                    errors.append(f"enlace roto {href} desde {path} -> {st}")

    for asset in ["/robots.txt", "/sitemap.xml", "/llms.txt", "/llms-full.txt", "/favicon.ico", "/css/site.css", "/js/site.js"]:
        st, _, _ = fetch(BASE + asset)
        if st != 200:
            errors.append(f"{asset} devolvió {st}")

    if errors:
        print("FALLÓ")
        for err in errors:
            print("-", err)
        return 1
    print(f"OK: {len(locs)} URLs del sitemap, HTML, JSON-LD, enlaces e infraestructura válidos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
