#!/usr/bin/env python3
"""从官方 GitHub 发布页 SPEED_LINES 同步镜像清单，生成 HGhubX 2.2.8 原生 publish.js。

App 的镜像解析规则为 https://<subdomains[i]>.<urls[j]>，因此这里把官方
SPEED_LINES 中的完整域名拆成子域与根域，再按官方 publish.js 原生格式写出。
拉取失败时保留上一次成功生成的清单，绝不把线路清空。
"""
import os
import re
import sys
import urllib.request

SOURCES = [
    "https://huangguotv.github.io/publish.js",
    "https://cdn.jsdelivr.net/gh/huangguotv/huangguotv.github.io@main/publish.js",
]
BASE_SUBS = ["thu", "pku", "fdu", "hit"]
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_FILES = ["publish.js", "ppublish.js", os.path.join("p", "publish.js")]


def fetch(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def parse_speed_lines(js):
    m = re.search(r"const\s+SPEED_LINES\s*=\s*\[(.*?)\];", js, re.S)
    if not m:
        raise ValueError("SPEED_LINES not found")
    hosts = []
    for u in re.findall(r"\burl:\s*['\"]([^'\"]+)['\"]", m.group(1)):
        u = u.strip().rstrip("/")
        if not u.startswith("https://"):
            continue
        host = u[8:].split("/")[0].lower()
        if not re.fullmatch(r"[a-z0-9.-]+", host):
            continue
        if host not in hosts:
            hosts.append(host)
    return hosts


def split_hosts(hosts):
    subs, roots, direct = [], [], []
    for h in hosts:
        parts = h.split(".")
        if len(parts) >= 3 and parts[-1] == "net" and parts[-2] == "cloudfront":
            direct.append("https://" + h + "/")
            continue
        if len(parts) >= 3:
            sub = ".".join(parts[:-2])
            root = ".".join(parts[-2:])
            if sub and sub not in subs:
                subs.append(sub)
            if root and root not in roots:
                roots.append(root)
        elif len(parts) == 2:
            if h not in roots:
                roots.append(h)
    return subs, roots, direct


def render(subs, roots, direct):
    def arr(items, indent="    "):
        return ",\n".join(indent + "'" + i + "'" for i in items)

    block = (
        "/* Auto-synced from https://huangguotv.github.io/publish.js (SPEED_LINES) */\n"
        "var subdomains = [\n" + arr(subs) + "\n];\n"
        "function getRandomSubdomain(availableSubdomains) {\n"
        "    var index = Math.floor(Math.random() * availableSubdomains.length);\n"
        "    return availableSubdomains.splice(index, 1)[0];\n"
        "}\n"
        "function getRandomString() {\n"
        "    var result = '';\n"
        "    var characters = 'abcdefghijklmnopqrstuvwxyz';\n"
        "    for (var i = 0; i < 3; i++) result += characters.charAt(Math.floor(Math.random() * characters.length));\n"
        "    return result;\n"
        "}\n"
        "var emails = [\n    'huangguoaiai@gmail.com'\n];\n"
        "var urls = [\n" + arr([r + "/" for r in roots]) + "\n];\n"
        "var JumpPage = \"\";\n"
        "var newestUrls = [];\n"
        "var availableSubdomains = subdomains.slice();\n"
        "for (var i = 0; i < urls.length * 3; i++) {\n"
        "    newestUrls.push('https://' + getRandomSubdomain(availableSubdomains) + '.' + urls[i % urls.length]);\n"
        "}\n"
        "var otherUrls = [\n"
        "    'https://y03110619.github.io/',\n"
        "    'https://huangguotv.github.io/',\n"
        "];\n"
        "var highSpeedUrls = [\n" + arr(direct) + "\n];\n"
        "var foreverUrls = [\n"
        "    'https://y03110619.github.io/',\n"
        "    'https://huangguotv.github.io/',\n"
        "];\n"
        "var notices = [\n"
        "    '* 本页由官方 GitHub 发布页 SPEED_LINES 自动同步，请勿修改。',\n"
        "    '* 线路不可用时请等待 30 分钟自动更新，或打开官方发布页核对。',\n"
        "];\n"
        "function createFieldElem(option) {\n"
        "    var fieldElem = document.createElement('div');\n"
        "    fieldElem.setAttribute('class', ['field', option.classStr].join(' '));\n"
        "    var titleElem = document.createElement('h4');\n"
        "    titleElem.setAttribute('class', 'title');\n"
        "    titleElem.innerHTML = option.title;\n"
        "    fieldElem.appendChild(titleElem);\n"
        "    var ulElem = document.createElement('ul');\n"
        "    var items = option.items || [];\n"
        "    var htmlStr = '';\n"
        "    for (var i = 0; i < items.length; i++) {\n"
        "        htmlStr += option.plainText ? '<li>' + items[i] + '</li>' :\n"
        "            '<li><a href=\"' + items[i] + '\" target=\"_blank\">' + items[i] + '</a></li>';\n"
        "    }\n"
        "    ulElem.innerHTML = htmlStr;\n"
        "    fieldElem.appendChild(ulElem);\n"
        "    return fieldElem;\n"
        "}\n"
        "window.onload = function () {\n"
        "    var mainElem = document.getElementById('main');\n"
        "    if (!mainElem) return;\n"
        "    mainElem.appendChild(createFieldElem({title: '最新地址', items: newestUrls}));\n"
        "    if (highSpeedUrls.length) mainElem.appendChild(createFieldElem({title: '永久高速线路', items: highSpeedUrls, classStr: 'high-speed'}));\n"
        "    mainElem.appendChild(createFieldElem({title: '发布页与官方入口', items: otherUrls}));\n"
        "    mainElem.appendChild(createFieldElem({title: '发送邮件获得最新地址', items: emails, plainText: true}));\n"
        "    mainElem.appendChild(createFieldElem({title: '注意事项', items: notices, plainText: true, classStr: 'desc'}));\n"
        "};\n"
    )
    return block


def main():
    hosts = []
    err = None
    for src in SOURCES:
        try:
            hosts = parse_speed_lines(fetch(src))
            if hosts:
                break
        except Exception as e:
            err = e
    if not hosts:
        print("sync failed, keeping existing publish.js:", err, file=sys.stderr)
        sys.exit(1)
    subs, roots, direct = split_hosts(hosts)
    if not roots:
        print("no valid roots parsed from:", hosts, file=sys.stderr)
        sys.exit(2)
    subs = subs + [s for s in BASE_SUBS if s not in subs]
    body = render(subs, roots, direct)
    for rel in OUT_FILES:
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(body)
    print("synced hosts:", ", ".join(hosts))
    print("subdomains:", ", ".join(subs), "| roots:", ", ".join(roots))


if __name__ == "__main__":
    main()
