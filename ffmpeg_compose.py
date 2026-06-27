#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FFmpeg 视频合成脚本
将分镜图片 + 旁白音频 + SRT字幕 合成为最终视频
"""

import subprocess
import json
import os
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
IMAGES_DIR = PROJECT_DIR / "images"
AUDIO_DIR = PROJECT_DIR / "audio"
OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

# 分镜时长配置（秒）
SHOTS = [
    {"id": "01", "duration": 8,  "name": "雨夜厂房外景"},
    {"id": "02", "duration": 10, "name": "林砚蹲地"},
    {"id": "03", "duration": 12, "name": "怀表特写"},
    {"id": "04", "duration": 30, "name": "系统投影"},
    {"id": "05", "duration": 30, "name": "陈默递合同"},
    {"id": "06", "duration": 30, "name": "撕合同"},
    {"id": "07", "duration": 30, "name": "陈默离去"},
    {"id": "08", "duration": 30, "name": "苏瓷递伞"},
    {"id": "09", "duration": 30, "name": "怀表芯片熄灭"},
    {"id": "10", "duration": 30, "name": "字幕+悬念"},
]

def create_ffmpeg_concat_file():
    """创建 FFmpeg concat 文件"""
    concat_file = PROJECT_DIR / "concat.txt"
    with open(concat_file, "w", encoding="utf-8") as f:
        for shot in SHOTS:
            img_path = IMAGES_DIR / f"shot_{shot['id']}.png"
            if not img_path.exists():
                img_path = IMAGES_DIR / f"shot_{shot['id']}.jpg"
            if not img_path.exists():
                print(f"⚠️ 警告: 找不到图片 shot_{shot['id']}, 使用占位图")
                # 创建占位图
                placeholder = PROJECT_DIR / f"placeholder_{shot['id']}.png"
                if not placeholder.exists():
                    create_placeholder(str(placeholder), shot['name'])
                img_path = placeholder
            
            # 使用 duration 指令
            f.write(f"file '{img_path}'\n")
            f.write(f"duration {shot['duration']}\n")
        
        # 最后需要重复最后一帧
        last_img = IMAGES_DIR / f"shot_{SHOTS[-1]['id']}.png"
        if not last_img.exists():
            last_img = PROJECT_DIR / f"placeholder_{SHOTS[-1]['id']}.png"
        f.write(f"file '{last_img}'\n")
    
    return concat_file

def create_placeholder(path, text):
    """创建占位图（需要 ImageMagick）"""
    try:
        subprocess.run([
            "magick", "-size", "720x1280", "xc:darkblue",
            "-pointsize", "40", "-fill", "white", "-gravity", "center",
            "-annotate", "+0+0", f"[占位图]\\n{text}",
            path
        ], check=True, capture_output=True)
        print(f"  创建占位图: {path}")
    except:
        # 如果 ImageMagick 不可用，创建一个空白文件
        with open(path, "wb") as f:
            f.write(b"")
        print(f"  创建空白占位: {path}")

def compose_video_with_ffmpeg():
    """使用 FFmpeg 合成视频"""
    concat_file = create_ffmpeg_concat_file()
    
    output_path = OUTPUT_DIR / "EP001_逆光而行_雨夜怀表.mp4"
    audio_path = AUDIO_DIR / "narration.mp3"
    srt_path = PROJECT_DIR / "subtitles.srt"
    
    # 基础命令
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file),
    ]
    
    # 添加音频（如果存在）
    if audio_path.exists():
        cmd.extend(["-i", str(audio_path)])
        audio_input = 1
    else:
        audio_input = None
    
    # 视频滤镜
    vf = "scale=720:1280:force_original_aspect_ratio=decrease,pad=720:1280:(ow-iw)/2:(oh-ih)/2,format=yuv420p"
    
    # 添加字幕（如果存在）
    if srt_path.exists():
        vf += f",subtitles={srt_path}:force_style='FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2'"
    
    cmd.extend(["-vf", vf])
    
    # 编码设置
    cmd.extend([
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-r", "24",
    ])
    
    # 音频编码
    if audio_input is not None:
        cmd.extend([
            "-c:a", "aac",
            "-b:a", "128k",
            "-shortest"
        ])
    else:
        cmd.extend(["-an"])
    
    cmd.append(str(output_path))
    
    print("=" * 60)
    print("FFmpeg 合成命令:")
    print(" ".join(cmd))
    print("=" * 60)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        if result.returncode == 0:
            print(f"[OK] 视频合成成功: {output_path}")
            # 获取视频信息
            probe = subprocess.run(
                ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(output_path)],
                capture_output=True, text=True
            )
            info = json.loads(probe.stdout)
            duration = float(info['format']['duration'])
            size = int(info['format']['size'])
            print(f"   时长: {duration:.1f}秒")
            print(f"   大小: {size/1024/1024:.1f} MB")
            return True
        else:
            print(f"[ERR] 合成失败:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def create_srt_file():
    """创建 SRT 字幕文件"""
    srt_content = """1
00:00:08,000 --> 00:00:18,000
雨砸铁皮顶。林砚蹲在泥水边，图纸泡烂。
手机弹出：银行催收，医院病危。

2
00:00:18,000 --> 00:00:30,000
他摸出父亲旧怀表，指尖触表——
表盖弹开，无指针，只有微型芯片闪烁。

3
00:00:30,000 --> 00:01:00,000
轨迹偏离。协议待激活。确认，或拒绝。
投影浮现：一，资方兜底，债务清零。
二，死磕厂房，成功率零点七。

4
00:01:00,000 --> 00:01:30,000
陈默撑伞递合同：签了，烂摊子我平。

5
00:01:30,000 --> 00:02:00,000
林砚看图纸折痕，沉默。
撕投影合同：零点七也是命。

6
00:02:00,000 --> 00:02:30,000
陈默冷笑离去。

7
00:02:30,000 --> 00:03:00,000
苏瓷递黑伞，退半步。无对话，只有雨声。

8
00:03:00,000 --> 00:03:30,000
林砚看向怀表——芯片熄灭。

9
00:03:30,000 --> 00:04:00,000
路标只指方向，人得自己走。
"""
    srt_path = PROJECT_DIR / "subtitles.srt"
    with open(srt_path, "w", encoding="utf-8") as f:
        f.write(srt_content)
    print(f"[OK] SRT字幕已创建: {srt_path}")
    return srt_path

def main():
    print("=" * 60)
    print("EP001 FFmpeg Video Compose")
    print("=" * 60)
    
    # 创建 SRT
    create_srt_file()
    
    # 检查依赖
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        print("✅ FFmpeg 已安装")
    except:
        print("[ERR] FFmpeg 未安装，请先安装 FFmpeg")
        return
    
    # 合成视频
    compose_video_with_ffmpeg()

if __name__ == "__main__":
    main()
