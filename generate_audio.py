#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
使用 edge-tts 生成旁白音频
"""

import subprocess
import os
from pathlib import Path

AUDIO_DIR = Path(__file__).parent / "audio"
AUDIO_DIR.mkdir(exist_ok=True)

# 旁白文本（按分镜分段）
NARRATIONS = [
    {
        "id": "01",
        "text": "雨砸铁皮顶。林砚蹲在泥水边，图纸泡烂。手机弹出：银行催收，医院病危。",
        "start": 8,
    },
    {
        "id": "02",
        "text": "他摸出父亲旧怀表，指尖触表——表盖弹开，无指针，只有微型芯片闪烁。",
        "start": 18,
    },
    {
        "id": "03",
        "text": "轨迹偏离。协议待激活。确认，或拒绝。",
        "start": 30,
    },
    {
        "id": "04",
        "text": "投影浮现：一，资方兜底，债务清零。二，死磕厂房，成功率零点七。",
        "start": 60,
    },
    {
        "id": "05",
        "text": "陈默撑伞递合同：签了，烂摊子我平。",
        "start": 90,
    },
    {
        "id": "06",
        "text": "林砚看图纸折痕，沉默。撕投影合同：零点七也是命。",
        "start": 120,
    },
    {
        "id": "07",
        "text": "陈默冷笑离去。",
        "start": 150,
    },
    {
        "id": "08",
        "text": "苏瓷递黑伞，退半步。无对话，只有雨声。",
        "start": 180,
    },
    {
        "id": "09",
        "text": "林砚看向怀表——芯片熄灭。",
        "start": 210,
    },
    {
        "id": "10",
        "text": "路标只指方向，人得自己走。",
        "start": 240,
    },
]

def generate_audio_edge_tts(text, output_path, voice="zh-CN-XiaoxiaoNeural"):
    """使用 edge-tts 生成音频"""
    cmd = [
        "edge-tts",
        "--text", text,
        "--voice", voice,
        "--write-media", str(output_path),
    ]
    
    print(f"生成: {output_path.name}")
    print(f"  文本: {text[:30]}...")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            size = output_path.stat().st_size / 1024
            print(f"  ✅ 成功 ({size:.1f} KB)")
            return True
        else:
            print(f"  ❌ 失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return False

def merge_audio_ffmpeg(audio_files, output_path):
    """使用 FFmpeg 拼接多个音频文件"""
    import json
    
    # 创建 concat 文件
    concat_file = AUDIO_DIR / "concat_audio.txt"
    with open(concat_file, "w", encoding="utf-8") as f:
        for audio in audio_files:
            f.write(f"file '{audio}'\n")
    
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", str(concat_file),
        "-c", "aac",
        str(output_path),
    ]
    
    print(f"\n拼接音频: {output_path.name}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            print(f"  ✅ 成功")
            return True
        else:
            print(f"  ❌ 失败: {result.stderr[:200]}")
            return False
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        return False

def main():
    print("=" * 60)
    print("生成旁白音频 (edge-tts)")
    print("=" * 60)
    
    generated_files = []
    
    for nar in NARRATIONS:
        output_path = AUDIO_DIR / f"nar_{nar['id']}.mp3"
        if generate_audio_edge_tts(nar["text"], output_path):
            generated_files.append(output_path)
    
    print("\n" + "=" * 60)
    print(f"生成完成: {len(generated_files)}/{len(NARRATIONS)} 个文件")
    
    if generated_files:
        # 拼接成一个完整音频
        final_audio = AUDIO_DIR / "narration_full.mp3"
        if merge_audio_ffmpeg(generated_files, final_audio):
            print(f"\n✅ 完整旁白已生成: {final_audio}")
            print(f"   大小: {final_audio.stat().st_size / 1024:.1f} KB")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
