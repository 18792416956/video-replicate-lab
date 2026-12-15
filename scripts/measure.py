#!/usr/bin/env python3
"""量参考视频硬数据：时长/分辨率/帧率/音频，抽关键帧拼图，找场景切点候选。"""
import subprocess, sys, json
from pathlib import Path
src = Path(sys.argv[1]); out = Path(sys.argv[2]) if len(sys.argv)>2 else src.parent/(src.stem+"-measure")
out.mkdir(parents=True, exist_ok=True)
probe = subprocess.check_output(["ffprobe","-v","error","-show_entries","stream=codec_type,width,height,r_frame_rate","-show_entries","format=duration","-of","json",str(src)])
info = json.loads(probe); dur = float(info["format"]["duration"])
print(json.dumps(info, ensure_ascii=False))
# 每秒抽一帧拼图
subprocess.run(["ffmpeg","-y","-v","error","-i",str(src),"-vf","fps=1,scale=180:-1,tile=6x6","-frames:v","1",str(out/"contact.jpg")],check=True)
# 场景变化检测，找硬切点候选
r = subprocess.run(["ffmpeg","-i",str(src),"-vf","select='gt(scene,0.35)',showinfo","-vsync","vfr","-f","null","-"],capture_output=True,text=True)
times=[]
for line in r.stderr.splitlines():
    if "showinfo" in line and "pts_time" in line:
        for tok in line.split():
            if tok.startswith("pts_time:"): times.append(float(tok.split(":")[1]))
print("scene_cut_candidates:", [round(t,2) for t in times])
print("duration:", round(dur,2), "contact:", out/"contact.jpg")
