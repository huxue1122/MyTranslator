"""
列出本机所有音频输入设备（麦克风等）的序号和名称。
运行方式：在终端执行  python3 find_audio_id.py
"""

import pyaudio


def main():
    p = pyaudio.PyAudio()

    device_count = p.get_device_count()

    print("=" * 60)
    print("  音频输入设备（Input / 麦克风）")
    print("=" * 60)
    print()

    input_count = 0
    for index in range(device_count):
        info = p.get_device_info_by_index(index)
        if info["maxInputChannels"] > 0:
            input_count += 1
            print(f"  序号 (Index): {index}")
            print(f"  名称 (Name):  {info['name']}")
            print(f"  输入声道数:   {info['maxInputChannels']}")
            print("-" * 60)

    if input_count == 0:
        print("  未找到任何音频输入设备。")
    else:
        print(f"\n共 {input_count} 个输入设备。")

    print()
    print("=" * 60)
    print("  音频输出设备（Output / 扬声器）")
    print("=" * 60)
    print()

    output_count = 0
    for index in range(device_count):
        info = p.get_device_info_by_index(index)
        if info["maxOutputChannels"] > 0:
            output_count += 1
            print(f"  序号 (Index): {index}")
            print(f"  名称 (Name):  {info['name']}")
            print(f"  输出声道数:   {info['maxOutputChannels']}")
            print("-" * 60)

    if output_count == 0:
        print("  未找到任何音频输出设备。")
    else:
        print(f"\n共 {output_count} 个输出设备。")

    print()
    print("输入序号填到 config.py 的 INPUT_* ，输出序号填到 OUTPUT_* 。")
    p.terminate()


if __name__ == "__main__":
    main()
