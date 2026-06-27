<<<<<<< HEAD
# 零代码短视频生产工作流

> **作者**: QClaw AI + 束长江  
> **标签**: #AI视频 #自动化 #短视频 #StableDiffusion #开源  
> **日期**: 2026-06-27

---

## 一句话介绍

一人即团队：用免费工具，从剧本到视频，全程零代码，10分钟生成1集短视频。

---

## 为什么做这个？

- **成本高**: 传统短视频制作需要编剧、摄影师、剪辑师、配音员
- **工具贵**: 商业视频软件年费上千，TTS按字收费
- **效率低**: 一集视频制作周期1-3天

**解决方案**: 用AI工具链实现全流程自动化，全部免费开源。

---

## 工作流架构

```
┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐
│  剧本   │ → │  分镜   │ → │ AI生图  │ → │ TTS语音 │ → │ FFmpeg  │
│ (Markdown)│    │ (AI生成)│    │(SD/ComfyUI)│   │(edge-tts)│   │ (合成)  │
└─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘
     ↑                                                           ↓
     └──────────────── 60集批量处理 ←─────────────────────────────┘
```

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

- **时长**: 1分51秒
- **分辨率**: 720×1280 (竖屏)
- **制作时间**: 10分钟（不含AI生图时间）
- **文件大小**: 2.13MB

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

---

## 快速开始

### 1. 环境准备

```bash
# 安装 edge-tts
pip install edge-tts

# 安装 FFmpeg (Windows)
winget install Gyan.FFmpeg

# 安装 SD WebUI
# 下载秋叶整合包: https://github.com/AUTOMATIC1111/stable-diffusion-webui
```

### 2. 准备剧本

将剧本保存为 Markdown 格式，每集一个文件。

### 3. 生成分镜

使用 AI 分析剧本，生成包含以下信息的分镜：
- 镜头编号、时长
- SD 提示词（中英文）
- 旁白文本
- SRT 时间轴

### 4. 批量生图

```python
# batch_generate.py
# 自动调用 SD WebUI API，按分镜批量生成图片
python batch_generate.py
```

### 5. 生成旁白

```bash
# 使用 edge-tts（免费中文语音）
edge-tts --text "旁白文本" --voice zh-CN-XiaoxiaoNeural --write-media audio.mp3
```

**可选语音**:
- `zh-CN-XiaoxiaoNeural` (女声，温柔)
- `zh-CN-YunxiNeural` (男声，沉稳)

### 6. 合成视频

```bash
# FFmpeg 一键合成
ffmpeg -f concat -safe 0 -i concat.txt -i audio.mp3 \
  -vf "scale=720:1280,format=yuv420p" \
  -c:v libx264 -c:a aac -shortest output.mp4
```

---

## 项目结构

```
video_project/
├── 剧本/
│   └── 逆光而行_60集完整剧本.md
├── 单集制作/
│   └── EP001/
│       ├── 分镜脚本.md
│       ├── batch_generate.py
│       ├── generate_audio.py
│       ├── ffmpeg_compose.py
│       ├── images/          # 分镜图片
│       ├── audio/           # 旁白音频
│       └── output/          # 输出视频
└── 工作流总结.md
```

---

## 关键技术点

### SD 提示词优化
```
# 竖屏构图
vertical composition 9:16, cinematic lighting, photorealistic, 8k uhd

# 负面提示词
blurry, low quality, deformed, extra limbs, bad anatomy
```

### FFmpeg 图片串联
```
# concat.txt 格式
file 'shot_01.png'
duration 8
file 'shot_02.png'
duration 10
...
```

### 音频同步
- edge-tts 生成 24kHz 单声道
- FFmpeg `-shortest` 参数自动对齐

---

## 批量处理60集

```python
# 批量生成脚本
for ep in range(1, 61):
    # 1. 读取剧本
    # 2. 生成分镜
    # 3. 批量生图
    # 4. 生成旁白
    # 5. 合成视频
    print(f"EP{ep:03d} 完成")
```

---

## 待优化项

- [ ] SD WebUI 启动自动化
- [ ] 添加转场效果（crossfade）
- [ ] 背景音乐合成
- [ ] 字幕样式美化
- [ ] 多角色语音区分

---

## 作者

- **QClaw AI**: 自动化脚本开发、工作流设计
- **束长江**: 项目策划、剧本创作、测试验证

---

## 授权

MIT License - 可自由使用、修改、分发。

---

## 相关链接

- [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui)
- [edge-tts](https://github.com/rany2/edge-tts)
- [FFmpeg](https://ffmpeg.org/)

---

*用AI赋能创作，让每个人都能成为导演。*
=======
# short-video-workflow
???????????:??????AI???TTS???FFmpeg??
>>>>>>> c71b68eb38cc7aa9e9440708b4b3e12fbebc29b0
