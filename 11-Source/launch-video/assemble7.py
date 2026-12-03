"""v7: 60 fps; one cut (hard cuts, silent typing with only the Send), on the slowed clock,
Join film3 segments (-c copy), add the v3 sound at -14 LUFS / -1.5 dBTP (two-pass loudnorm), make preview copies and strip frames."""
import subprocess, json, os, re
def run(*a): subprocess.run(a, check=True)
def loud(src, dst):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', src, '-af', 'loudnorm=I=-14:TP=-2.4:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-2.4:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
    run('ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af + ',aresample=48000', '-c:a', 'aac', '-b:a', '192k', dst)
run('python3', 'music3.py', '/tmp/m7.wav', '1', '0', '1'); loud('/tmp/m7.wav', '/tmp/m7.m4a')
os.makedirs('out', exist_ok=True)
segs = ('v7s1', 'v7s2', 'v7s3', 'v7s4', 'v7s5', 'v7s6', 'v7s7')
open('/tmp/cat-v7.txt', 'w').write(''.join(f"file '{os.path.abspath('scenes/' + s)}.mp4'\n" for s in segs))
run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/tmp/cat-v7.txt', '-c', 'copy', '/tmp/v7-video.mp4')
final = 'out/hustlexp-launch-v7.mp4'
run('ffmpeg', '-v', 'error', '-y', '-i', '/tmp/v7-video.mp4', '-i', '/tmp/m7.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest', '-movflags', '+faststart', final)
run('ffmpeg', '-v', 'error', '-y', '-i', final, '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', 'preview/v7.mp4')
print('wrote', final)
for k, t in [('A', 1.55), ('B', 4.27), ('Z', 14.61), ('C', 17.4), ('D', 21.39), ('N', 25.67), ('E', 29.0), ('F', 32.7)]:
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', 'out/hustlexp-launch-v7.mp4', '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '4', f'preview/frames/v7-{k}.jpg')
print('frames done')
