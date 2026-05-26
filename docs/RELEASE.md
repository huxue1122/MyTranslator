# 发布指南：发给朋友 / 客户 & GitHub Releases

按顺序做一遍即可。

---

## 第一步：一键打出安装包

在终端执行：

```bash
cd /Users/huxue/Documents/MyTranslator
chmod +x make_release.sh
./make_release.sh
```

完成后 `dist` 文件夹里会有：

| 文件 | 用途 |
|------|------|
| `MeetingTranslator.dmg` | **首选**，发给客户 |
| `MeetingTranslator-mac-arm64.zip` | 网盘 / 邮件备用 |
| `MeetingTranslator.app` | 本机测试 |

---

## 第二步：自己先装一遍试跑

1. 双击 `dist/MeetingTranslator.dmg`  
2. 拖入「应用程序」  
3. 右键 → 打开 → 允许麦克风  
4. 点「一键启动」说一句话，确认能翻译  

---

## 第三步：发给朋友（不用 GitHub）

1. 把 **`MeetingTranslator.dmg`** 上传到网盘（百度 / 阿里 / Google Drive 等）  
2. 复制分享链接  
3. 把下面「给用户说明」一并发给对方  

### 给用户说明（可复制）

```
【涉外会议翻译 - Mac 版】

1. 下载并打开 MeetingTranslator.dmg
2. 将 App 拖入「应用程序」文件夹
3. 首次打开：右键 App →「打开」→ 再点「打开」
4. 系统设置 → 隐私与安全性 → 麦克风 → 允许
5. 安装 VB-Cable，会议里麦克风选 VB-Cable
6. 打开 App，点「一键启动」，保持联网

仅支持 M 芯片 Mac。配置问题请联系我。
```

---

## 第四步：挂到 GitHub Releases（固定下载地址）

### 4.1 首次上传代码（仅第一次）

```bash
cd /Users/huxue/Documents/MyTranslator
git init
git add .
git commit -m "首次提交：涉外会议双向翻译"
git branch -M main
```

在 GitHub 网站新建空仓库 `MyTranslator`，然后：

```bash
git remote add origin https://github.com/你的用户名/MyTranslator.git
git push -u origin main
```

> `dist/` 不会上传（已在 .gitignore），安装包只放在 Releases。

### 4.2 发布新版本

1. 浏览器打开：`https://github.com/你的用户名/MyTranslator`  
2. 右侧 **Releases** → **Create a new release**  
3. **Choose a tag** → 输入 `v1.0.0` → **Create new tag**  
4. **Release title**：`v1.0.0`  
5. 说明框可粘贴 `docs/RELEASE_NOTES_v1.0.0.md` 里的内容  
6. **Attach binaries**：拖入 `dist/MeetingTranslator.dmg`（可选再加 zip）  
7. 点 **Publish release**  

### 4.3 把链接发给对方

```
下载地址：
https://github.com/你的用户名/MyTranslator/releases/latest
```

对方打开即可下载最新版 DMG。

---

## 以后更新版本

1. 改好代码  
2. 再运行 `./make_release.sh`  
3. GitHub → New release → 新标签如 `v1.0.1` → 上传新 DMG  

---

## 常见问题

**Q：对方提示「无法打开，因为无法验证开发者」？**  
A：让对方 **右键 → 打开**，或 系统设置 → 隐私与安全性 → 仍要打开。

**Q：对方是 Intel Mac？**  
A：当前包仅 **Apple 芯片**。Intel 需单独打包，联系开发者。

**Q：安装包要上传 Git 吗？**  
A：不要。只放在 **Releases 附件**，仓库只放源码。
