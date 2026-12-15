"""Produce le istruzioni per il generatore e verifica il montaggio locale."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1] / 'skills/regia'
LAYERS = ('subject','setting','materials','composition','light','style','palette','camera')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, obj):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, indent=2, ensure_ascii=False)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def filled(strings):
    require(all(isinstance(x,str) and x.strip() for x in strings), 'Testo vuoto')


def visual_sources():
    # Keep historical eight-blob receipts comparable, verifying the entire distribution.
    bundle = read(SKILL / 'upstream.json')['files']
    sources = read(SKILL / 'uppify.json')
    require(all(bundle.get(k) == v for k,v in sources.items()), 'Indice Uppify incoerente')
    for name, blob in bundle.items():
        path = SKILL.parent / 'ai-visual-prompting' / name
        data = path.read_bytes()
        require(hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest() == blob,
                f'Fonte Uppify diversa: {name}')
    return sources


def compile_plan(plan):
    sources = visual_sources()
    layers, frames = plan['layers'], plan['frames']
    require(len(plan['decisions']) == 7 and isinstance(plan['decisions'],list),
            'Documentare i sette capitoli')
    filled([plan['goal'],plan['gesture'],plan['avoid'],*plan['decisions'],*[layers[k] for k in LAYERS]])
    require(len(frames) >= 3, 'Servono almeno tre pose')
    times = [f['at'] for f in frames]
    require(all(type(t) in (float,int) and 0 <= t <= 1 for t in times)
            and times[0] == 0 and times[-1] == 1 and times == sorted(set(times)),
            'Tempi strettamente crescenti da 0 a 1')
    if 'prompt_agent' in plan:
        filled([plan['prompt_agent'],*[f.get('prompt') for f in frames]])
        require(len({f['prompt'].strip() for f in frames})==len(frames), 'Prompt di posa ripetuto')
    result = []
    actions = set()
    for i, frame in enumerate(frames):
        filled([frame['action'],frame['check']])
        action = ' '.join(frame['action'].casefold().split())
        require(action not in actions, 'Posa ripetuta')
        actions.add(action)
        prefix = ('Modifica la foto iniziale allegata. ' + plan['edit']
                  if i else 'Genera una singola fotografia.')
        filled([plan['edit']])
        prompt = ' '.join([prefix,layers['subject'],frame['action'],
                           *[layers[k] for k in LAYERS[1:]],plan['avoid']])
        if 'prompt_agent' in plan:
            prompt=frame['prompt']
        result.append(dict(number=i,at=frame['at'],prompt=prompt,check=frame['check'],
                           reference=0 if i else None))
    return dict(sources=sources,plan=plan,frames=result)


def load(root):
    book = read(root/'prompt.json')
    require(book == compile_plan(book['plan']), 'Prompt alterati, crea una nuova prova')
    return book


def check_image(path):
    require(path.is_file() and not path.is_symlink(), 'Immagine assente o simbolica')
    cmd=['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,width,height',
         '-of','json',str(path.resolve())]
    stream = json.loads(subprocess.check_output(cmd,timeout=20))['streams'][0]
    require(stream['codec_name']=='png' and min(stream['width'],stream['height'])>0,'PNG richiesto')
    return [stream['width'],stream['height']]


def inspect(root, limit=None):
    book = load(root)
    rows = []
    for frame in book['frames'][:limit]:
        i=frame['number']
        image=root/f'{i:04}.png'
        record=read(image.with_suffix('.json'))
        require(record['number']==i and record['plan']==sha(root/'prompt.json') and
                record['image']==sha(image) and record['size']==check_image(image),
                f'Fotogramma {i} o piano cambiato')
        require(record['reference']==(rows[0]['image'] if i else None),'Riferimento cambiato')
        require(not i or rows[0]['size']==record['size'],'Dimensioni incoerenti')
        require(record['image'] not in {r['image'] for r in rows}, 'Immagine duplicata')
        filled([record['tool'],record['review']])
        rows.append(record)
    return rows


def accept(root,i,source,tool,review):
    filled([tool,review])
    book=load(root)
    require(0<=i<len(book['frames']), 'Indice fuori piano')
    previous=inspect(root,i)
    size=check_image(source)
    require(not i or previous[0]['size']==size,'Dimensioni incoerenti')
    require(sha(source) not in {r['image'] for r in previous},'Immagine duplicata')
    target=root/f'{i:04}.png'
    require(not target.exists() and not target.with_suffix('.json').exists(),'Posa già registrata')
    record=dict(number=i,plan=sha(root/'prompt.json'),image=sha(source),size=size,
                reference=previous[0]['image'] if i else None,tool=tool,review=review)
    with target.open('xb') as f:
        f.write(source.read_bytes())
    write(target.with_suffix('.json'),record)
    return record


def build(root,dest):
    rows=inspect(root)
    frames=load(root)['frames']
    dest.mkdir(parents=True,exist_ok=False)
    for r in rows:
        shutil.copyfile(root/f"{r['number']:04}.png",dest/f"{r['number']:04}.png")
    shutil.copyfile(SKILL/'sequenza.js',dest/'sequenza.js')
    times=[f['at'] for f in frames]
    (dest/'tempi.js').write_text('window.tempiControcampo = '+json.dumps(times)+';\n')
    return dict(times=times,size=rows[0]['size'])


def cli():
    p=argparse.ArgumentParser(description=__doc__)
    subs=p.add_subparsers(dest='op',required=True)
    for op in ('plan','accept','check','build'):
        s=subs.add_parser(op)
        s.add_argument('root',type=Path)
        if op=='plan': s.add_argument('source',type=Path)
        if op=='build': s.add_argument('dest',type=Path)
        if op=='accept':
            s.add_argument('number',type=int)
            s.add_argument('image',type=Path)
            s.add_argument('tool')
            s.add_argument('review')
    a=p.parse_args()
    if a.op=='plan':
        source=read(a.source)
        require(source.get('prompt_agent'), 'Per nuovi piani servono prompt_agent e prompt per ogni posa')
        book=compile_plan(source)
        a.root.mkdir(parents=True,exist_ok=False)
        write(a.root/'prompt.json',book)
        return dict(prompts=len(book['frames']))
    if a.op=='accept': return accept(a.root,a.number,a.image,a.tool,a.review)
    if a.op=='build': return build(a.root,a.dest)
    return inspect(a.root)


if __name__=='__main__':
    try:
        print(json.dumps(cli(),ensure_ascii=False))
    except (ValueError,TypeError,KeyError,IndexError,OSError,subprocess.SubprocessError) as error:
        sys.exit(f'Sequenza non valida: {error}')
