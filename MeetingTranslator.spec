# PyInstaller 打包配置 — 生成 MeetingTranslator.app
# 用法: pyinstaller MeetingTranslator.spec

import sys
from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files, collect_submodules

block_cipher = None
project_dir = Path(SPECPATH)

# customtkinter 主题与资源
ctk_datas = collect_data_files("customtkinter")
ctk_hidden = collect_submodules("customtkinter")

a = Analysis(
    ["meeting_translator.py"],
    pathex=[str(project_dir)],
    binaries=[],
    datas=ctk_datas + [
        ("config.py", "."),
    ],
    hiddenimports=ctk_hidden
    + [
        "pyaudio",
        "speech_recognition",
        "deep_translator",
        "edge_tts",
        "aiohttp",
        "certifi",
        "charset_normalizer",
        "idna",
        "multidict",
        "yarl",
        "frozenlist",
        "aiosignal",
        "attrs",
        "asyncio",
        "translator_engine",
        "audio_utils",
        "config",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="MeetingTranslator",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="MeetingTranslator",
)

app = BUNDLE(
    coll,
    name="MeetingTranslator.app",
    icon=None,
    bundle_identifier="com.mytranslator.meeting",
    info_plist={
        "CFBundleName": "涉外会议翻译",
        "CFBundleDisplayName": "涉外会议翻译",
        "CFBundleVersion": "1.0.0",
        "CFBundleShortVersionString": "1.0.0",
        "NSHighResolutionCapable": True,
        "NSMicrophoneUsageDescription": "需要访问麦克风，以便识别您的中文语音并实时翻译。",
        "LSMinimumSystemVersion": "11.0",
    },
)
