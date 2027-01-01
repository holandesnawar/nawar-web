# Build lip-synced, joined sources for M8: .raw/m8-src/m8lN.mp4 + m8lN.scribe.json
import json, subprocess, sys
R = '/home/user/nawar-web/video/clases/.raw/'
D = {'les1':.25,'les2.1':.40,'les2.2':.37,'les3':.36,'les4.1':.22,'les4.2':.22,'les5.1':.33,'les5.2':.33,'les6.1':.20,'les6.2':.22}
# Picture shift per part, in frames (positive = delay the picture), from the frame-by-frame lip-sync audit of the first
# rebuild (offsets measured on bilabial events). The raws were in sync once the audio stream's start_time (~0.16 s in
# les1/2.x/3/5.1) is honoured; this build drops it, hence these values. les2.1 has a recording cut at raw 189.00 (scene change) after
# which the picture is another ~0.6 s late, so it is split there (output-time boundary 189.00 + 8/30).
VSEG = {'les1': [(None, 6)], 'les2.1': [(189.00 + 8/30, 8), (None, -11)], 'les2.2': [(None, -12)], 'les3': [(None, 6)],
        'les4.1': [(None, 6)], 'les4.2': [(None, 6)], 'les5.1': [(None, 5)], 'les5.2': [(None, 11)],
        'les6.1': [(None, 5)], 'les6.2': [(None, 6)]}
def vchain(i, p, d):
    """filter lines producing [v{i}] (length d) from input i with the picture shifted per VSEG"""
    segs, lines, A = VSEG[p], [], 0.0
    base = f'[{i}:v]fps=30,scale=1280:720:flags=lanczos,setsar=1'
    if len(segs) > 1: lines.append(base + f',split={len(segs)}' + ''.join(f'[s{i}_{k}]' for k in range(len(segs))))
    outs = []
    for k, (B, n) in enumerate(segs):
        B = d if B is None else B; sh = n / 30; r0, r1 = A - sh, B - sh
        src = f'[s{i}_{k}]' if len(segs) > 1 else base.replace(f'[{i}:v]', f'[{i}:v]') 
        pre = max(0, round(-r0*30)); post = max(0, round((r1 - d)*30))
        chain = (src if len(segs) > 1 else base) + ('' if len(segs) > 1 else '') 
        f = (f'{src}' if len(segs) > 1 else base) + f',trim=start={max(0, r0):.4f}:end={min(d, r1):.4f},setpts=PTS-STARTPTS'
        if len(segs) > 1: f = f'{src}trim=start={max(0, r0):.4f}:end={min(d, r1):.4f},setpts=PTS-STARTPTS'
        if pre: f += f',tpad=start={pre}:start_mode=clone'
        if post: f += f',tpad=stop={post}:stop_mode=clone'
        f += f',trim=0:{B - A:.4f},setpts=PTS-STARTPTS[v{i}_{k}]'
        lines.append(f); outs.append(f'[v{i}_{k}]'); A = B
    lines.append(''.join(outs) + (f'concat=n={len(outs)}:v=1:a=0[v{i}]' if len(outs) > 1 else f'null[v{i}]'))
    return lines
LES = {1:['les1'],2:['les2.1','les2.2'],3:['les3'],4:['les4.1','les4.2'],5:['les5.1','les5.2'],6:['les6.1','les6.2']}
def vdur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','format=duration','-of','csv=p=0',f]).decode())
n = int(sys.argv[1]); parts = LES[n]
args, fc, words, off = [], [], [], 0.0
for i,p in enumerate(parts):
    f = R+'m8-bruto/'+p+'.mp4'; d = vdur(f); args += ['-i', f]
    fc += vchain(i, p, d)
    fc.append(f'[{i}:a]aresample=48000,adelay={int(D[p]*1000)}:all=1,apad,atrim=0:{d:.3f},asetpts=PTS-STARTPTS[a{i}]')
    for w in json.load(open(R+'m8-bruto/'+p+'.scribe.json'))['words']:
        w = dict(w)
        for k in ('start','end'):
            if w.get(k) is not None: w[k] = round(w[k] + D[p] + off, 3)
        words.append(w)
    off += d
fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=1:a=1[v][a]')
out = R+f'm8-src/m8l{n}.mp4'
subprocess.check_call(['ffmpeg','-nostdin','-loglevel','error','-y',*args,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]',
  '-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le',out.replace('.mp4','.mov')])
import os; os.replace(out.replace('.mp4','.mov'), out.replace('.mp4','.mov'))
json.dump({'text':' '.join(w.get('text','') for w in words if w.get('type')=='word'),'words':words,'parts':[{'file':p,'delay':D[p]} for p in parts]},
          open(R+f'm8-src/m8l{n}.scribe.json','w'), ensure_ascii=False)
print(n, 'ok', round(off,2), 's')
