import array
import math
import subprocess
import tempfile
import threading
import wave
from pathlib import Path
from typing import Optional

import pyaudio

import config

_play_lock = threading.Lock()


def rms_energy(samples: array.array) -> float:
    if not samples:
        return 0.0
    total = sum(s * s for s in samples)
    return math.sqrt(total / len(samples))


def record_phrase(
    device_index: int,
    stop_event: Optional[threading.Event] = None,
) -> Optional[bytes]:
    """从指定输入设备录一句话（检测到说话开始，静音后结束）。"""
    pa = pyaudio.PyAudio()
    chunk_size = int(config.SAMPLE_RATE * config.CHUNK_MS / 1000)
    max_chunks = int(config.MAX_SPEECH_SECONDS * 1000 / config.CHUNK_MS)
    silence_chunks = int(config.SILENCE_SECONDS * 1000 / config.CHUNK_MS)
    min_chunks = int(config.MIN_SPEECH_SECONDS * 1000 / config.CHUNK_MS)

    stream = pa.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=config.SAMPLE_RATE,
        input=True,
        input_device_index=device_index,
        frames_per_buffer=chunk_size,
    )

    frames: list[bytes] = []
    speech_started = False
    silent_streak = 0

    try:
        for _ in range(max_chunks):
            if stop_event is not None and stop_event.is_set():
                return None
            data = stream.read(chunk_size, exception_on_overflow=False)
            samples = array.array("h", data)
            energy = rms_energy(samples)

            if not speech_started:
                if energy >= config.ENERGY_THRESHOLD:
                    speech_started = True
                    frames.append(data)
                    silent_streak = 0
                continue

            frames.append(data)
            if energy < config.ENERGY_THRESHOLD:
                silent_streak += 1
                if silent_streak >= silence_chunks and len(frames) >= min_chunks:
                    break
            else:
                silent_streak = 0
    finally:
        stream.stop_stream()
        stream.close()
        pa.terminate()

    if not frames:
        return None

    return b"".join(frames)


def save_wav(pcm_bytes: bytes, path: Path) -> None:
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(config.SAMPLE_RATE)
        wf.writeframes(pcm_bytes)


def play_mp3_on_device(mp3_path: Path, output_device_index: int) -> None:
    """把 mp3 转成 wav 后从指定输出设备播放。"""
    with tempfile.TemporaryDirectory() as tmp:
        wav_path = Path(tmp) / "speech.wav"
        subprocess.run(
            [
                "afconvert",
                "-f",
                "WAVE",
                "-d",
                "LEI16",
                str(mp3_path),
                str(wav_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        with wave.open(str(wav_path), "rb") as wf:
            channels = wf.getnchannels()
            rate = wf.getframerate()
            width = wf.getsampwidth()
            pcm = wf.readframes(wf.getnframes())

        pa = pyaudio.PyAudio()
        stream = pa.open(
            format=pa.get_format_from_width(width),
            channels=channels,
            rate=rate,
            output=True,
            output_device_index=output_device_index,
        )
        try:
            stream.write(pcm)
        finally:
            stream.stop_stream()
            stream.close()
            pa.terminate()


def play_tts(text: str, voice: str, output_device_index: int) -> None:
    import asyncio

    import edge_tts

    async def _synthesize() -> Path:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
            out = Path(f.name)
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(str(out))
        return out

    with _play_lock:
        mp3_path = asyncio.run(_synthesize())
        try:
            play_mp3_on_device(mp3_path, output_device_index)
        finally:
            mp3_path.unlink(missing_ok=True)
