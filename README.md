# Icy 的博客（blog.okay-go.com）

用 Quartz 5 从 Obsidian 知识库精选发布的个人博客，托管在 Cloudflare Pages。

## 发布流程

1. 在 Obsidian 知识库里给想公开的文章加 frontmatter：`publish: true`
2. 在本机（Muse 环境）运行 `python3 sync-content.py`，白名单文章会同步进 `content/`
3. 推送本仓库，Cloudflare Pages 自动构建上线

## 本地构建

```bash
npm i
npx quartz build --serve   # 预览 http://localhost:8080
```

注：`quartz/static/icon.png` 与 `og-image.png` 暂缺（favicon / og-image 插件已在配置中禁用），后续补图后可重新启用。
