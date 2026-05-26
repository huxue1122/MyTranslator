#!/bin/bash
# 将 MyTranslator 打包为 Mac 双击即开的 .app
# 用法: chmod +x build_mac_app.sh && ./build_mac_app.sh

set -e
cd "$(dirname "$0")"

echo "==> 检查 Python..."
python3 --version

echo "==> 安装打包依赖（若已安装会跳过）..."
python3 -m pip install --upgrade pip -q
python3 -m pip install pyinstaller -q
python3 -m pip install -r requirements.txt -q

echo "==> 清理旧构建..."
rm -rf build dist

echo "==> 开始打包（约 1～3 分钟）..."
python3 -m PyInstaller MeetingTranslator.spec --noconfirm --clean

APP_PATH="dist/MeetingTranslator.app"
if [[ ! -d "$APP_PATH" ]]; then
  echo "打包失败：未找到 $APP_PATH"
  exit 1
fi

echo ""
echo "=============================================="
echo "  打包成功！"
echo "  应用位置: $(pwd)/$APP_PATH"
echo ""
echo "  使用方式:"
echo "    1. 打开 Finder，进入 dist 文件夹"
echo "    2. 双击 MeetingTranslator.app"
echo ""
echo "  首次打开若提示「无法验证开发者」:"
echo "    系统设置 → 隐私与安全性 → 仍要打开"
echo "    或右键 App → 打开"
echo "=============================================="

# 可选：打开 dist 文件夹
open dist 2>/dev/null || true
