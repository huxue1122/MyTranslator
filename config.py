# ========== 音频设备序号（用 find_audio_id.py 查看） ==========
# 你说中文：从 Mac 麦克风采集
INPUT_MIC = 0

# 对方说英文：从 VB-Cable 采集（需把会议/系统声音路由到 VB-Cable）
INPUT_MEETING = 2

# 翻译后的英语：播放到 VB-Cable，会议软件里把「麦克风」选成 VB-Cable
OUTPUT_TO_MEETING = 2

# 翻译后的中文：播放到本机扬声器/耳机
OUTPUT_TO_YOU = 1

# ========== 语言与识别模型 ==========
MY_LANGUAGE = "zh-CN"       # 你说话的语言（翻译 API 用）
PARTNER_LANGUAGE = "en"     # 对方说话的语言

# ========== 录音灵敏度（一般不用改） ==========
SAMPLE_RATE = 16000
CHUNK_MS = 30
SILENCE_SECONDS = 1.2       # 说完后静音多久算一句结束
MIN_SPEECH_SECONDS = 0.5
MAX_SPEECH_SECONDS = 15

# 音量阈值：环境吵时可改成 400～1200 之间试
ENERGY_THRESHOLD = 600
