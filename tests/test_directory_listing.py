"""Guards the Claude directory listing: plugin.json must name an icon that is a
real PNG inside the plugin folder, its links must be https, and no local
sidecar files (.vision.txt, .ocr.txt, .sha256, .bak, .DS_Store) may sit in it.
Run: python3 tests/test_directory_listing.py   (exit 1 on any failure)."""
import json, pathlib, re, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "directory-plugin"

# The directory refuses a new version whose name, displayName or author differ
# from the live listing ("A name or listing text that can't be accepted
# automatically", 2026-12-21). Change these only together with the listing.
LOCKED = {"name": "pdf-form-proof", "displayName": "PDF Form Proof",
          "author": {"name": "Compass Outlaw", "url": "https://compass-outlaw.org"}}

# The README is the listing's long text. 0.2.3-0.2.5 added a promotional
# paragraph and the directory refused them. Its bytes are pinned to the text
# the live listing carries; change it only with a reviewed listing update.
README_SHA256 = "29d7f1bdfc07aa893e62d732fb1c5d2633de6fe963c9d0a96efada6280c7ff57"

FLAGGED = (
    ("web address", r"https?:|www\.|[\w-]+@[\w-]+|\b[\w-]+\.(?:com|org|net|io|dev|ai|app|top|edu|gov)\b"),
    ("link", r"\]\(|<a\s|<https?"),
    ("code block", r"^\s*(?:```|~~~)"),
    ("command", r"\b(?:curl|wget|npx?|npm|uvx|brew|sudo|bash|download|pip3? install)\b"),
    ("variable", r"\$\{?[A-Z_a-z]"),
    ("character code", r"&#?\w+;"),
    ("agent or hook name", r"CLAUDE\.md|AGENTS\.md|SessionStart|PreToolUse|--allowedTools"),
)

def check():
    errs = []
    import hashlib
    rh = hashlib.sha256((ROOT / "README.md").read_bytes()).hexdigest()
    if rh != README_SHA256:
        errs.append("README.md differs from the live listing text (pinned sha256)")
    man = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    for k, v in LOCKED.items():
        if man.get(k) != v:
            errs.append(f"{k} differs from the live listing (directory refuses it): {man.get(k)!r}")
    icon = man.get("icon")
    if not icon:
        errs.append("plugin.json has no icon field; the directory shows a blank page icon")
    else:
        p = (ROOT / icon).resolve()
        if p.parent != (ROOT / ".claude-plugin").resolve() or p.name not in ("icon.png", "icon.jpg"):
            errs.append(f"icon must be .claude-plugin/icon.png (directory rule): {icon}")
        elif ROOT.resolve() not in p.parents:
            errs.append(f"icon path leaves the plugin folder: {icon}")
        elif not p.is_file():
            errs.append(f"icon file missing: {icon}")
        else:
            b = p.read_bytes()
            if b[:8] != b"\x89PNG\r\n\x1a\n":
                errs.append(f"icon is not a PNG: {icon}")
            else:
                w, h = struct.unpack(">II", b[16:24])
                if w != h or w < 256:
                    errs.append(f"icon should be square, 256 px or more: {w}x{h}")
    bad = [f for f in ROOT.rglob("*") if f.is_file() and (f.name.endswith((".vision.txt", ".ocr.txt", ".sha256", ".bak")) or f.name in (".DS_Store", "Thumbs.db") or ".bak-" in f.name)]
    for f in bad:
        errs.append(f"local sidecar file inside the plugin folder: {f.relative_to(ROOT)}")
    # 0.2.7 was refused 2026-12-22: "Text changed in a plugin with commands",
    # SKILL.md (download, web address, or link). A sample email address was
    # read as a web address. The directory matches words, so this does too.
    for f in sorted((ROOT / "skills").rglob("*.md")):
        for n, line in enumerate(f.read_text().splitlines(), 1):
            for what, pat in FLAGGED:
                m = re.search(pat, line, re.I)
                if m:
                    errs.append(f"{f.name}:{n} {what} the directory refuses: {m.group(0)!r}")
    for k in ("homepage", "privacyPolicyUrl"):
        v = man.get(k, "")
        if v and not v.startswith("https://"):
            errs.append(f"{k} must be https: {v}")
    return errs

def test_directory_listing():
    assert check() == []

if __name__ == "__main__":
    e = check()
    for x in e: print("FAIL", x)
    print("PASS" if not e else f"{len(e)} failure(s)")
    sys.exit(1 if e else 0)
