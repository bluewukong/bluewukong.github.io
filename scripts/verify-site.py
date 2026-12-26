#!/usr/bin/env python3
"""Static verification for the Blue Monkey — Programmer Wukong profile site.

Zero third-party dependencies (Python 3 standard library only).
Run from the repository root:  python scripts/verify-site.py
Exit code 0 = all checks PASS, 1 = at least one FAIL.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE_FILES = ["index.html", "style.css", "app.js", "favicon.svg"]
BUDGET_BYTES = 307200  # 307,200 bytes = 300 KiB (data-model.md Site.resourceBudget)
SELF_URL = "https://bluewukong.github.io/"
MDPRO_URL = "https://github.com/bluewukong/MDPro"

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

FORBIDDEN_TERMS = [
    "Trae Solo",
    "King Kong",
    "Donkey Kong",
    "Black Myth",
    "Lorem ipsum",
    "[TBD]",
    "TODO",
]

OLD_ANCHOR_IDS = ["intro", "setup", "basic", "advanced", "agent", "mcp", "examples"]

REQUIRED_IDS = [
    "main-content", "home", "home-title", "about", "about-title",
    "skills", "skills-title", "works", "works-title", "manifesto",
    "manifesto-title", "habitat", "habitat-title", "primary-nav",
    "footer", "cloud-egg", "cloud-count", "cloud-quip",
]

EXPECTED_NAV_LABELS = ["Home", "About", "Skills", "Works", "Manifesto", "Habitat"]
EXPECTED_H2 = [
    "Meet the Gorilla Behind the Keyboard",
    "The Skills Grove",
    "Fictional Projects from the Grove",
    "The Gorilla Coding Laws",
    "The Habitat",
]

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HEX_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")


class Node:
    def __init__(self, tag: str, attrs: dict[str, str], parent: "Node | None") -> None:
        self.tag = tag
        self.attrs = attrs
        self.parent = parent
        self.children: list[Node | str] = []

    def text(self) -> str:
        parts: list[str] = []
        for child in self.children:
            if isinstance(child, str):
                parts.append(child)
            else:
                parts.append(child.text())
        return "".join(parts)

    def norm_text(self) -> str:
        return re.sub(r"\s+", " ", self.text()).strip()

    def iter_nodes(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.iter_nodes()


class TreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = Node("#document", {}, None)
        self.stack = [self.root]

    def handle_starttag(self, tag: str, attrs) -> None:
        attr_map = {name.lower(): (value if value is not None else "") for name, value in attrs}
        node = Node(tag.lower(), attr_map, self.stack[-1])
        self.stack[-1].children.append(node)
        if node.tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag: str, attrs) -> None:
        attr_map = {name.lower(): (value if value is not None else "") for name, value in attrs}
        node = Node(tag.lower(), attr_map, self.stack[-1])
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data: str) -> None:
        self.stack[-1].children.append(data)


class Report:
    def __init__(self) -> None:
        self.results: list[tuple[str, bool, str]] = []

    def check(self, name: str, condition: bool, detail: str = "") -> bool:
        self.results.append((name, bool(condition), detail))
        return bool(condition)

    def section(self, label: str, checks: list[tuple]) -> None:
        for item in checks:
            name, ok = item[0], item[1]
            detail = item[2] if len(item) > 2 else ""
            self.check(f"{label} — {name}", ok, detail)

    def print(self) -> int:
        failed = 0
        for name, ok, detail in self.results:
            status = "PASS" if ok else "FAIL"
            if not ok:
                failed += 1
            line = f"[{status}] {name}"
            if detail and (not ok or detail.startswith("info:")):
                line += f" :: {detail}"
            print(line)
        total = len(self.results)
        print("")
        print(f"Summary: {total - failed}/{total} checks passed, {failed} failed")
        print(f"Core resource total: {CORE_BYTES} bytes / {BUDGET_BYTES} bytes (300 KiB)")
        return 0 if failed == 0 else 1


def load_files(report: Report) -> dict[str, str]:
    texts: dict[str, str] = {}
    for name in CORE_FILES:
        path = ROOT / name
        if not path.is_file():
            report.check(f"file exists: {name}", False, f"missing {path}")
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            report.check(f"UTF-8 decode: {name}", False, str(exc))
            continue
        report.check(f"UTF-8 decode: {name}", True)
        report.check(f"no BOM: {name}", not raw.startswith(b"\xef\xbb\xbf"))
        texts[name] = text
    return texts


def grayscale_ok(hex_value: str) -> bool:
    digits = hex_value[1:].lower()
    if len(digits) == 3:
        digits = "".join(ch * 2 for ch in digits)
    if len(digits) != 6:
        return False
    r, g, b = digits[0:2], digits[2:4], digits[4:6]
    return r == g == b


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError, ValueError):
        pass

    global CORE_BYTES
    CORE_BYTES = 0
    report = Report()
    texts = load_files(report)

    if "index.html" not in texts:
        report.print()
        return 1

    builder = TreeBuilder()
    builder.feed(texts["index.html"])
    root = builder.root
    nodes = list(root.iter_nodes())
    html_node = next((n for n in nodes if n.tag == "html"), None)

    def nodes_by_tag(tag: str) -> list[Node]:
        return [n for n in nodes if n.tag == tag]

    def nodes_with_attr(attr: str) -> list[Node]:
        return [n for n in nodes if attr in n.attrs]

    def find_element(tag: str, attr: str, value: str) -> Node | None:
        return next((n for n in nodes if n.tag == tag and n.attrs.get(attr) == value), None)

    # ------------------------------------------------------------------ V1
    v1: list[tuple[str, bool, str]] = []
    v1.append(("html lang=en", html_node is not None and html_node.attrs.get("lang") == "en"))
    ids = [n.attrs["id"] for n in nodes_with_attr("id") if n.attrs["id"]]
    v1.append(("no duplicate ids", len(ids) == len(set(ids)), f"ids={len(ids)}"))
    missing_ids = [i for i in REQUIRED_IDS if i not in ids]
    v1.append(("required ids present", not missing_ids, f"missing={missing_ids}"))
    h1s = nodes_by_tag("h1")
    h2s = nodes_by_tag("h2")
    v1.append(("exactly one h1", len(h1s) == 1, f"h1 count={len(h1s)}"))
    v1.append(("h1 text is Blue Monkey", len(h1s) == 1 and h1s[0].norm_text() == "Blue Monkey"))
    heading_tags = [n.tag for n in nodes if n.tag in {"h1", "h2", "h3", "h4", "h5", "h6"}]
    levels = [int(t[1]) for t in heading_tags]
    ordered_ok = bool(levels) and levels[0] == 1 and all(
        levels[i] <= levels[i - 1] + 1 for i in range(1, len(levels))
    )
    v1.append(("heading hierarchy ordered without skips", ordered_ok, f"levels={levels}"))
    v1.append(("exactly 5 section h2 headings (About..Habitat)", len(h2s) == 5, f"h2 count={len(h2s)}"))
    v1.append(("five section h2 titles match content spec",
               [h.norm_text() for h in h2s] == EXPECTED_H2))
    v1.append(("header landmark present", len(nodes_by_tag("header")) >= 1))
    v1.append(("exactly one main landmark", len(nodes_by_tag("main")) == 1))
    v1.append(("footer landmark is #footer", len(nodes_by_tag("footer")) == 1
               and nodes_by_tag("footer")[0].attrs.get("id") == "footer"))
    navs = nodes_by_tag("nav")
    v1.append(("primary nav with aria-label=Primary", len(navs) == 1
               and navs[0].attrs.get("id") == "primary-nav"
               and navs[0].attrs.get("aria-label") == "Primary"))
    sections = nodes_by_tag("section")
    sec_named_ok = len(sections) >= 6
    for sec in sections:
        label_id = sec.attrs.get("aria-labelledby", "")
        target = next((n for n in nodes if n.attrs.get("id") == label_id), None)
        if not label_id or target is None or target.tag not in {"h1", "h2", "h3"}:
            sec_named_ok = False
    v1.append(("all sections have valid aria-labelledby headings", sec_named_ok))
    skip = next((n for n in nodes if n.tag == "a" and "skip-link" in n.attrs.get("class", "").split()), None)
    v1.append(("skip link points to #main-content", skip is not None
               and skip.attrs.get("href") == "#main-content"
               and skip.norm_text() == "Skip to main content"))
    nav_node = find_element("nav", "id", "primary-nav")
    nav_links = [n for n in (list(nav_node.iter_nodes()) if nav_node else []) if n.tag == "a"]
    v1.append(("nav has exactly 6 links", len(nav_links) == 6, f"count={len(nav_links)}"))
    v1.append(("nav labels match content spec",
               [n.norm_text() for n in nav_links] == EXPECTED_NAV_LABELS))
    nav_hrefs = [n.attrs.get("href", "") for n in nav_links]
    v1.append(("nav hrefs are the 6 section anchors",
               nav_hrefs == ["#home", "#about", "#skills", "#works", "#manifesto", "#habitat"]))
    id_set = set(ids)
    external_a = [n for n in nodes if n.tag == "a" and not n.attrs.get("href", "").startswith("#")]
    unexpected_external = [n.attrs.get("href", "") for n in external_a if n.attrs.get("href") != MDPRO_URL]
    v1.append(("only external <a> is the single MDPro link (CR-001)",
               len(external_a) == 1 and not unexpected_external,
               f"external={[n.attrs.get('href') for n in external_a]}"))
    unresolved = [n.attrs.get("href", "") for n in nodes if n.tag == "a"
                  and n.attrs.get("href", "").startswith("#")
                  and n.attrs.get("href", "")[1:] not in id_set]
    v1.append(("all internal anchor targets resolve", not unresolved, f"unresolved={unresolved}"))
    report.section("V1 structure/anchors", v1)

    # ------------------------------------------------------------------ V2
    v2: list[tuple[str, bool, str]] = []
    bad_form = [n.tag for n in nodes if n.tag in {"form", "input", "textarea", "select"}]
    v2.append(("no form controls", not bad_form, f"found={bad_form}"))
    rendered_text = root.text()
    meta_values = " ".join(n.attrs.get("content", "") for n in nodes
                           if n.tag == "meta" and "content" in n.attrs)
    emails = EMAIL_RE.findall(rendered_text + " " + meta_values)
    v2.append(("no email addresses in text/meta", not emails, f"found={emails}"))
    external_res = []
    for n in nodes:
        if n.tag == "link":
            href = n.attrs.get("href", "")
            if n.attrs.get("rel") in {"stylesheet", "icon"} and (
                href.startswith("http") or href.startswith("//")
            ):
                external_res.append(href)
        if n.tag == "script":
            src = n.attrs.get("src", "")
            if src.startswith("http") or src.startswith("//") or not src:
                external_res.append(src or "(inline/missing)")
    v2.append(("local stylesheet/script/icon only", not external_res, f"found={external_res}"))
    forbidden_resource_tags = [n.tag for n in nodes
                               if n.tag in {"img", "iframe", "embed", "object", "video", "audio", "source"}]
    v2.append(("no external media/embed tags", not forbidden_resource_tags))
    http_index = re.findall(r"https?://[^\s\"'<>]+", texts["index.html"])
    expected_urls = [SELF_URL, SELF_URL, MDPRO_URL]
    v2.append(("index.html contains only 3 allowed URLs (canonical, og:url, MDPro link)",
               http_index == expected_urls, f"found={http_index}"))
    canonical_ok = any(n.tag == "link" and n.attrs.get("rel") == "canonical"
                       and n.attrs.get("href") == SELF_URL for n in nodes)
    og_url_ok = any(n.tag == "meta" and n.attrs.get("property") == "og:url"
                    and n.attrs.get("content") == SELF_URL for n in nodes)
    v2.append(("canonical and og:url are the self URL", canonical_ok and og_url_ok))
    mdpro_anchors = [n for n in nodes if n.tag == "a" and n.attrs.get("href") == MDPRO_URL]
    v2.append(("exactly one external <a> and it is the MDPro GitHub link",
               len(external_a) == 1 and len(mdpro_anchors) == 1
               and mdpro_anchors[0] is external_a[0],
               f"external={len(external_a)} mdpro={len(mdpro_anchors)}"))
    mdpro_attrs_ok = False
    if len(mdpro_anchors) == 1:
        rel_tokens = set(mdpro_anchors[0].attrs.get("rel", "").split())
        mdpro_attrs_ok = (mdpro_anchors[0].attrs.get("target") == "_blank"
                          and {"noopener", "noreferrer"} <= rel_tokens)
    v2.append(("MDPro link has target=_blank and rel noopener noreferrer", mdpro_attrs_ok))
    v2.append(("favicon.svg has only the SVG xmlns URL",
               len(re.findall(r"https?://[^\s\"'<>]+", texts["favicon.svg"]))
               == 1 and 'xmlns="http://www.w3.org/2000/svg"' in texts["favicon.svg"]))
    v2.append(("style.css and app.js contain zero URLs",
               not re.search(r"https?://", texts["style.css"])
               and not re.search(r"https?://", texts["app.js"])))
    report.section("V2 zero external links/forms", v2)

    # ------------------------------------------------------------------ V3
    v3: list[tuple[str, bool, str]] = []
    v3.append(("lang=en on html element", html_node is not None and html_node.attrs.get("lang") == "en"))
    all_text_meta = rendered_text + " " + meta_values
    cjk_hits = CJK_RE.findall(all_text_meta)
    v3.append(("zero CJK characters in rendered text/meta", not cjk_hits, f"hits={cjk_hits[:5]}"))

    def emoji_hits(value: str) -> list[str]:
        out = []
        for ch in value:
            cp = ord(ch)
            if 0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or cp in (0xFE0F, 0x200D):
                out.append(f"U+{cp:04X}")
        return out

    emoji_all = []
    for name, text in texts.items():
        hits = emoji_hits(text)
        if hits:
            emoji_all.append((name, hits[:5]))
    v3.append(("zero color-emoji code points in site files", not emoji_all, f"found={emoji_all}"))
    term_hits = []
    for term in FORBIDDEN_TERMS:
        for name, text in texts.items():
            if term in text:
                term_hits.append((name, term))
    v3.append(("explicit forbidden terms all = 0", not term_hits, f"found={term_hits}"))
    old_id_hits = []
    for old in OLD_ANCHOR_IDS:
        if re.search(r"""id\s*=\s*["']""" + re.escape(old) + r"""["']""", texts["index.html"]):
            old_id_hits.append(old)
    v3.append(("old tutorial anchor ids all = 0", not old_id_hits, f"found={old_id_hits}"))
    report.section("V3 language/forbidden terms (incl. V9)", v3)

    # ------------------------------------------------------------------ V4
    v4: list[tuple[str, bool, str]] = []
    bad_colors: list[tuple[str, str]] = []
    for name in ("index.html", "style.css", "favicon.svg"):
        for match in HEX_RE.findall(texts[name]):
            if not grayscale_ok(match):
                bad_colors.append((name, match))
    v4.append(("all hex colors are grayscale (R=G=B)", not bad_colors, f"non-gray={bad_colors}"))
    color_fn = []
    for name in ("index.html", "style.css", "favicon.svg"):
        if re.search(r"\b(?:rgb|rgba|hsl|hsla)\s*\(", texts[name]):
            color_fn.append(name)
    v4.append(("no rgb()/hsl() color functions", not color_fn, f"found={color_fn}"))
    fav_hex = {h.lower() for h in HEX_RE.findall(texts["favicon.svg"])}
    fav_palette = {"#0a0a0a", "#2e2e2e", "#8a8a8a", "#c7c7c7", "#f7f7f7", "#ffffff"}
    v4.append(("favicon.svg uses only the approved grayscale palette",
               fav_hex <= fav_palette, f"colors={sorted(fav_hex)}"))
    v4.append(("style.css prefers-reduced-motion support",
               "prefers-reduced-motion" in texts["style.css"]))
    v4.append(("style.css forced-colors support",
               "forced-colors" in texts["style.css"]))
    v4.append(("style.css focus-visible styling",
               "focus-visible" in texts["style.css"]))
    v4.append(("style.css smooth scroll gated behind no-preference",
               "prefers-reduced-motion: no-preference" in texts["style.css"]))
    v4.append(("style.css has sticky header + scroll-padding-top",
               "position: sticky" in texts["style.css"]
               and "scroll-padding-top" in texts["style.css"]))
    v4.append(("style.css has pixel crispEdges + hard edges baseline",
               "shape-rendering: crispEdges" in texts["style.css"]
               and "border-radius" not in texts["style.css"]))
    report.section("V4 grayscale/a11y/pixel baseline", v4)

    # ------------------------------------------------------------------ V5
    v5: list[tuple[str, bool, str]] = []
    tags_persona = nodes_with_attr("data-persona-tag")
    v5.append(("exactly 3 persona tags", len(tags_persona) == 3, f"count={len(tags_persona)}"))
    cats = nodes_with_attr("data-skill-category")
    items = nodes_with_attr("data-skill-item")
    v5.append(("at least 3 skill categories", len(cats) >= 3, f"count={len(cats)}"))
    v5.append(("at least 8 skill items", len(items) >= 8, f"count={len(items)}"))
    tier_ok = True
    tier_detail = ""
    for item in items:
        tier_raw = item.attrs.get("data-banana-tier", "")
        name = item.norm_text()
        if tier_raw not in {"1", "2", "3", "4", "5"}:
            tier_ok = False
            tier_detail = f"bad tier={tier_raw!r} in {name[:40]}"
            break
        tier = int(tier_raw)
        if f"{tier} / 5 bananas" not in name:
            tier_ok = False
            tier_detail = f"missing rating text for tier {tier} in {name[:40]}"
            break
        filled = sum(1 for n in item.iter_nodes() if "banana--filled" in n.attrs.get("class", "").split())
        empty = sum(1 for n in item.iter_nodes() if "banana--empty" in n.attrs.get("class", "").split())
        if filled != tier or empty != 5 - tier:
            tier_ok = False
            tier_detail = f"icon counts filled={filled} empty={empty} tier={tier} in {name[:40]}"
            break
    v5.append(("every skill item has tier 1-5, matching text and 5 banana icons", tier_ok, tier_detail))
    cards = nodes_with_attr("data-project-card")
    v5.append(("project cards between 3 and 6", 3 <= len(cards) <= 6, f"count={len(cards)}"))
    cards_ok = True
    card_detail = ""
    for card in cards:
        sub_nodes = list(card.iter_nodes())
        if any(n.tag in {"a", "button"} or "href" in n.attrs for n in sub_nodes):
            cards_ok = False
            card_detail = "card contains link/button/href"
            break
        tags = [n for n in sub_nodes if n.tag == "li" and "chip" in n.attrs.get("class", "").split()]
        if not (2 <= len(tags) <= 4):
            cards_ok = False
            card_detail = f"card tags={len(tags)}"
            break
        if "Fictional — coming soon" not in card.norm_text():
            cards_ok = False
            card_detail = "missing non-link status label"
            break
        if re.search(r"https?://", card.text()):
            cards_ok = False
            card_detail = "card text contains URL"
            break
    v5.append(("project cards are non-link cards with 2-4 tags and status label", cards_ok, card_detail))
    laws = nodes_with_attr("data-law")

    def has_ol_ancestor(node: Node) -> bool:
        cur = node.parent
        while cur is not None:
            if cur.tag == "ol":
                return True
            cur = cur.parent
        return False

    v5.append(("manifesto laws 3-5 items inside <ol>",
               3 <= len(laws) <= 5 and all(has_ol_ancestor(law) for law in laws), f"count={len(laws)}"))
    entries = nodes_with_attr("data-habitat-entry")
    v5.append(("exactly 4 habitat entries", len(entries) == 4, f"count={len(entries)}"))
    habitat = find_element("section", "id", "habitat")
    habitat_ok = habitat is not None
    if habitat is not None:
        for n in habitat.iter_nodes():
            if n.tag in {"a", "form", "input", "textarea", "select"} or "href" in n.attrs:
                habitat_ok = False
                break
        if re.search(r"https?://|mailto:|tel:", habitat.text()):
            habitat_ok = False
    v5.append(("habitat is plain text only (no links/URLs/forms)", habitat_ok))

    def has_ancestor(node: Node, *, tag: str | None = None, elem_id: str | None = None) -> bool:
        cur = node.parent
        while cur is not None:
            if (tag is None or cur.tag == tag) and (elem_id is None or cur.attrs.get("id") == elem_id):
                return True
            cur = cur.parent
        return False

    promos = nodes_with_attr("data-mdpro-promo")
    promo_ok = (len(promos) == 1 and promos[0].tag == "aside"
                and has_ancestor(promos[0], tag="section", elem_id="manifesto"))
    v5.append(("exactly one MDPro promo aside inside #manifesto", promo_ok, f"count={len(promos)}"))
    if len(promos) == 1:
        promo = promos[0]
        pnodes = list(promo.iter_nodes())
        ptext = promo.norm_text()
        eyebrow_ok = "// FIELD-TESTED TOOL" in ptext
        title_node = next((n for n in pnodes if n.tag == "h3" and n.attrs.get("id") == "mdpro-title"), None)
        title_ok = title_node is not None and title_node.norm_text() == "Even a Gorilla Has to Read the Docs"
        body_node = next((n for n in pnodes if "mdpro-promo__body" in n.attrs.get("class", "").split()), None)
        expected_body = (
            "When Blue Monkey is buried in Markdown, he opens MDPro — a read-only Markdown reader "
            "built for the AI coding era. Double-click a .md file, read it cleanly, close it. "
            "No editing, no library, no fuss. Think of it as a banana for your documentation."
        )
        body_ok = body_node is not None and body_node.norm_text() == expected_body
        plink = next((n for n in pnodes if n.tag == "a"), None)
        link_classes = set(plink.attrs.get("class", "").split()) if plink else set()
        link_ok = (plink is not None and plink.attrs.get("href") == MDPRO_URL
                   and plink.attrs.get("target") == "_blank"
                   and {"noopener", "noreferrer"} <= set(plink.attrs.get("rel", "").split())
                   and plink.norm_text() == "Inspect MDPro on GitHub (opens in a new tab)"
                   and {"btn", "btn--primary", "mdpro-promo__link"} <= link_classes)
        aria_ok = promo.attrs.get("aria-labelledby") == "mdpro-title"
        v5.append(("MDPro promo structure/copy/link/aria match content spec",
                   eyebrow_ok and title_ok and body_ok and link_ok and aria_ok,
                   f"eyebrow={eyebrow_ok} title={title_ok} body={body_ok} link={link_ok} aria={aria_ok}"))
    else:
        v5.append(("MDPro promo structure/copy/link/aria match content spec", False, "promo count != 1"))
    works_node = find_element("section", "id", "works")
    works_links = [n for n in (list(works_node.iter_nodes()) if works_node else []) if n.tag == "a" or "href" in n.attrs]
    hab_links = [n for n in (list(habitat.iter_nodes()) if habitat else []) if n.tag == "a" or "href" in n.attrs]
    v5.append(("Works and Habitat contain zero links", not works_links and not hab_links,
               f"works={len(works_links)} habitat={len(hab_links)}"))
    hero_alias = next((n.norm_text() for n in nodes if "hero__alias" in n.attrs.get("class", "").split()), "")
    slogan = next((n.norm_text() for n in nodes if "hero__slogan" in n.attrs.get("class", "").split()), "")
    v5.append(("hero alias is Programmer Wukong", hero_alias == "Programmer Wukong", f"got={hero_alias!r}"))
    v5.append(("hero slogan matches content spec",
               slogan == "Strong code. Quick wit. 10,800 li per somersault.", f"got={slogan!r}"))
    report.section("V5 content hooks/counts", v5)

    # ------------------------------------------------------------------ V6
    v6: list[tuple[str, bool, str]] = []
    CORE_BYTES = sum((ROOT / name).stat().st_size for name in CORE_FILES)
    v6.append(("core four files total <= 307,200 bytes (300 KiB)",
               CORE_BYTES <= BUDGET_BYTES, f"total={CORE_BYTES} bytes"))
    js = texts["app.js"]
    banned_js = ["fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket", "EventSource",
                 "localStorage", "sessionStorage", "document.cookie", "indexedDB"]
    js_hits = [b for b in banned_js if b in js]
    v6.append(("app.js has no network/storage APIs", not js_hits, f"found={js_hits}"))
    css = texts["style.css"]
    v6.append(("style.css has no @import or url() resources",
               "@import" not in css and "url(" not in css))
    v6.append(("style.css defines prefers-reduced-motion + forced-colors + focus-visible + 44px targets",
               all(token in css for token in ["prefers-reduced-motion", "forced-colors",
                                              ":focus-visible", "44px"])))
    report.section("V6 budget/assets/static accessibility", v6)

    # ------------------------------------------------------------------ V7
    v7: list[tuple[str, bool, str]] = []
    title_node = next((n for n in nodes if n.tag == "title"), None)
    title_text = title_node.norm_text() if title_node else ""
    v7.append(("title is English and names Blue Monkey / Programmer Wukong",
               title_text == "Blue Monkey — Programmer Wukong | Gorilla Programmer", f"got={title_text!r}"))

    def meta_content(*, name: str | None = None, prop: str | None = None) -> str | None:
        for n in nodes:
            if n.tag != "meta":
                continue
            if name is not None and n.attrs.get("name") == name:
                return n.attrs.get("content")
            if prop is not None and n.attrs.get("property") == prop:
                return n.attrs.get("content")
        return None

    desc = meta_content(name="description") or ""
    desc_len = len(desc)
    v7.append(("meta description present and <=160 chars", 0 < desc_len <= 160, f"len={desc_len}"))
    v7.append(("og:type=website", meta_content(prop="og:type") == "website"))
    v7.append(("og:url=self URL", meta_content(prop="og:url") == "https://bluewukong.github.io/"))
    v7.append(("og:site_name present", meta_content(prop="og:site_name") == "Blue Monkey — Programmer Wukong"))
    v7.append(("og:title matches title", meta_content(prop="og:title") == title_text))
    v7.append(("og:description matches description", meta_content(prop="og:description") == desc))
    v7.append(("twitter:card=summary", meta_content(name="twitter:card") == "summary"))
    v7.append(("twitter:title matches title", meta_content(name="twitter:title") == title_text))
    v7.append(("twitter:description matches description", meta_content(name="twitter:description") == desc))
    v7.append(("no og:image (documented D-07)", meta_content(prop="og:image") is None))
    v7.append(("theme-color is #0a0a0a", meta_content(name="theme-color") == "#0a0a0a"))
    icon_ok = any(n.tag == "link" and n.attrs.get("rel") == "icon"
                  and n.attrs.get("href") == "favicon.svg"
                  and n.attrs.get("type") == "image/svg+xml" for n in nodes)
    v7.append(("favicon link is favicon.svg image/svg+xml", icon_ok))
    v7.append(("canonical link present", canonical_ok))
    report.section("V7 metadata", v7)

    # ------------------------------------------------------------------ V8
    v8: list[tuple[str, bool, str]] = []
    cloud = next((n for n in nodes if n.attrs.get("id") == "cloud-egg"), None)
    cloud_ok = cloud is not None and cloud.tag == "a" and cloud.attrs.get("href") == "#home"
    v8.append(("cloud trigger is <a href=\"#home\">", cloud_ok))
    label = cloud.attrs.get("aria-label", "") if cloud else ""
    v8.append(("cloud aria-label names cloud/back to top/easter egg",
               all(k in label for k in ["Somersault Cloud", "back to top", "easter egg"]), f"got={label!r}"))
    cloud_text = cloud.norm_text() if cloud else ""
    v8.append(("cloud visible text is Somersault Cloud ↑", cloud_text == "Somersault Cloud ↑", f"got={cloud_text!r}"))
    count_node = next((n for n in nodes if n.attrs.get("id") == "cloud-count"), None)
    v8.append(("cloud counter starts at 0", count_node is not None and count_node.norm_text() == "0"))
    quip = next((n for n in nodes if n.attrs.get("id") == "cloud-quip"), None)
    v8.append(("cloud live region is empty p with role=status aria-live=polite",
               quip is not None and quip.tag == "p" and quip.attrs.get("role") == "status"
               and quip.attrs.get("aria-live") == "polite" and quip.text().strip() == ""))
    footer = next((n for n in nodes if n.attrs.get("id") == "footer"), None)
    v8.append(("footer contains cloud egg and copyright",
               footer is not None and cloud is not None
               and cloud in list(footer.iter_nodes())
               and "Blue Monkey / Programmer Wukong" in footer.text()))
    v8.append(("Somersaults: label present", "Somersaults:" in (footer.text() if footer else "")))
    quip_strings = [
        "10,800 li in one leap!",
        "Five somersaults! The clouds are starting to recognize you.",
        "Ten leaps! You have officially traveled farther than this page.",
        "Seventy-two somersaults! The sky called — it needs a break.",
        "Up, up, and back to the top!",
        "Another leap across the clouds!",
        "The wind says hello.",
        "Clouds: slightly ruffled.",
    ]
    missing_quips = [q for q in quip_strings if q not in js]
    v8.append(("app.js contains all pickQuip texts", not missing_quips, f"missing={missing_quips}"))
    v8.append(("app.js respects prefers-reduced-motion", "prefers-reduced-motion" in js))
    report.section("V8 cloud egg initial state", v8)

    return report.print()


if __name__ == "__main__":
    raise SystemExit(main())
