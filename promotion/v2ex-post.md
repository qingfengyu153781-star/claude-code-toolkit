# V2EX 发帖文案 — 分享创造节点

---

## 标题

**Claude Code Toolkit：让 Claude Code 省 50% Token 的实战规则集（开源）**

---

## 正文

用 Claude Code 快 200 小时了，发现 Agent 总是重复犯一样的效率错误：

- 明明系统缓存里有的文件，换个话题又读一遍
- 批量改 10 个文件，一个一个来，改了 10 轮
- 生成图片 prompt 少写负向词，反复迭代 3-5 次
- ML 训练脚本报错，每次只修一个 bug，重启了 8 次才跑通
- 断点续传凭记忆汇报进度，数字全说错

后来我把这些坑总结成了 6 条规则，写进 CLAUDE.md，Agent 自动按规则执行。

**效果对比：**

| 场景 | 之前 | 之后 |
|------|------|------|
| 批量编辑 10 个文件 | 12-15 轮 | 2-3 轮 |
| ML 训练启动 | 8 次重启 | 1 次 |
| 图片 prompt 生成 | 3-5 次迭代 | 1-2 次 | 
| 会话断点续传 | 重新调查项目 | 读缓存直接继续 |

**核心设计理念：** 不需要人学规则，告诉 Agent 一句"帮我安装 toolkit"就行。

**安装：**
```bash
curl -fsSL https://raw.githubusercontent.com/qingfengyu153781-star/claude-code-toolkit/main/scripts/install.sh | bash
```

**仓库：** https://github.com/qingfengyu153781-star/claude-code-toolkit

每条规则都来自真实的踩坑经历——先犯错，再写规则，靠规则避免重蹈覆辙。README 里有 5 个详细案例。

求 Star ⭐，也欢迎分享你遇到的 Token 浪费场景。

---

## 标签

`Claude` `AI` `开源` `效率工具` `开发者`

---

## 发帖时机

- 工作日上午 10-11 点（V2EX 活跃高峰）
- 发在「分享创造」节点
- 如果上了首页热帖，会在 24 小时内获得大量曝光

## 注意事项

- 不要放二维码（V2EX 会降权）
- 回复评论保持活跃（前 2 小时最关键）
- 如果沉了，过一周换标题再发一次
