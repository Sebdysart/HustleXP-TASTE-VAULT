// node run_local.js VIDEO OUT.json  — decodes to 320x180 gray at the file's own frame rate and measures every frame pair
const { execFileSync } = require('child_process');
const fs = require('fs');
const MM = require('./mm.js')();
const [src, out] = process.argv.slice(2);
const fps = eval(execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src]).toString().trim());
const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', src, '-vf', 'scale=320:180:flags=area,format=gray', '-f', 'rawvideo', '-'], { maxBuffer: 1 << 30 });
const N = raw.length / (320 * 180), rows = [];
let P = null;
for (let i = 0; i < N; i++) {
  const g = new Float32Array(320 * 180); for (let j = 0; j < g.length; j++) g[j] = raw[i * 320 * 180 + j];
  const C = MM.prep(g);
  if (P) { const m = MM.pair(P, C); rows.push([+(i / fps).toFixed(4), +m.diff.toFixed(2), +m.tx.toFixed(3), +m.ty.toFixed(3), +m.k.toFixed(5), +m.r.toFixed(5), m.n, m.used]); }
  P = C;
}
fs.writeFileSync(out, JSON.stringify({ src, fps, cols: ['t', 'diff', 'tx', 'ty', 'k', 'r', 'n', 'used'], rows }));
console.log('frames', N, 'fps', fps, 'pairs', rows.length);
