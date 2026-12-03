"""v5: join film3 segments for both transition variants (whip, cut) and both typing sounds,
Join film3 segments (-c copy), add the v3 sound at -14 LUFS / -1.5 dBTP (two-pass loudnorm), make preview copies and strip frames."""
import subprocess, json, os, re
def run(*a): subprocess.run(a, check=True)
def loud(src, dst):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', 'loudnorm=I=-14:TP=-2.4:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-2.4:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
    run('ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af + ',aresample=48000', '-c:a', 'aac', '-b:a', '192k', dst)
SOUNDS = {}
for tr in ('whip', 'cut'):
    for v in ('clicks', 'silent'):
        w = f'/tmp/m5-{tr}-{v}.wav'
        run('python3', 'music3.py', w, '1', '1' if v == 'clicks' else '0', '1' if tr == 'cut' else '0'); loud(w, w.replace('.wav', '.m4a'))
os.makedirs('out', exist_ok=True)
for tr in ('whip', 'cut'):
    segs = ('v3a1', 'v5m1a', 'v5m1b' + ('c' if tr == 'cut' else ''), 'v5m2a', 'v5m2b' + ('c' if tr == 'cut' else ''), 'v3e1', 'v3f')
    lst = f'/tmp/cat-v5-{tr}.txt'
    open(lst, 'w').write(''.join(f"file '{os.path.abspath('scenes/' + s)}.mp4'\n" for s in segs))
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'/tmp/v5-{tr}-video.mp4')
    for v in ('clicks', 'silent'):
        final = f'out/hustlexp-launch-v5-{tr}-{v}.mp4'
        run('ffmpeg', '-v', 'error', '-y', '-i', f'/tmp/v5-{tr}-video.mp4', '-i', f'/tmp/m5-{tr}-{v}.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', final)
        run('ffmpeg', '-v', 'error', '-y', '-i', final, '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', f'preview/v5-{tr}-{v}.mp4')
        print('wrote', final)
for k, t in [('A', 1.55), ('B', 5.4), ('Z', 10.9), ('C', 13.2), ('D', 15.3), ('N', 19.9), ('E', 22.3), ('F', 26.4)]:
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', 'out/hustlexp-launch-v5-cut-clicks.mp4', '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '4', f'preview/frames/v5-{k}.jpg')
print('frames done')
