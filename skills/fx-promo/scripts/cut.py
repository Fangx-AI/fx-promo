"""Local straight-cut assembly, explicit trim and framing. Python 3.9+, ffmpeg and ffprobe."""
import json, math, sys, subprocess as sp
from pathlib import Path

def check(ok,msg):
    if not ok:
        raise SystemExit(msg)

def probe(file):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,duration:format=duration','-of','json',str(file)]))

def main():
    check(len(sys.argv)==3,'python cut.py edit.json new.mp4')
    spec=Path(sys.argv[1]).resolve()
    data=json.loads(spec.read_text(encoding='utf-8-sig'))
    out=Path(sys.argv[2]).resolve()
    check(not out.exists() and out.suffix.lower()=='.mp4','Choose an unused MP4 path')
    w,h=data.get('size',[1920,1080])
    fps=data.get('fps',30)
    check(all(type(n) is int and n>0 for n in [w,h,fps]) and w%2==h%2==0,'Need positive fps and even dimensions')
    cmd=['ffmpeg','-loglevel','error','-n']
    filters=[]
    total=0
    shots=data['shots']
    check(shots,'No shots')
    for i,shot in enumerate(shots):
        src=(spec.parent/shot['src']).resolve(strict=True)
        image=src.suffix.lower() in ('.png','.jpg','.jpeg','.webp','.bmp')
        start=float(shot.get('in',0))
        frames=shot.get('frames')
        check(type(frames) is int and frames>0,'frames must be a positive integer')
        check(math.isfinite(start) and start>=0,'Invalid shot time')
        total+=frames
        if image:
            check(start==0,'Images start at 0')
            cmd+=['-loop','1','-framerate',str(fps)]
        else:
            meta=probe(src)
            track=next((s for s in meta['streams'] if s['codec_type']=='video'),None)
            check(track is not None,'Missing video '+src.name)
            duration=track.get('duration') or meta['format'].get('duration')
            if duration: check(start+frames/fps<=float(duration)+.001,'Trim exceeds '+src.name)
            cmd+=['-ss',str(start)]
        cmd+=['-t',str(frames/fps),'-i',str(src)]
        fit=shot.get('fit','contain')
        check(fit in ('contain','cover'),'fit must be cover or contain')
        scale=('increase,crop=' if fit=='cover' else 'decrease,pad=')+f'{w}:{h}:(iw-ow)/2:(ih-oh)/2'
        if fit=='contain': scale=scale.replace('(iw-ow)/2:(ih-oh)/2','(ow-iw)/2:(oh-ih)/2')
        filters.append(f'[{i}:v]fps={fps},scale={w}:{h}:force_original_aspect_ratio={scale},setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.1,trim=end_frame={frames},setpts=PTS-STARTPTS[v{i}]')
    filters.append(''.join(f'[v{i}]' for i in range(len(shots)))+f'concat=n={len(shots)}:v=1:a=0[vid]')
    audio=[]
    if data.get('music'):
        cmd+=['-i',str((spec.parent/data['music']).resolve(strict=True))]
        fade=min(.45,total/fps/2)
        audio=['-map',f'{len(shots)}:a:0','-af',f'apad,afade=t=out:st={total/fps-fade}:d={fade}','-c:a','aac','-b:a','192k']
    cmd+=['-filter_complex',';'.join(filters),'-map','[vid]',*audio,'-t',str(total/fps),'-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
    sp.run(cmd,check=True)
    actual=int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(out)]))
    check(actual==total,f'Expected {total} frames, got {actual}. Check input timing.')
    print(f'{out.name}: {total} frames, {total/fps:.3f}s')
if __name__=='__main__': main()
