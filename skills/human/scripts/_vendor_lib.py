"""AI-tool names and AI-disclosure markers for HumanTouch (read-only).

Stdlib only, fully local, never touches the network, never modifies anything.

ATTRIBUTION. The lists of AI tool names (strict and loose tiers) and of
AI-disclosure byte markers in this file are adapted from "Watermarks Remover" by
Guillaume Meyer and contributors, https://github.com/guillaumemeyer/watermarks-remover,
as carried and extended in its fork "claude-watermark-remover" by haidrrrry and
contributors, https://github.com/haidrrrry/claude-watermark-remover
(file service/scripts/image_meta.py in both). Both are distributed under the MIT
licence; the notices are in THIRD_PARTY_NOTICES.md.
Adaptation done for HumanTouch: detection only; names are matched with word
boundaries and only inside software and generator fields (never inside author,
creator-name or free text), so a person called "Claude" or "Leonardo Aimar" is not
reported; every result is a claim made by the file, not proof of AI authorship.
Everything else is original HumanTouch code.
"""
from __future__ import annotations

import html
import re

# Names distinctive enough to match inside a software or generator field.
STRICT = (
    r"chatgpt", r"openai", r"claude", r"anthropic", r"gemini", r"synthid", r"copilot", r"midjourney",
    r"dall.?e", r"stable.?diffusion", r"stability.?ai", r"adobe.?firefly", r"runwayml", r"ideogram",
    r"leonardo.?ai", r"deepseek", r"novelai", r"invokeai", r"comfyui", r"automatic1111", r"dreamstudio",
    r"nightcafe", r"craiyon", r"elevenlabs", r"notion.?ai", r"writesonic", r"quillbot", r"jasper.?ai",
    r"perplexity.?ai",
)
# Real AI tools whose names are also common words ("cursor" in CSS, "flux" in physics).
# They match only inside a generator declaration: an HTML generator meta tag or a frontmatter key.
LOOSE = (
    r"cursor", r"windsurf", r"codeium", r"tabnine", r"replit", r"devin", r"cline", r"aider", r"grok",
    r"perplexity", r"llama", r"mistral", r"qwen", r"sora", r"veo", r"imagen", r"firefly", r"flux",
    r"jasper", r"gpt",
)
_B = r"(?<![A-Za-z0-9])(?:%s)(?![A-Za-z0-9])"
STRICT_RE = re.compile(_B % "|".join(STRICT), re.IGNORECASE)
LOOSE_RE = re.compile(_B % "|".join(STRICT + LOOSE), re.IGNORECASE)

# IPTC DigitalSourceType values found in XMP. Case-sensitive byte search.
DISCLOSURE_BYTES = (
    b"compositeWithTrainedAlgorithmicMedia", b"trainedAlgorithmicMedia", b"compositeSynthetic",
)
SCAN_LIMIT = 8 * 1024 * 1024

FRONTMATTER_KEYS = ("generator", "generated_by", "generated-by", "created_with", "created-with", "creator_tool",
                    "model", "tool", "producer", "ai_tool", "ai-tool")
LOOSE_KEYS = ("generator", "generated_by", "generated-by", "created_with", "created-with", "creator_tool",
              "ai_tool", "ai-tool")
_FM = re.compile(r"\A---[ \t]*\r?\n(.*?)\r?\n(?:---|\.\.\.)[ \t]*(?:\r?\n|\Z)", re.DOTALL)
_FM_LINE = re.compile(r"^([A-Za-z_][\w-]*)[ \t]*:[ \t]*(.+?)[ \t]*$", re.MULTILINE)
_META_TAG = re.compile(r"""<meta\b(?:[^>"']|"[^"]*"|'[^']*')*>""", re.IGNORECASE)
_ATTR = re.compile(r"""([\w:.-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))""")
_FOOTER = re.compile(r"^[\s>*_~#-]*(?:generated|created|written|made|exported|produced)\s+(?:by|with|using|from)\s+"
                     r"(?:\w+\s+){0,2}?(%s)\b[^\n]{0,40}$" % "|".join(STRICT), re.IGNORECASE | re.MULTILINE)
_COMMENT = re.compile(r"<!--(.*?)-->", re.DOTALL)


def marker(kind, where, value, note):
    return {"kind": kind, "where": where, "value": str(value)[:160], "note": note}


def _vendor_marker(where, value, loose):
    m = (LOOSE_RE if loose else STRICT_RE).search(value)
    if not m:
        return None
    return marker("ai-tool-name", where, value, f"names '{m.group(0)}'; this is what the software wrote, not proof of AI authorship")


def scan_items(items):
    """Markers from inspector items: only software and generator fields are read."""
    out = []
    for it in items:
        if it.get("kind") != "software":
            continue
        loose = it["source"] == "HTML meta" and it["key"].lower() == "generator"
        mk = _vendor_marker(f"{it['source']} / {it['key']}", it["value"], loose)
        if mk:
            out.append(mk)
    return out


def scan_bytes(data):
    """AI-disclosure labels (IPTC DigitalSourceType values) found as plain bytes. Heuristic."""
    head = data[:SCAN_LIMIT]
    return [marker("ai-disclosure", "byte search", t.decode(), "an AI label kept in the file's XMP; "
                   "the file claims AI creation or editing") for t in DISCLOSURE_BYTES if t in head
            and not (t == b"trainedAlgorithmicMedia" and b"compositeWithTrainedAlgorithmicMedia" in head)]


def scan_text(text):
    """Markers from text: HTML generator meta tags, frontmatter keys, own-line export footers, HTML comments."""
    out = []
    if text[:1] == chr(0xFEFF):
        text = text[1:]
    for tag in _META_TAG.findall(text):
        attrs = {n.lower(): html.unescape(a or b or c) for n, a, b, c in _ATTR.findall(tag)}
        if attrs.get("name", "").lower() == "generator" and attrs.get("content"):
            mk = _vendor_marker("HTML meta / generator", attrs["content"], True)
            if mk:
                out.append(mk)
    fm = _FM.match(text)
    if fm:
        for key, val in _FM_LINE.findall(fm.group(1)):
            k = key.lower()
            if k in FRONTMATTER_KEYS:
                mk = _vendor_marker(f"frontmatter / {key}", val.strip("\"' "), k in LOOSE_KEYS)
                if mk:
                    out.append(mk)
    for body in _COMMENT.findall(text):
        m = _FOOTER.search(body.strip())
        if m:
            out.append(marker("ai-tool-name", "HTML comment", body.strip(), f"names '{m.group(1)}'; a claim made in the file, not proof"))
    for m in _FOOTER.finditer(_COMMENT.sub("", text)):
        out.append(marker("ai-tool-name", "own-line footer", m.group(0).strip(), f"names '{m.group(1)}'; a claim made in the file, not proof"))
    return merge(out)


def merge(*lists):
    seen, out = set(), []
    for lst in lists:
        for mk in lst:
            key = (mk["kind"], mk["value"].lower())
            if key not in seen:
                seen.add(key)
                out.append(mk)
    return out


def format_markers(markers):
    if not markers:
        return []
    lines = ["AI-related markers found (each is a claim made inside the file, not proof of AI authorship):"]
    for mk in markers:
        lines.append(f"  - [{mk['kind']}] {mk['where']}: {mk['value']} ({mk['note']})")
    return lines
