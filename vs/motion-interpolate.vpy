import vapoursynth as vs
from vapoursynth import core

core.num_threads = 8
clip = video_in

# 1. Force a frame rate if it's missing or variable
if container_fps > 0:
    clip = core.std.AssumeFPS(clip, fpsnum=int(container_fps * 1000), fpsden=1000)
else:
    clip = core.std.AssumeFPS(clip, fpsnum=24000, fpsden=1001)

# 2. Hardcoded Target (Change 60 to whatever you prefer)
target_fps = 60 

# 3. Motion Vector Analysis
sup = core.mv.Super(clip, pel=1)
bvec = core.mv.Analyse(sup, isb=True, blksize=16, overlap=2)
fvec = core.mv.Analyse(sup, isb=False, blksize=16, overlap=2)

# 4. Generate frames with a fixed numerator
clip = core.mv.FlowFPS(clip, sup, bvec, fvec, num=target_fps, den=1)

clip.set_output()
