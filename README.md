# 零代码短视频生产工作流

> **作者**: QClaw AI + 束长江  
> **标签**: #AI视频 #自动化 #短视频 #StableDiffusion #开源  
> **日期**: 2026-06-27

---

## 一句话介绍

一人即团队：用免费工具，从剧本到视频，全程零代码，10分钟生成1集短视频。

---

## 工作流架构

`
剧本(Markdown) → 分镜(AI生成) → AI生图(SD/ComfyUI) → TTS语音(edge-tts) → FFmpeg(合成)
`

---

## 核心工具（全部免费）

| 工具 | 用途 | 费用 |
|------|------|------|
| **Stable Diffusion WebUI** / ComfyUI | AI生图 | 免费开源 |
| **edge-tts** | 语音合成 | 免费 |
| **FFmpeg** | 视频合成 | 免费开源 |
| **Python** | 自动化脚本 | 免费开源 |

**总成本**: 0元（仅需电脑和显卡）

---

## 效果演示

### EP001《雨夜怀表》- 逆光而行

📺 **演示视频**：[待上传 - 视频重新生成中]

- **时长**: 1分51秒
- **分辨率**: 720×1280 (竖屏)

**视频结构**:
1. 雨夜废墟，主角蹲坐（8秒）
2. 怀表特写，芯片闪烁（10秒）
3. 全息投影，选择浮现（12秒）
4. 商业方案 vs 坚持方案（30秒）
5. 资方递合同（30秒）
6. 主角撕合同（30秒）
7. 资方冷笑离去（30秒）
8. 女主递伞（30秒）
9. 怀表芯片熄灭（30秒）
10. 主角独自前行（30秒）

> ⚠️ **注意**: AI生成图片可能存在内容偏差。请务必使用脚本中的NSFW安全过滤功能，并在使用前人工审核所有内容。

---

## 快速开始

### 1. 环境准备

\\\ash
# 安装 edge-tts
pip install edge-tts

# 安装 FFmpeg (Windows)
winget install Gyan.FFmpeg
\\\

### 2. 批量生图

\\\python
# 使用安全版脚本（含NSFW过滤）
python batch_generate_safe.py
\\\

### 3. 生成旁白

\\\ash
edge-tts --text \"旁白文本\" --voice zh-CN-XiaoxiaoNeural --write-media audio.mp3
\\\

### 4. 合成视频

\\\ash
ffmpeg -f concat -safe 0 -i concat.txt -i audio.mp3 -vf \"scale=720:1280\" output.mp4
\\\

---

## 项目结构

`
video_project/
├── 剧本/
│   └── 逆光而行_60集完整剧本.md
├── 单集制作/
│   ├── EP001_remake/
│   │   ├── 分镜脚本.md
│   │   ├── batch_generate_safe.py  # 安全版生成脚本
│   │   ├── generate_audio.py
│   │   ├── ffmpeg_compose.py
│   │   └── images/
│   └── output/
└── 发布包/
`

---

## 安全使用指南

⚠️ **重要**: AI生图可能产生不当内容，请遵循以下原则：

1. **使用安全脚本**: 请使用 atch_generate_safe.py 而非 atch_generate.py
2. **人工审核**: 生成后请务必检查每张图片
3. **负面提示词**: 已内置NSFW过滤关键词
4. **模型选择**: 推荐使用 RealisticVision、JuggernautXL 等较安全的模型

---

## 相关链接

- [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
- [edge-tts](https://github.com/rany2/edge-tts)
- [FFmpeg](https://ffmpeg.org/)

---

MIT License - 可自由使用、修改、分发。

*用AI赋能创作，让每个人都能成为导演。*
