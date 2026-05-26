"""
双通道翻译核心引擎（pyaudio + SpeechRecognition + deep-translator + edge-tts）。
供命令行版与 GUI 版共用。
"""

import threading
from datetime import datetime
from pathlib import Path
from typing import Callable, Optional

import speech_recognition as sr
from deep_translator import GoogleTranslator

import config
from audio_utils import play_tts, record_phrase, save_wav

recognizer = sr.Recognizer()
STT_LANG_CODES = {"zh-CN": "zh-CN", "zh": "zh-CN", "en": "en-US"}
VOICE_ZH = "zh-CN-XiaoxiaoNeural"
VOICE_EN = "en-US-JennyNeural"

StatusCallback = Callable[[str], None]
ResultCallback = Callable[[str, str, str], None]  # channel_tag, original, translated
ErrorCallback = Callable[[str, str], None]  # channel_tag, message


def transcribe(wav_path: Path, language: str) -> str:
    with sr.AudioFile(str(wav_path)) as source:
        audio = recognizer.record(source)
    lang_code = STT_LANG_CODES.get(language, language)
    return recognizer.recognize_google(audio, language=lang_code).strip()


def translate_text(text: str, source: str, target: str) -> str:
    if not text:
        return ""
    return GoogleTranslator(source=source, target=target).translate(text)


class DualChannelEngine:
    """双通道翻译引擎，在后台线程中运行。"""

    def __init__(
        self,
        on_status: Optional[StatusCallback] = None,
        on_result: Optional[ResultCallback] = None,
        on_error: Optional[ErrorCallback] = None,
    ) -> None:
        self._stop = threading.Event()
        self._threads: list[threading.Thread] = []
        self._on_status = on_status
        self._on_result = on_result
        self._on_error = on_error

    @property
    def running(self) -> bool:
        return any(t.is_alive() for t in self._threads)

    def _set_status(self, text: str) -> None:
        if self._on_status:
            self._on_status(text)

    def _emit_result(self, tag: str, original: str, translated: str) -> None:
        if self._on_result:
            self._on_result(tag, original, translated)

    def _emit_error(self, tag: str, message: str) -> None:
        if self._on_error:
            self._on_error(tag, message)

    def start(self) -> None:
        if self.running:
            return
        self._stop.clear()
        self._threads = [
            threading.Thread(
                target=self._channel_cn_to_en,
                name="cn-to-en",
                daemon=True,
            ),
            threading.Thread(
                target=self._channel_en_to_cn,
                name="en-to-cn",
                daemon=True,
            ),
        ]
        for t in self._threads:
            t.start()
        self._set_status("正在监听...")

    def stop(self) -> None:
        self._stop.set()
        self._set_status("正在停止...")
        for t in self._threads:
            t.join(timeout=3)
        self._threads.clear()
        self._set_status("已停止")

    def _channel_cn_to_en(self) -> None:
        tag = "你说 → 对方听"
        wav_path = Path("/tmp/mytranslator_cn.wav")
        while not self._stop.is_set():
            self._set_status("正在监听你的麦克风...")
            pcm = record_phrase(config.INPUT_MIC, self._stop)
            if not pcm or self._stop.is_set():
                continue

            save_wav(pcm, wav_path)
            try:
                self._set_status("正在识别/翻译（中文→英语）...")
                zh = transcribe(wav_path, config.MY_LANGUAGE)
                if not zh or self._stop.is_set():
                    continue
                en = translate_text(zh, config.MY_LANGUAGE, config.PARTNER_LANGUAGE)
                self._emit_result(tag, zh, en)
                play_tts(en, VOICE_EN, config.OUTPUT_TO_MEETING)
            except Exception as exc:
                self._emit_error(tag, str(exc))
            finally:
                wav_path.unlink(missing_ok=True)
            if not self._stop.is_set():
                self._set_status("正在监听...")

    def _channel_en_to_cn(self) -> None:
        tag = "对方说 → 你听"
        wav_path = Path("/tmp/mytranslator_en.wav")
        while not self._stop.is_set():
            self._set_status("正在监听会议声音 (VB-Cable)...")
            pcm = record_phrase(config.INPUT_MEETING, self._stop)
            if not pcm or self._stop.is_set():
                continue

            save_wav(pcm, wav_path)
            try:
                self._set_status("正在识别/翻译（英语→中文）...")
                en = transcribe(wav_path, config.PARTNER_LANGUAGE)
                if not en or self._stop.is_set():
                    continue
                zh = translate_text(en, config.PARTNER_LANGUAGE, config.MY_LANGUAGE)
                self._emit_result(tag, en, zh)
                play_tts(zh, VOICE_ZH, config.OUTPUT_TO_YOU)
            except Exception as exc:
                self._emit_error(tag, str(exc))
            finally:
                wav_path.unlink(missing_ok=True)
            if not self._stop.is_set():
                self._set_status("正在监听...")
