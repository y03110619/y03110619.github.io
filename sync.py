#!/usr/bin/env python3
"""从官方 GitHub 发布页的 SPEED_LINES 同步线路清单，生成精确的 publish.js。

输出给旧界面 HGhubX（HGuoX 内核）使用：
  `urls` 直接列出完整主机（例如 dvel8i.cauwveawp.cc/），内核解析时
  三级域名不会再和 subdomains 交叉拼装，因此候选就是官方当前 5 条线路，
  不会再出现 thu.cauwveawp.cc 这类不存在的组合把探测预算耗光。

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
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_FILES = ["publish.js", "ppublish.js", os.path.join("p", "publish.js")]


def fetch(url, timeout=15):
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0", "Cache-Control": "no-cache"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def parse_speed_lines(js):
    m = re.search(r"(?:const|let|var)\s+SPEED_LINES\s*=\s*\[(.*?)\];", js, re.S)
    if not m:
        raise ValueError("SPEED_LINES not found")
    hosts = []
    for u in re.findall(r"\burl:\s*['\"]([^'\"]+)['\"]", m.group(1)):
        u = u.strip().rstrip("/")
        if not u.startswith("https://"):
            continue
        host = u[8:].split("/")[0].lower()
        if not re.fullmatch(r"[a-z0-9.-]+", host) or "." not in host:
            continue
        if host not in hosts:
            hosts.append(host)
    return hosts


def render(hosts):
    def arr(items, indent="    "):
        return ",\n".join(indent + "'" + i + "'" for i in items)

    # 仅列首个标签，供页面说明/旧解析器参考；urls 是完整主机，内核不会再交叉拼装
    subs = []
    for h in hosts:
        s = h.split(".", 1)[0]
        if s not in subs:
            subs.append(s)
    urls = [h + "/" for h in hosts]
    full = ["https://" + h + "/" for h in hosts]
    body = (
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
        "/* 完整主机列表：内核按原样使用，不再做 subdomains x urls 交叉拼装 */\n"
        "var urls = [\n" + arr(urls) + "\n];\n"
        "var JumpPage = \"\";\n"
        "var newestUrls = [\n" + arr(full) + "\n];\n"
        "var otherUrls = [\n"
        "    'https://y03110619.github.io/',\n"
        "    'https://huangguotv.github.io/',\n"
        "];\n"
        "var highSpeedUrls = [\n" + arr(full) + "\n];\n"
        "var foreverUrls = [\n"
        "    'https://y03110619.github.io/',\n"
        "    'https://huangguotv.github.io/',\n"
        "];\n"
        "var notices = [\n"
        "    '* 本页由官方 GitHub 发布页 SPEED_LINES 自动同步，精确输出当前线路。',\n"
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
        "    mainElem.appendChild(createFieldElem({title: '最新线路', items: newestUrls}));\n"
        "    mainElem.appendChild(createFieldElem({title: '发布页与官方入口', items: otherUrls}));\n"
        "    mainElem.appendChild(createFieldElem({title: '发送邮件获得最新地址', items: emails, plainText: true}));\n"
        "    mainElem.appendChild(createFieldElem({title: '注意事项', items: notices, plainText: true, classStr: 'desc'}));\n"
        "};\n"
    )
    return body


def main():
    hosts = []
    err = None
    for src in SOURCES:
        try:
            hosts = parse_speed_lines(fetch(src))
            if hosts:
                break
        except Exception as e:  # noqa: BLE001
            err = e
    if not hosts:
        print("sync failed, keeping existing publish.js:", err, file=sys.stderr)
        sys.exit(1)
    body = render(hosts)
    for rel in OUT_FILES:
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(body)
    print("synced hosts:", ", ".join(hosts))


if __name__ == "__main__":
    main()
