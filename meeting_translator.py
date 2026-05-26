"""
涉外会议双向翻译 — CustomTkinter 现代界面

运行：
  cd /Users/huxue/Documents/MyTranslator
  pip3 install customtkinter
  python3 meeting_translator.py

命令行版：
  python3 meeting_translator.py --cli
"""

import sys
from datetime import datetime
from typing import Optional

import customtkinter as ctk

from translator_engine import DualChannelEngine

# ---------- 外观：暗黑 + 蓝色强调 ----------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

FONT_FAMILY = "SF Pro Text"  # macOS 系统无衬线；Windows 可改为 Segoe UI

COLOR_READY = "#4ade80"
COLOR_LISTEN = "#60a5fa"
COLOR_BUSY = "#fbbf24"
COLOR_STOPPED = "#94a3b8"
COLOR_ERROR = "#f87171"

# 文本框：柔和深灰底 + 细边框
TEXTBOX_FG = ("#1e293b", "#1e293b")
TEXTBOX_BORDER = ("#334155", "#3b82f6")


class MeetingTranslatorApp(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()

        self.title("涉外会议双向翻译")
        self.geometry("960x680")
        self.minsize(800, 560)

        self.engine: Optional[DualChannelEngine] = None

        # 字体须在窗口创建后初始化
        self.font_ui = ctk.CTkFont(family=FONT_FAMILY, size=14)
        self.font_status = ctk.CTkFont(family=FONT_FAMILY, size=17, weight="bold")
        self.font_hint = ctk.CTkFont(family=FONT_FAMILY, size=12)
        self.font_section = ctk.CTkFont(family=FONT_FAMILY, size=15, weight="bold")
        self.font_body = ctk.CTkFont(family=FONT_FAMILY, size=14)

        self._build_ui()
        self._set_status("准备就绪", COLOR_READY)

    def _build_ui(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # ----- 顶栏：状态 + 按钮 -----
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=24, pady=(20, 8))
        header.grid_columnconfigure(1, weight=1)

        self.status_dot = ctk.CTkLabel(
            header,
            text="●",
            font=ctk.CTkFont(size=22),
            text_color=COLOR_READY,
            width=28,
        )
        self.status_dot.grid(row=0, column=0, padx=(0, 8))

        self.status_label = ctk.CTkLabel(
            header,
            text="准备就绪",
            font=self.font_status,
            text_color=COLOR_READY,
            anchor="w",
        )
        self.status_label.grid(row=0, column=1, sticky="w")

        btn_frame = ctk.CTkFrame(header, fg_color="transparent")
        btn_frame.grid(row=0, column=2, sticky="e")

        self.btn_start = ctk.CTkButton(
            btn_frame,
            text="一键启动",
            font=self.font_ui,
            width=120,
            height=42,
            corner_radius=14,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            command=self._on_start,
        )
        self.btn_start.pack(side="left", padx=(0, 10))

        self.btn_stop = ctk.CTkButton(
            btn_frame,
            text="停止",
            font=self.font_ui,
            width=100,
            height=42,
            corner_radius=14,
            fg_color="#dc2626",
            hover_color="#b91c1c",
            command=self._on_stop,
            state="disabled",
        )
        self.btn_stop.pack(side="left")

        # ----- 提示条 -----
        hint = ctk.CTkLabel(
            self,
            text="你说中文 → 英语 · VB-Cable 输出   |   对方英语 → 中文 · 本机扬声器   |   需联网",
            font=self.font_hint,
            text_color=("#64748b", "#94a3b8"),
        )
        hint.grid(row=1, column=0, sticky="ew", padx=24, pady=(0, 12))

        # ----- 主内容：双栏文本 -----
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=2, column=0, sticky="nsew", padx=24, pady=(0, 8))
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(1, weight=1)

        left_head = ctk.CTkFrame(content, fg_color="transparent")
        left_head.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ctk.CTkLabel(
            left_head,
            text="识别原文",
            font=self.font_section,
            text_color=("#e2e8f0", "#f1f5f9"),
        ).pack(side="left")

        right_head = ctk.CTkFrame(content, fg_color="transparent")
        right_head.grid(row=0, column=1, sticky="ew", padx=(16, 0), pady=(0, 6))
        ctk.CTkLabel(
            right_head,
            text="实时翻译",
            font=self.font_section,
            text_color=("#e2e8f0", "#f1f5f9"),
        ).pack(side="left")

        self.txt_original = ctk.CTkTextbox(
            content,
            font=self.font_body,
            fg_color=TEXTBOX_FG,
            border_color=TEXTBOX_BORDER,
            border_width=2,
            corner_radius=12,
            wrap="word",
            activate_scrollbars=True,
            state="disabled",
        )
        self.txt_original.grid(row=1, column=0, sticky="nsew")

        self.txt_translation = ctk.CTkTextbox(
            content,
            font=self.font_body,
            fg_color=TEXTBOX_FG,
            border_color=TEXTBOX_BORDER,
            border_width=2,
            corner_radius=12,
            wrap="word",
            activate_scrollbars=True,
            state="disabled",
        )
        self.txt_translation.grid(row=1, column=1, sticky="nsew", padx=(16, 0))

        # ----- 底栏 -----
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.grid(row=3, column=0, sticky="ew", padx=24, pady=(8, 20))

        ctk.CTkLabel(
            footer,
            text="MyTranslator",
            font=self.font_hint,
            text_color=("#475569", "#64748b"),
        ).pack(side="left")

        self.btn_clear = ctk.CTkButton(
            footer,
            text="清空记录",
            font=self.font_ui,
            width=110,
            height=36,
            corner_radius=12,
            fg_color=("#334155", "#475569"),
            hover_color=("#475569", "#64748b"),
            command=self._clear_text,
        )
        self.btn_clear.pack(side="right")

    def _set_status(self, text: str, color: str) -> None:
        self.status_label.configure(text=text, text_color=color)
        self.status_dot.configure(text_color=color)

    def _run_on_ui(self, func) -> None:
        self.after(0, func)

    def _append_text(self, textbox: ctk.CTkTextbox, line: str) -> None:
        textbox.configure(state="normal")
        textbox.insert("end", line + "\n\n")
        textbox.see("end")
        textbox.configure(state="disabled")

    def _on_engine_status(self, text: str) -> None:
        def _update() -> None:
            if text in ("正在停止...", "已停止"):
                color = COLOR_STOPPED
            elif "出错" in text or "错误" in text:
                color = COLOR_ERROR
            elif "识别" in text or "翻译" in text:
                color = COLOR_BUSY
            else:
                color = COLOR_LISTEN
            self._set_status(text, color)

        self._run_on_ui(_update)

    def _on_engine_result(self, tag: str, original: str, translated: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")

        def _update() -> None:
            self._append_text(
                self.txt_original,
                f"[{ts}]  {tag}\n{original}",
            )
            self._append_text(
                self.txt_translation,
                f"[{ts}]  {tag}\n{translated}",
            )

        self._run_on_ui(_update)

    def _on_engine_error(self, tag: str, message: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")

        def _update() -> None:
            self._set_status(f"出错: {message[:36]}", COLOR_ERROR)
            self._append_text(self.txt_original, f"[{ts}]  {tag}  · 出错")
            self._append_text(self.txt_translation, message)

        self._run_on_ui(_update)

    def _on_start(self) -> None:
        if self.engine and self.engine.running:
            return

        self.engine = DualChannelEngine(
            on_status=self._on_engine_status,
            on_result=self._on_engine_result,
            on_error=self._on_engine_error,
        )
        self.engine.start()

        self.btn_start.configure(state="disabled")
        self.btn_stop.configure(state="normal")
        self._set_status("正在监听...", COLOR_LISTEN)

    def _on_stop(self) -> None:
        if self.engine:
            self.engine.stop()
        self.btn_start.configure(state="normal")
        self.btn_stop.configure(state="disabled")
        self._set_status("准备就绪", COLOR_READY)

    def _clear_text(self) -> None:
        for box in (self.txt_original, self.txt_translation):
            box.configure(state="normal")
            box.delete("1.0", "end")
            box.configure(state="disabled")

    def on_close(self) -> None:
        if self.engine and self.engine.running:
            self.engine.stop()
        self.destroy()


def run_cli() -> None:
    import time

    engine = DualChannelEngine(
        on_status=lambda s: print(f"[状态] {s}"),
        on_result=lambda tag, o, t: print(f"[{tag}]\n  原文: {o}\n  译文: {t}\n"),
        on_error=lambda tag, m: print(f"[{tag}] 出错: {m}"),
    )
    print("涉外会议双向翻译 (命令行模式，Ctrl+C 退出)\n")
    engine.start()
    try:
        while engine.running:
            time.sleep(0.5)
    except KeyboardInterrupt:
        engine.stop()
        print("已停止。")


def run_gui() -> None:
    app = MeetingTranslatorApp()
    app.protocol("WM_DELETE_WINDOW", app.on_close)
    app.mainloop()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--cli":
        run_cli()
    else:
        run_gui()
