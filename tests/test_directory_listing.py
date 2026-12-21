"""Guards the Claude directory listing: plugin.json must name an icon that is a
real PNG inside the plugin folder, its links must be https, and no local
sidecar files (.vision.txt, .ocr.txt, .sha256, .bak, .DS_Store) may sit in it.
Run: python3 tests/test_directory_listing.py   (exit 1 on any failure)."""
import json, pathlib, struct, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "directory-plugin"

def check():
    errs = []
    man = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    icon = man.get("icon")
    if not icon:
        errs.append("plugin.json has no icon field; the directory shows a blank page icon")
    else:
        p = (ROOT / icon).resolve()
        if ROOT.resolve() not in p.parents:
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
