#!/usr/bin/env python3
"""把 Obsidian 知识库中标记了 publish: true 的笔记同步到博客 content/。

白名单制：只有 frontmatter 含 `publish: true` 的 .md 才会被复制，
其余笔记一律不进博客仓库。被引用到的图片附件会一并复制。
用法: python3 sync-content.py [vault路径]  默认 ~/workspace/knowledge
"""
import os, re, shutil, sys

VAULT = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/workspace/knowledge")
BLOG = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(BLOG, "content")
SKIP_DIRS = {".obsidian", ".git", "templates", ".trash", ".attachments", ".claudian", ".agents", ".antigravitycli"}
IMG_EXT = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".mp4")

def frontmatter(text):
    if not text.startswith("---"):
        return ""
    end = text.find("\n---", 3)
    return text[3:end] if end != -1 else ""

def is_published(fm):
    return re.search(r"^publish:\s*true\s*$", fm, re.M) is not None

# 索引全库附件（按文件名查）
attachments = {}
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for f in files:
        if f.lower().endswith(IMG_EXT):
            attachments.setdefault(f, os.path.join(root, f))

copied, notes = [], []
for root, dirs, files in os.walk(VAULT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
    for f in files:
        if not f.endswith(".md"):
            continue
        src = os.path.join(root, f)
        text = open(src, encoding="utf-8", errors="ignore").read()
        if not is_published(frontmatter(text)):
            continue
        rel = os.path.relpath(src, VAULT)
        dst = os.path.join(CONTENT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        notes.append(rel)
        # 复制正文引用的图片
        for img in re.findall(r"!\[\[([^\]|]+)|\!\[[^\]]*\]\(([^)]+)\)", text):
            name = os.path.basename((img[0] or img[1]).strip())
            if name in attachments:
                adst = os.path.join(CONTENT, "attachments", name)
                os.makedirs(os.path.dirname(adst), exist_ok=True)
                shutil.copy2(attachments[name], adst)
                copied.append(name)

print(f"已同步 {len(notes)} 篇笔记, {len(set(copied))} 个附件")
for n in notes:
    print(" -", n)
