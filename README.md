# 涉外会议双向翻译 (MyTranslator)

Mac 桌面应用：你说中文 → 实时英语给对方听；对方说英语 → 实时中文给你听。

适用于 Zoom / Teams / 腾讯会议等，需配合 **VB-Cable** 虚拟声卡。

---

## 系统要求

| 项目 | 要求 |
|------|------|
| 电脑 | Mac，**Apple 芯片（M1 / M2 / M3 等）** |
| 系统 | macOS 11 或更高 |
| 网络 | 必须联网 |
| 其他 | 需安装 [VB-Cable](https://vb-audio.com/Cable/) |

---

## 下载安装（给朋友 / 客户）

### 从 GitHub 下载（推荐）

1. 打开本仓库 **Releases** 页面  
2. 下载最新版的 **`MeetingTranslator.dmg`**  
3. 双击 DMG，将 **MeetingTranslator** 拖入「应用程序」  
4. **首次打开**：右键 App → **打开** → 再点 **打开**  
5. **系统设置 → 隐私与安全性 → 麦克风** → 允许本应用  

### 从网盘下载

若作者提供了 zip / dmg 链接，解压后步骤同上。

---

## 会议前配置（必做）

1. **安装 VB-Cable**（见上方链接）  
2. 会议软件里 **麦克风** 选：**VB-Cable**（不要选内置麦克风）  
3. 将 **对方/会议播放的声音** 路由进 VB-Cable（可用「音频 MIDI 设置」创建多输出设备）  
4. 打开本 App → 点 **一键启动** → 再进入会议  

详细设备序号可在源码环境运行 `python3 find_audio_id.py` 查看（打包版一般无需修改）。

---

## 开发者：本地运行源码

```bash
cd MyTranslator
pip3 install -r requirements.txt
python3 meeting_translator.py
```

命令行模式：`python3 meeting_translator.py --cli`

---

## 开发者：打包发给他人

```bash
chmod +x make_release.sh
./make_release.sh
```

产物在 `dist/` 目录：

- `MeetingTranslator.app` — 应用程序  
- `MeetingTranslator.dmg` — 推荐发给 Mac 用户  
- `MeetingTranslator-mac-arm64.zip` — 备用压缩包  

发布到 GitHub 见 **[发布指南](docs/RELEASE.md)**。

---

## 许可证

个人 / 内部使用。分发时请附带使用说明与 VB-Cable 配置要求。
