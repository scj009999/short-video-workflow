#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量生成分镜图 - SD WebUI API
"""

import requests
import json
import os
import time
from pathlib import Path

# SD WebUI API 地址
SD_URL = "http://127.0.0.1:7860"
OUTPUT_DIR = Path(__file__).parent / "images"
OUTPUT_DIR.mkdir(exist_ok=True)

# 分镜提示词列表
SHOTS = [
    {
        "id": "01",
        "name": "雨夜厂房外景",
        "prompt": "extreme heavy rain night, abandoned industrial factory, corrugated metal roof, water pouring down, muddy ground, puddles reflecting dim city lights, dark moody atmosphere, cinematic lighting, vertical composition 9:16, photorealistic, 8k uhd, dramatic weather, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 8,
    },
    {
        "id": "02", 
        "name": "林砚蹲地",
        "prompt": "young chinese man 28 years old, lean build, soaked cheap black suit, squatting in muddy rain, holding soggy blueprints, smartphone screen glowing with notification alerts, rain streaming down angular face, exhausted desperate expression, night industrial background, cinematic close-medium shot, vertical 9:16, photorealistic, moody blue lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 10,
    },
    {
        "id": "03",
        "name": "怀表特写",
        "prompt": "extreme close-up macro shot, trembling hand holding vintage pocket watch, watch cover springs open, no clock hands inside, microchip glowing blue light, raindrops hitting watch face creating light ripples, dark rainy background, mysterious sci-fi atmosphere, shallow depth of field, vertical 9:16, photorealistic, cinematic lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 12,
    },
    {
        "id": "04",
        "name": "系统投影",
        "prompt": "young chinese man standing in heavy rain, holographic projection floating in front of him, two glowing options displayed, futuristic UI interface, cold blue hologram light illuminating his face, shocked wide-eyed expression, dark industrial rainy night background, sci-fi cyberpunk atmosphere, vertical 9:16, photorealistic, cinematic, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "05",
        "name": "陈默递合同",
        "prompt": "two chinese men facing each other in heavy rain, younger man 28 in soaked suit holding soggy blueprints, older man 35 in sharp business suit holding black umbrella, contract document extended, tense confrontation, rain curtain between them, dark moody industrial night, power dynamic, vertical 9:16, photorealistic, cinematic dramatic lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "06",
        "name": "撕合同",
        "prompt": "dramatic slow motion close-up, hands tearing holographic contract document into pieces, fragments dissolving in rain, vintage pocket watch glass cracking, crack lines spreading like spider web, rain drops hitting cracked glass, defiant determined expression, dark rainy night, cinematic vertical 9:16, photorealistic, emotional climax lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "07",
        "name": "陈默离去",
        "prompt": "lonely figure standing in heavy rain at night, back view, straight posture, business man with black umbrella walking away in distance, cold sneer expression, dark industrial factory background, rain curtain, solitary defiant silhouette, vertical 9:16, photorealistic, cinematic moody blue lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "08",
        "name": "苏瓷递伞",
        "prompt": "young chinese woman 26 years old, natural no-makeup face, work jacket, extending black umbrella to man in rain, stepping back half step, silent emotional moment, man taking umbrella but not opening it, standing in rain, tender quiet atmosphere, dark rainy night industrial background, vertical 9:16, photorealistic, soft cinematic lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "09",
        "name": "怀表芯片熄灭",
        "prompt": "extreme macro close-up, vintage pocket watch face, blue microchip light slowly fading to darkness, raindrops hitting dark watch surface, light dying out, somber melancholic mood, shallow depth of field, dark background, vertical 9:16, photorealistic, cinematic moody lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality",
        "duration": 30,
    },
    {
        "id": "10",
        "name": "字幕+悬念",
        "prompt": "dark screen with faint red digital timer 24:00:00 glowing, hand gripping pocket watch tightly, knuckles turning white, extreme tension, countdown atmosphere, dark ominous mood, vertical 9:16, photorealistic, dramatic chiaroscuro lighting, best quality, masterpiece",
        "negative": "blurry, low quality, deformed, ugly, duplicate, watermark, signature, text, logo, cropped, worst quality, lowres, normal quality, bright",
        "duration": 30,
    },
]

def check_sd_ready():
    """检查 SD WebUI 是否就绪"""
    try:
        response = requests.get(f"{SD_URL}/sdapi/v1/sd-models", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_available_models():
    """获取可用模型列表"""
    try:
        response = requests.get(f"{SD_URL}/sdapi/v1/sd-models", timeout=10)
        models = response.json()
        return [m["title"] for m in models]
    except Exception as e:
        print(f"获取模型列表失败: {e}")
        return []

def generate_image(shot, model_name=None, width=512, height=768, steps=20, cfg=7):
    """生成单张图片"""
    payload = {
        "prompt": shot["prompt"],
        "negative_prompt": shot["negative"],
        "width": width,
        "height": height,
        "steps": steps,
        "cfg_scale": cfg,
        "sampler_name": "DPM++ 2M Karras",
        "batch_size": 1,
        "n_iter": 1,
        "seed": -1,
    }
    
    if model_name:
        payload["override_settings"] = {"sd_model_checkpoint": model_name}
    
    print(f"\n[生成中] 镜头 {shot['id']}: {shot['name']}")
    print(f"  提示词: {shot['prompt'][:80]}...")
    
    try:
        response = requests.post(
            f"{SD_URL}/sdapi/v1/txt2img",
            json=payload,
            timeout=300
        )
        response.raise_for_status()
        result = response.json()
        
        # 保存图片
        import base64
        image_data = base64.b64decode(result["images"][0])
        output_path = OUTPUT_DIR / f"shot_{shot['id']}.png"
        with open(output_path, "wb") as f:
            f.write(image_data)
        
        print(f"  ✅ 已保存: {output_path}")
        return True
        
    except Exception as e:
        print(f"  ❌ 失败: {e}")
        return False

def main():
    print("=" * 60)
    print("《逆光而行》EP001 分镜图批量生成")
    print("=" * 60)
    
    # 检查 SD WebUI
    print("\n检查 SD WebUI 状态...")
    if not check_sd_ready():
        print("❌ SD WebUI 未运行或未就绪")
        print(f"   请确认服务已启动: {SD_URL}")
        return
    print("✅ SD WebUI 已就绪")
    
    # 获取模型列表
    print("\n获取可用模型...")
    models = get_available_models()
    if models:
        print(f"找到 {len(models)} 个模型:")
        for i, m in enumerate(models[:5], 1):
            print(f"  {i}. {m}")
        model_name = models[0]
        print(f"\n使用模型: {model_name}")
    else:
        model_name = None
        print("使用当前加载的模型")
    
    # 批量生成
    print("\n" + "=" * 60)
    print("开始批量生成...")
    print("=" * 60)
    
    success_count = 0
    for shot in SHOTS:
        if generate_image(shot, model_name):
            success_count += 1
        time.sleep(1)  # 避免请求过快
    
    print("\n" + "=" * 60)
    print(f"生成完成: {success_count}/{len(SHOTS)} 张")
    print(f"输出目录: {OUTPUT_DIR}")
    print("=" * 60)

if __name__ == "__main__":
    main()
