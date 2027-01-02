"""Validate and optionally promote Project 3 level-up metadata.

From games/project3:
    python validate_promote_level_up_metadata.py
    python validate_promote_level_up_metadata.py --promote

Never replaces canonical 'moves' or evolution fields. Requires active data to
match the preview in every field other than the new level_up_moves metadata.
"""
import argparse
import json
import os
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
ACTIVE = DATA / 'pkmn_stats.json'
PREVIEW = DATA / 'pkmn_stats_levels_preview.json'
TEMPORARY = {'Abra', 'Ditto', 'Unown', 'Smeargle'}


def read_json(path):
    with path.open('r', encoding='utf-8-sig') as handle:
        return json.load(handle)


def validate(active, preview):
    errors = []
    summary = {'pokemon': 0, 'move_assignments': 0,
               'level_zero': 0, 'temporary_unknown_levels': 0,
               'version_groups': {}}
    if not isinstance(active, dict) or not isinstance(preview, dict):
        return summary, ['Both files must contain JSON objects.']
    if set(active) != set(preview):
        errors.append('Top-level fields differ.')
    original = active.get('pokemon')
    proposed = preview.get('pokemon')
    if not isinstance(original, list) or not isinstance(proposed, list):
        return summary, errors + ['Both files need pokemon lists.']
    if len(original) != 392 or len(proposed) != 392:
        errors.append('Expected exactly 392 species in both files.')
    if len(original) != len(proposed):
        errors.append('Species counts differ.')
    for index, (old, new) in enumerate(zip(original, proposed)):
        if not isinstance(old, dict) or not isinstance(new, dict):
            errors.append(f'Invalid species record at index {index}.')
            continue
        name = old.get('name', f'index {index}')
        if 'level_up_moves' in old:
            errors.append(f'{name}: active file already has level_up_moves; refusing overwrite.')
        if {k: v for k, v in new.items() if k != 'level_up_moves'} != old:
            errors.append(f'{name}: an existing species field changed.')
        if (new.get('name'), new.get('no')) != (old.get('name'), old.get('no')):
            errors.append(f'{name}: identity or order changed.')
        metadata = new.get('level_up_moves')
        if not isinstance(metadata, dict) or set(metadata) != {'version_group', 'entries'}:
            errors.append(f'{name}: malformed level_up_moves.')
            continue
        group = metadata['version_group']
        if group not in {'scarlet-violet', 'sword-shield', 'ultra-sun-ultra-moon'}:
            errors.append(f'{name}: unexpected version group {group!r}.')
        summary['version_groups'][group] = summary['version_groups'].get(group, 0) + 1
        entries = metadata['entries']
        moves = old.get('moves')
        if not isinstance(entries, list) or not isinstance(moves, list):
            errors.append(f'{name}: moves/entries must be lists.')
            continue
        if [entry.get('move') if isinstance(entry, dict) else None for entry in entries] != moves:
            errors.append(f'{name}: metadata moves do not match canonical moves in order.')
        for entry in entries:
            if not isinstance(entry, dict) or set(entry) != {'move', 'level', 'source'}:
                errors.append(f'{name}: malformed move metadata entry.')
                continue
            level = entry['level']
            source = entry['source']
            if source == 'canonical-level-up':
                if type(level) is not int or level < 0:
                    errors.append(f'{name}: canonical level must be a nonnegative integer.')
                elif level == 0:
                    summary['level_zero'] += 1
            elif source == 'temporary-noncanonical':
                if name not in TEMPORARY or entry['move'] != 'Tackle' or level is not None:
                    errors.append(f'{name}: unexpected temporary move.')
                summary['temporary_unknown_levels'] += 1
            else:
                errors.append(f'{name}: unexpected source {source!r}.')
            summary['move_assignments'] += 1
        summary['pokemon'] += 1
    if summary['move_assignments'] != 2005:
        errors.append('Expected 2005 move assignments.')
    if summary['level_zero'] != 32:
        errors.append('Expected 32 canonical level-zero entries.')
    if summary['temporary_unknown_levels'] != 4:
        errors.append('Expected four temporary unknown-level Tackle entries.')
    if summary['version_groups'] != {
        'scarlet-violet': 271, 'sword-shield': 88, 'ultra-sun-ultra-moon': 33
    }:
        errors.append('Version-group counts differ from reviewed audit.')
    return summary, errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--promote', action='store_true')
    args = parser.parse_args()
    active = read_json(ACTIVE)
    preview = read_json(PREVIEW)
    summary, errors = validate(active, preview)
    print(json.dumps({'summary': summary, 'errors': errors}, indent=2))
    if errors:
        raise SystemExit('VALIDATION FAILED. No files changed.')
    print('VALIDATION PASSED.')
    if not args.promote:
        print('No files changed. Run with --promote to install metadata.')
        return
    # Re-read before mutation, to catch changes since validation.
    if read_json(ACTIVE) != active or read_json(PREVIEW) != preview:
        raise SystemExit('Files changed during validation; promotion cancelled.')
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    backup = DATA / f'pkmn_stats_before_levels_{stamp}.json'
    shutil.copy2(ACTIVE, backup)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', suffix='.json',
                                         prefix='.pkmn_stats_levels_', dir=DATA,
                                         delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(preview, handle, indent=1, ensure_ascii=False)
            handle.write('\n')
            handle.flush()
            os.fsync(handle.fileno())
        if read_json(temporary) != preview:
            raise ValueError('Temporary file verification failed.')
        temporary.replace(ACTIVE)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()
    print('PROMOTED:', ACTIVE)
    print('BACKUP:', backup)


if __name__ == '__main__':
    main()
