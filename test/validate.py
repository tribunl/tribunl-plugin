#!/usr/bin/env python3
"""Mock validation for the Tribunl plugin bundle. Offline, no spend."""
import json, pathlib, re, struct, sys
root = pathlib.Path(__file__).resolve().parent.parent
fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" {detail}" if detail else ""))
    if not ok: fails.append(name)

manifests = [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".cursor-plugin/plugin.json", ".cursor-plugin/marketplace.json",
             "plugin.json", "mcp.json", ".mcp.json", "gemini-extension.json"]
parsed = {}
for m in manifests:
    try:
        parsed[m] = json.loads((root / m).read_text()); check(f"json {m}", True)
    except Exception as e:
        check(f"json {m}", False, str(e))

for m in [".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "plugin.json"]:
    d = parsed.get(m, {})
    check(f"{m} fields", d.get("name") == "tribunl" and d.get("version") == "0.1.0"
          and d.get("license") == "Apache-2.0" and bool(d.get("description")))
check("mcp url", parsed["mcp.json"]["mcpServers"]["tribunl"]["url"] == "https://a2a.thetribunl.com/mcp")
check("gemini url", parsed["gemini-extension.json"]["mcpServers"]["tribunl"]["httpUrl"] == "https://a2a.thetribunl.com/mcp")

tools = ["precedent_search", "reputation", "verify_verdict", "status", "verify", "list_rubrics", "evaluate"]
skills = ["pay-on-complete", "verify-before-merge", "precedent-check"]
all_text = ""
for s in skills:
    t = (root / "skills" / s / "SKILL.md").read_text(); all_text += t
    fm = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", t)
    check(f"skill {s} frontmatter", bool(fm) and fm.group(1) == s and len(fm.group(2)) > 40)
for tool in tools:
    check(f"tool named {tool}", tool in all_text or tool in (root / "README.md").read_text())

readme = (root / "README.md").read_text(); all_text += readme + (root / "llms-install.md").read_text()
check("readme 40+ words", len(readme.split()) >= 40, f"({len(readme.split())} words)")
banned = ["insurance", "guarantee", "custody", "risk-free", "we hold your funds"]
for b in banned:
    check(f"banned absent: {b}", b not in all_text.lower())
check("no em dash", "\u2014" not in all_text)
secret = re.compile(r"(sk_live|sk_test|ghp_|github_pat_|npm_|pypi-|-----BEGIN|api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9])", re.I)
check("no secrets", not secret.search(all_text))
check("license apache", "Apache License" in (root / "LICENSE").read_text() and "Version 2.0" in (root / "LICENSE").read_text())

logo = (root / "assets/logo.png").read_bytes()
w, h = struct.unpack(">II", logo[16:24])
check("logo 400x400 png", logo[:8] == b"\x89PNG\r\n\x1a\n" and (w, h) == (400, 400), f"({w}x{h})")

print(f"\n{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
