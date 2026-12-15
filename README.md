# Video Replicate Lab（视频复刻实验室）

一个 Muse Skill：丢参考视频或链接，自动量硬数据找切点，按画面分流写母版提示词，本机 ComfyUI 首尾帧分段生成长视频，拼接放大交付。

## 方法
1. 量硬数据：ffprobe/ffmpeg 量时长帧率、抽拼图、找场景切点候选（`scripts/measure.py`）
2. 读坐标和真瑕疵：提示词写百分比和秒数，不写氛围感
3. 按画面分流：微生理 / 强动词 / 硬切点三类
4. 生成：长视频默认本机 ComfyUI MiniMax H3 首尾帧接力，云端做 10 秒单条
5. 拼接放大：ffmpeg 拼接，RelayVSR 超分

## 安装
把本目录放进 Muse 自定义技能目录，重启后说「复刻这个视频」即可触发。

## 依赖
ffmpeg、ffprobe；本机路线需 ComfyUI + MiniMax H3 FL2VA + RelayVSR。

MIT License
