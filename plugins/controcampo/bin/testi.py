"""Contratto editoriale fra idea, movimento e prove della pagina."""
import unicodedata
from pathlib import Path

FIELDS = ('headline', 'support', 'cta', 'outcome')
PROFILES = ('desktop', 'mobile', 'reduced')


def draft():
    return dict.fromkeys((*FIELDS, 'meaning', 'motion', 'alternative', 'reason', 'basis',
                          'emotion', 'anchor', 'swap_test', 'intent', 'kind', 'route',
                          'editorial', 'poetic', 'commercial', 'conceptual'), '')


def checks():
    return {p: dict.fromkeys((*FIELDS, 'observation', 'evidence'), '') for p in PROFILES}


def norm(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Testo editoriale mancante')
    return ' '.join(unicodedata.normalize('NFC', value).split())


def validate(ideas):
    import editoriale
    seen = set()
    for i, idea in enumerate(ideas, 1):
        row = idea.get('copy')
        if not isinstance(row, dict):
            raise ValueError(f'Copy assente per idea {i}')
        for field in draft():
            try:
                norm(row.get(field))
            except ValueError as exc:
                raise ValueError(f'Idea {i}, copy.{field} mancante') from exc
        title = norm(row['headline']).casefold().rstrip(' .!?…')
        if not title or title in seen:
            raise ValueError('Titolo vuoto o ripetuto fra le idee')
        seen.add(title)
        for key in ('alternative', 'support'):
            if title == norm(row[key]).casefold().rstrip(' .!?…'):
                raise ValueError(f'Idea {i}, {key} ripete il titolo')
        editoriale.validate(row)


def selected(studio, choice):
    # La numerazione di C ricomincia da uno dopo lo scarto in B.
    kept = [idea for i, idea in enumerate(studio['ideas'], 1) if i != studio['discard']]
    if choice not in ('1', '2') or len(kept) != 2:
        raise ValueError('Selezione editoriale non valida')
    return kept[int(choice) - 1]['copy']


def verify(copy, observations, root):
    root = Path(root).resolve()
    for profile in PROFILES:
        row = observations.get(profile, {})
        for key in FIELDS:
            if norm(row.get(key)) != norm(copy[key]):
                raise ValueError(f'{profile}: {key} diverso dal testo selezionato')
        norm(row.get('observation'))
        evidence = (root / norm(row.get('evidence'))).resolve()
        if (not evidence.is_relative_to(root) or evidence.name in ('copy.json','qa.json')
                or not evidence.is_file() or not evidence.stat().st_size):
            raise ValueError(f'{profile}: prova editoriale assente, esterna o circolare')
