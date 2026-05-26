#!/bin/bash
# 一键生成发给朋友/客户的安装包：.app + .dmg + .zip
# 用法: chmod +x make_release.sh && ./make_release.sh

set -e
cd "$(dirname "$0")"

echo "==> 1/3 打包 App..."
./build_mac_app.sh

APP="dist/MeetingTranslator.app"
DMG="dist/MeetingTranslator.dmg"
ZIP="dist/MeetingTranslator-mac-arm64.zip"

if [[ ! -d "$APP" ]]; then
  echo "错误：未找到 $APP"
  exit 1
fi

echo ""
echo "==> 2/3 生成 DMG（推荐发给客户）..."
rm -f "$DMG"
hdiutil create -volname "涉外会议翻译" -srcfolder "$APP" -ov -format UDZO "$DMG"

echo ""
echo "==> 3/3 生成 ZIP（备用）..."
rm -f "$ZIP"
ditto -c -k --sequesterRsrc --keepParent "$APP" "$ZIP"

echo ""
echo "=============================================="
echo "  发布包已就绪（在 dist 文件夹）："
echo ""
ls -lh "$DMG" "$ZIP" 2>/dev/null || true
echo ""
echo "  发给朋友：优先发 MeetingTranslator.dmg"
echo "  上传 GitHub Releases：拖入 MeetingTranslator.dmg"
echo "=============================================="
open dist 2>/dev/null || true
