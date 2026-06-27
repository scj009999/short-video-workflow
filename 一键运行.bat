@echo off
chcp 65001 >nul
echo ==========================================
echo  零代码短视频生产工作流 - 一键运行
echo ==========================================
echo.

REM 检查依赖
echo [1/4] 检查依赖...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: Python 未安装
    exit /b 1
)

echo [2/4] 生成旁白音频...
edge-tts --text "雨砸铁皮顶。林砚蹲在泥水边，图纸泡烂。手机弹出：银行催收，医院病危。他摸出父亲旧怀表，指尖触表——表盖弹开，无指针，只有微型芯片闪烁。轨迹偏离。协议待激活。确认，或拒绝。投影浮现：一，资方兜底，债务清零。二，死磕厂房，成功率零点七。陈默撑伞递合同：签了，烂摊子我平。林砚看图纸折痕，沉默。撕投影合同：零点七也是命。陈默冷笑离去。苏瓷递黑伞，退半步。无对话，只有雨声。林砚看向怀表——芯片熄灭。路标只指方向，人得自己走。" --voice zh-CN-XiaoxiaoNeural --write-media audio\narration_full.mp3

echo [3/4] 合成视频...
set FFMPEG=C:\Users\cj\AppData\Local\Temp\WinGet\defaultState\Gyan.FFmpeg.8.1.1\extracted\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe

"%FFMPEG%" -y -f concat -safe 0 -i concat.txt -i audio\narration_full.mp3 -vf "scale=720:1280:force_original_aspect_ratio=decrease,pad=720:1280:(ow-iw)/2:(oh-ih)/2,format=yuv420p" -c:v libx264 -pix_fmt yuv420p -r 24 -c:a aac -b:a 128k -shortest "output\EP001_一键生成.mp4"

echo [4/4] 完成!
echo.
echo 输出: output\EP001_一键生成.mp4
pause
