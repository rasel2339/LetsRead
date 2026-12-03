#!/usr/bin/env python3
"""Build Let's Read! from this repository.

  python3 tools/build.py              build dist/web/index.html and dist/LetsRead.apk
  python3 tools/build.py --release    also raise the version, copy the APK to the repo root
                                      and update version.json (then commit and push)
Needs Java (for apktool and the signer). The two tools are downloaded into tools/bin on first use.
"""
import base64, json, os, re, subprocess, sys, urllib.request, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DIST = P("dist"); BIN = P("tools", "bin")
TOOLS = {"apktool.jar": "https://github.com/iBotPeaches/Apktool/releases/download/v2.9.3/apktool_2.9.3.jar",
         "uber-apk-signer.jar": "https://github.com/patrickfav/uber-apk-signer/releases/download/v1.3.0/uber-apk-signer-1.3.0.jar"}
FONTS = {"Andika": "andika", "Atkinson": "atkinson-hyperlegible", "Lexend": "lexend", "OpenDyslexic": "opendyslexic", "ComicNeue": "comic-neue"}

def read(*a): return open(P(*a), encoding="utf-8").read()
def b64(path): return base64.b64encode(open(path, "rb").read()).decode()

def build_html():
    h = read("app", "index.html")
    css = ""
    for name, f in FONTS.items():
        for w in (400, 700):
            css += f"@font-face{{font-family:'{name}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(P('fonts', f'{f}-latin-{w}-normal.woff2'))}) format('woff2')}}\n"
    css += f"@font-face{{font-family:'Inter';font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,{b64(P('fonts','inter-latin-wght-normal.woff2'))}) format('woff2')}}\n"
    for k, v in {"/*STORIES*/{}": read("content", "stories.json"), "/*SCHOOL*/[]": read("content", "school.json"),
                 "/*CLIPS*/{}": read("content", "core_k.json"), "/*DATA*/{}": read("content", "data.json"), "/*FONTS*/": css}.items():
        assert h.count(k) == 1, k
        h = h.replace(k, v)
    return h

def tool(name):
    os.makedirs(BIN, exist_ok=True); path = os.path.join(BIN, name)
    if not os.path.exists(path):
        print("downloading", name); urllib.request.urlretrieve(TOOLS[name], path)
    return path

def build_apk(html, ver, code):
    proj = os.path.join(DIST, "android")
    if os.path.exists(proj): shutil.rmtree(proj)
    shutil.copytree(P("android"), proj)
    www = os.path.join(proj, "assets", "www"); os.makedirs(os.path.join(www, "audio"), exist_ok=True)
    open(os.path.join(www, "index.html"), "w", encoding="utf-8").write(html.replace("/*APPVER*/", ver).replace("/*APPCODE*/", str(code)))
    for f in sorted(os.listdir(P("app", "audio"))):
        name = f[:-5]; key = name[5:] if name.startswith("level") else name
        open(os.path.join(www, "audio", name + ".js"), "w").write(
            'window.__AUD=window.__AUD||{};window.__AUD["%s"]=%s;' % (key, read("app", "audio", f)))
    y = open(os.path.join(proj, "apktool.yml")).read()
    y = re.sub(r"versionCode: \S+", f"versionCode: {code}", y); y = re.sub(r"versionName: \S+", f"versionName: {ver}", y)
    open(os.path.join(proj, "apktool.yml"), "w").write(y)
    raw = os.path.join(DIST, "unsigned.apk"); signed = os.path.join(DIST, "signed")
    subprocess.run(["java", "-jar", tool("apktool.jar"), "b", proj, "-o", raw], check=True)
    if os.path.exists(signed): shutil.rmtree(signed)
    out = subprocess.run(["java", "-jar", tool("uber-apk-signer.jar"), "-a", raw, "-o", signed], check=True, capture_output=True, text=True).stdout
    assert "1e08a903aef9c3a721510b64ec764d01d3d094eb954161b62544ea8f187b5953" in out, "signed with a different key: phones could not update"
    apk = os.path.join(DIST, "LetsRead.apk")
    shutil.copy([os.path.join(signed, f) for f in os.listdir(signed) if f.endswith(".apk")][0], apk)
    return apk

if __name__ == "__main__":
    release = "--release" in sys.argv
    v = json.load(open(P("version.json")))
    if release:
        major, minor = v["version"].split("."); v["version"] = f"{major}.{int(minor)+1}"; v["code"] += 1
        notes = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--notes=")), v.get("notes", ""))
        v["notes"] = notes
    os.makedirs(os.path.join(DIST, "web"), exist_ok=True)
    html = build_html()
    open(os.path.join(DIST, "web", "index.html"), "w", encoding="utf-8").write(html)
    open(os.path.join(DIST, "app.js"), "w").write(re.findall(r"<script>(.*)</script>", html, re.S)[0])
    if "--html-only" in sys.argv: print("built dist/web/index.html"); sys.exit(0)
    apk = build_apk(html, v["version"], v["code"])
    print("built", apk, os.path.getsize(apk) // 1024, "KB", "version", v["version"], v["code"])
    if release:
        shutil.copy(apk, P("LetsRead.apk"))
        json.dump(v, open(P("version.json"), "w")); open(P("version.json"), "a").write("\n")
        print("release ready: commit and push LetsRead.apk and version.json")
