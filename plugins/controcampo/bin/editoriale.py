"""Scelta editoriale e confronto di due testi, separati dal voto sul sito."""
import re
from collections import Counter
from statistics import median
import testi

ROUTES = ('editorial', 'poetic', 'commercial', 'conceptual')
CRITERIA = ('originality', 'recall', 'specificity', 'clarity')
ROLES = ('voce', 'gesto', 'chiarezza')
OPTIONS = ('A', 'B')
INSTRUCTION = re.compile(r'^(scorri|clicca|fai clic|premi|tocca|trascina|sposta il cursore|swipe|scroll|click|tap|drag)\b',re.I)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate(row):
    titles = [testi.norm(row[k]).casefold().rstrip(' .!?…') for k in ROUTES]
    check(len(set(titles)) == 4 and all(titles), 'Servono quattro titoli distinti')
    check(row['route'] in ROUTES, 'Direzione editoriale sconosciuta')
    check(testi.norm(row['headline']) == testi.norm(row[row['route']]), 'Il titolo non corrisponde alla direzione scelta')
    check(testi.norm(row['alternative']) in [testi.norm(row[k]) for k in ROUTES], 'Alternativa estranea alla rosa')
    check(row['intent'] in ('evocative','practical'), 'Indica evocative o practical')
    check(row['kind'] in ('evocative','descriptive','instruction'), 'Classificazione del titolo mancante')
    if row['intent'] == 'evocative':
        check(row['kind'] == 'evocative' and not INSTRUCTION.match(testi.norm(row['headline'])),
              'Titolo descrittivo o istruzione in una direzione evocativa')
    check(row['headline'].casefold().strip() != row['cta'].casefold().strip(), 'Titolo uguale al comando')


def form():
    return dict(scelta='', motivo='', limite='', blocco=[], voti={
        label:dict.fromkeys(CRITERIA, None) for label in OPTIONS})


def compare(before, after, candidate):
    check(candidate in OPTIONS, 'Lettera candidata sconosciuta')
    check(set(before)==set(after)==set(ROLES), 'Servono tre pareri distinti')
    changes, votes, blockers = {}, Counter(), set()
    for role in ROLES:
        first, final = before[role], after[role]
        for row in (first,final):
            check(row['scelta'] in (*OPTIONS,'pari'), 'Preferenza sconosciuta')
            testi.norm(row['motivo'])
        testi.norm(final['limite'])
        check(isinstance(final['blocco'],list) and set(final['blocco'])<=set(OPTIONS),'Blocco non valido')
        blockers.update(final['blocco'])
        votes[final['scelta']]+=1
        if first['scelta']!=final['scelta']:
            changes[role]=[first['scelta'],final['scelta']]
        check(set(final['voti'])==set(OPTIONS),'Manca una variante')
        for ratings in final['voti'].values():
            check(set(ratings)==set(CRITERIA) and all(type(v) is int and 1<=v<=10 for v in ratings.values()),
                  'Servono quattro voti interi da 1 a 10')
    medians={k:{field:median(after[r]['voti'][k][field] for r in ROLES)
                for field in CRITERIA} for k in OPTIONS}
    other=next(k for k in OPTIONS if k!=candidate)
    return dict(plugin=votes[candidate],libero=votes[other],pari=votes['pari'],
                superato=votes[candidate]>=2 and candidate not in blockers,
                blocchi=sorted(blockers),cambi=changes,mediane=medians,candidato=candidate)


if __name__ == '__main__':
    import argparse
    import json
    from pathlib import Path
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='action',required=True)
    sub.add_parser('form')
    command=sub.add_parser('compare')
    command.add_argument('folder',type=Path)
    command.add_argument('case')
    command.add_argument('candidate',choices=OPTIONS)
    a=parser.parse_args()
    def read(phase):
        return {r:json.loads((a.folder/f'{r}-{phase}.json').read_text())[a.case] for r in ROLES}
    try:
        result=form() if a.action=='form' else compare(read('prima'),read('dopo'),a.candidate)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (ValueError,TypeError,KeyError,OSError) as exc:
        parser.error(str(exc))
