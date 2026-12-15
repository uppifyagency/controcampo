#!/usr/bin/env python3
"""Read only local film takes, report timestamps and extract a contact sheet for a real judge."""
import argparse, hashlib, json, statistics, subprocess
from pathlib import Path

def run(*args):
    return subprocess.check_output(args, timeout=90)

def analyse(src, dst):
    src = src.resolve(strict=True)
    if not src.is_file() or src.suffix.lower() not in {'.mp4','.webm','.mov'}:
        raise ValueError('Richiesto filmato locale')
    if src.stat().st_size > 128*1024**2:
        raise ValueError('Preparare un estratto locale sotto 128 MiB')
    before = hashlib.sha256(src.read_bytes()).hexdigest()
    info = json.loads(run('ffprobe','-v','error','-protocol_whitelist','file','-select_streams','v:0',
                          '-show_entries','stream=width,height:format=duration:frame=best_effort_timestamp_time',
                          '-of','json',str(src)))
    seconds = float(info['format']['duration'])
    if not 0 < seconds <= 60:
        raise ValueError('Durata ammessa per il provino 0–60 secondi')
    times = [float(f['best_effort_timestamp_time']) for f in info['frames'] if 'best_effort_timestamp_time' in f]
    if len(times)<2:
        raise ValueError('Mancano i tempi dei frame')
    gaps = [(round((b-a)*1000,3),a) for a,b in zip(times,times[1:])]
    dst.mkdir(mode=0o700,parents=True,exist_ok=False)
    run('ffmpeg','-loglevel','error','-nostdin','-threads','2','-protocol_whitelist','file','-i',str(src),
        '-vf',f'fps={12/seconds:.8f},scale=420:-2,tile=3x4','-frames:v','1','-q:v','2',str(dst/'frames.jpg'))
    if not (dst/'frames.jpg').is_file() or hashlib.sha256(src.read_bytes()).hexdigest()!=before:
        raise RuntimeError('Provino assente o filmato cambiato')
    result={'sha256':before,'stream':info['streams'][0],'seconds':seconds,'frames':len(times),
            'median_interval_ms':statistics.median(v for v,_ in gaps),
            'longest_intervals':[dict(at_s=t,interval_ms=v) for v,t in sorted(gaps,reverse=True)[:6]],
            'note':'Tempi di presentazione del file. I duplicati possono nascondere stalli. Non sono fps del browser né un giudizio estetico.'}
    (dst/'timing.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('film',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    analyse(a.film,a.output)
