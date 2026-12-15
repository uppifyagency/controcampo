"""Registro privato della direzione visiva. I prompt appartengono allo specialista."""
import argparse
import subprocess
import hashlib
import json
from pathlib import Path
import re
import sys
from sequenza import SKILL, read, require, filled, write, sha, check_image

TYPES = ('moodboard','storyboard','brand','hero','section','detail','mobile','texture')
PRIVATE = {'moodboard','storyboard'}
RASTER = {'.png','.jpg','.jpeg','.avif','.webp','.gif'}


def template():
    return dict(direction='', audience='', anchors='', palette='', sections=[],
                items=[dict(id=k,kind=k,section='',purpose='',check='',agent='',
                            chapters=[],reference=None,transparent=False)
                       for k in ('moodboard','storyboard','brand','hero','section')],
                omitted={}, supplied={})


def sources():
    from sequenza import visual_sources
    return visual_sources()


def prepare(root):
    plan=read(root/'brief.json')
    filled([plan['direction'],plan['audience'],plan['anchors'],plan['palette']])
    require(isinstance(plan['sections'],list) and plan['sections'],'Mappa delle sezioni assente')
    filled(plan['sections'])
    kinds=set()
    jobs={}
    seen=set()
    for item in plan['items']:
        key=item['id']
        require(re.fullmatch(r'[a-z0-9][a-z0-9_-]*',key) and key not in jobs,'ID non valido o duplicato')
        require(item['kind'] in TYPES and item['section'] in plan['sections'],'Tipo o sezione sconosciuta')
        require(item['reference'] is None or item['reference'] in jobs,'Riferimento non ancora pianificato')
        require(isinstance(item['transparent'],bool),'Indica se serve trasparenza')
        filled([item['purpose'],item['check'],item['agent']])
        chapters=item['chapters']
        require(isinstance(chapters,list) and chapters and all(type(x) is int and 1<=x<=7 for x in chapters),
                'Capitoli della skill mancanti')
        prompt=(root/(key+'.txt')).read_bytes().decode('utf-8').rstrip('\r\n')
        filled([prompt])
        require(prompt not in seen,'Prompt identici per asset diversi')
        seen.add(prompt)
        kinds.add(item['kind'])
        jobs[key]=dict(prompt=prompt,sha256=hashlib.sha256(prompt.encode()).hexdigest())
    for k in ('moodboard','storyboard','brand','hero','section'):
        if k not in kinds: filled([plan['omitted'].get(k)])
    for path,source in plan['supplied'].items():
        filled([path,source['origin']])
        require(re.fullmatch(r'[0-9a-f]{64}',source['sha256']), 'Hash sorgente non valido')
    return dict(brief=plan,skill=sources(),prompts=jobs)


def load(root):
    book=read(root/'book.json')
    require(book==prepare(root),'Brief o prompt cambiati. Apri una nuova revisione')
    return book


def request(root,key):
    book=load(root)
    job=next((x for x in book['brief']['items'] if x['id']==key),None)
    require(job is not None,'Asset sconosciuto')
    ref=job['reference']
    req=dict(prompt=book['prompts'][key]['prompt'],transparent_background=job['transparent'])
    if ref:
        inspect_one(root,book,ref)
        req['referenced_image_paths']=[str((root/(ref+'.png')).resolve())]
    return req


def inspect_one(root,book,key):
    path=root/(key+'.png')
    row=read(root/(key+'.receipt.json'))
    job=next(x for x in book['brief']['items'] if x['id']==key)
    require(row['book']==sha(root/'book.json') and row['id']==key and
            row['image']==sha(path) and row['prompt']==book['prompts'][key]['sha256'],
            'Ricevuta o immagine cambiata: '+key)
    require(row['reference']==(sha(root/(job['reference']+'.png')) if job['reference'] else None),
            'Riferimento visivo cambiato')
    require(row['size']==check_image(path),'Dimensioni diverse')
    filled([row['tool'],row['review']])
    if job['transparent']:
        from PIL import Image
        with Image.open(path) as im:
            lo,hi=im.convert('RGBA').getchannel('A').getextrema()
            require(lo<255 and hi>0,'Trasparenza assente o asset vuoto')
    return row


def accept(root,key,image,tool,review):
    req=request(root,key)
    filled([tool,review])
    dest=root/(key+'.png')
    receipt=root/(key+'.receipt.json')
    require(not dest.exists() and not receipt.exists(),'Asset già acquisito')
    ref=req.get('referenced_image_paths')
    row=dict(id=key,image=sha(image),size=check_image(image),tool=tool,review=review,
             prompt=hashlib.sha256(req['prompt'].encode()).hexdigest(),book=sha(root/'book.json'),
             reference=sha(Path(ref[0])) if ref else None)
    if req['transparent_background']:
        from PIL import Image
        with Image.open(image) as im:
            lo,hi=im.convert('RGBA').getchannel('A').getextrema()
            require(lo<255 and hi>0,'Trasparenza assente o asset vuoto')
    with dest.open('xb') as f: f.write(image.read_bytes())
    write(receipt,row)
    return inspect_one(root,load(root),key)


def webp(root,key,width,quality):
    book=load(root)
    job=next((x for x in book['brief']['items'] if x['id']==key),None)
    require(job and job['kind'] not in PRIVATE,'Asset non esportabile')
    row=inspect_one(root,book,key)
    require(type(width) is int and 0<width<=row['size'][0] and
            type(quality) is int and 1<=quality<=100,'Dimensioni o qualità non valide')
    return subprocess.run(['cwebp','-quiet','-q',str(quality),'-resize',str(width),'0',
                           str((root/(key+'.png')).resolve()),'-o','-'],
                          check=True,stdout=subprocess.PIPE).stdout


def export_webp(root,key,dest,width,quality):
    require(dest.suffix=='.webp','Usa estensione .webp')
    data=webp(root,key,width,quality)
    receipt=root/(hashlib.sha256(data).hexdigest()+'.webp.json')
    require(not receipt.exists(),'Variante già registrata')
    with dest.open('xb') as f: f.write(data)
    row=dict(key=key,width=width,quality=quality,source=sha(root/(key+'.png')))
    write(receipt,row)
    return row


def inspect(root,site=None,frames=()):
    book=load(root)
    records={}
    hidden=set()
    for job in book['brief']['items']:
        row=inspect_one(root,book,job['id'])
        require(row['image'] not in records,'Stesso file per asset distinti')
        records[row['image']]=job['id']
        if job['kind'] in PRIVATE: hidden.add(row['image'])
    if site:
        supplied=book['brief']['supplied']
        private_files={sha(p) for p in root.iterdir() if p.is_file() and p.suffix in ('.txt','.json')}
        for f in site.rglob('*'):
            if not f.is_file(): continue
            name=f.relative_to(site).as_posix()
            h=sha(f)
            require(h not in private_files and h not in hidden and h not in {v['sha256'] for v in book['prompts'].values()},
                    'Materiale privato nel sito: '+name)
            if f.suffix.lower() in RASTER:
                variant=root/(h+'.webp.json')
                if f.suffix=='.webp' and variant.exists():
                    row=read(variant)
                    require(row['source'] in records and records[row['source']]==row['key'],
                            'Sorgente variante cambiata')
                    require(webp(root,row['key'],row['width'],row['quality'])==f.read_bytes(),
                            'Variante non riproducibile')
                    continue
                require(h in records or h in frames or supplied.get(name,{}).get("sha256")==h,'Immagine senza provenienza: '+name)
    return {'assets':list(records.values()),'sections':book['brief']['sections']}


def cli():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='action',required=True)
    sub.add_parser('form')
    variant=sub.add_parser('webp')
    variant.add_argument('root',type=Path)
    variant.add_argument('key')
    variant.add_argument('dest',type=Path)
    variant.add_argument('width',type=int)
    variant.add_argument('quality',type=int)
    for name in ('prepare','request','accept','check'):
        a=sub.add_parser(name)
        a.add_argument('root',type=Path)
        if name in ('request','accept'): a.add_argument('key')
        if name=='accept':
            a.add_argument('image',type=Path)
            a.add_argument('tool')
            a.add_argument('review')
        if name=='check': a.add_argument('--site',type=Path)
    a=p.parse_args()
    if a.action=='webp': return export_webp(a.root,a.key,a.dest,a.width,a.quality)
    if a.action=='form': return template()
    if a.action=='prepare':
        obj=prepare(a.root)
        write(a.root/'book.json',obj)
        return list(obj['prompts'])
    if a.action=='request': return request(a.root,a.key)
    if a.action=='accept': return accept(a.root,a.key,a.image,a.tool,a.review)
    return inspect(a.root,a.site)


if __name__=='__main__':
    try: print(json.dumps(cli(),ensure_ascii=False,indent=2))
    except (ValueError,TypeError,KeyError,OSError,subprocess.CalledProcessError) as exc: sys.exit(f'Studio: {exc}')
