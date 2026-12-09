"""Apply the shared pronunciation lexicon to a project's beats.json.

  python3 shared/tools/pronunciations.py --project <dir>            # report only
  python3 shared/tools/pronunciations.py --project <dir> --write    # write ttsText / ttsSsml for unvoiced beats

Rules from shared/config/pronunciations.json rewrite ttsText (subtitle text stays unchanged) and
ssmlRules inject <phoneme> tags into ttsSsml for the project's speaker. Watch entries are only listed
as beats that need listening. Beats that already have generated raw audio are skipped unless
--include-voiced is passed, because changing ttsText/ttsSsml invalidates their cache and triggers
re-synthesis.
"""
from __future__ import annotations
import argparse, json, re
from project_paths import SHARED, project_path, load_config, load_beats, read_json, write_json

LEXICON = SHARED / 'config/pronunciations.json'
TAG_SPLIT_RE = re.compile(r'(<phoneme\b[^>]*>.*?</phoneme>|<[^>]+>)', re.DOTALL)


def entries_for(kind: str, speaker: str) -> list:
    entries = read_json(LEXICON).get(kind, [])
    return [e for e in entries if e['speakers'] == '*' or speaker in e['speakers']]


def rewrite(text: str, rules: list) -> tuple:
    """Return rewritten text and the ids of rules that matched."""
    used = []
    for rule in rules:
        text, count = re.subn(rule['match'], rule['replace'], text)
        if count:
            used.append(rule['id'])
    return text, used


def rewrite_ssml(base_text: str, existing_ssml: str | None, ssml_rules: list) -> tuple:
    """Apply ssmlRules only to plain-text spans outside existing XML/phoneme tags."""
    if not ssml_rules:
        return existing_ssml, []
    src = existing_ssml or f'<speak>{base_text}</speak>'
    parts = TAG_SPLIT_RE.split(src)
    used = []
    out_parts = []
    for part in parts:
        if not part or part.startswith('<'):
            out_parts.append(part)
            continue
        cur = part
        for rule in ssml_rules:
            cur, count = re.subn(rule['match'], rule['replace'], cur)
            if count and rule['id'] not in used:
                used.append(rule['id'])
        out_parts.append(cur)
    if not used:
        return existing_ssml, []
    result = ''.join(out_parts)
    if not result.lstrip().startswith('<speak>'):
        result = f'<speak>{result}</speak>'
    return result, used


def report(project, speaker: str, beats: list) -> dict:
    """Plan ttsText / ttsSsml changes and watch hits without writing anything."""
    rules = entries_for('rules', speaker)
    ssml_rules = entries_for('ssmlRules', speaker)
    watch = entries_for('watch', speaker)
    status = {r['id']: r['status'] for r in [*rules, *ssml_rules]}
    changes, hits = [], []
    for beat in beats:
        current = beat.get('ttsText') or beat['text']
        proposed, used = rewrite(current, rules)
        cur_ssml = beat.get('ttsSsml')
        proposed_ssml, used_ssml = rewrite_ssml(proposed, cur_ssml, ssml_rules)
        text_changed = proposed != current
        ssml_changed = bool(used_ssml) and proposed_ssml != cur_ssml
        if text_changed or ssml_changed:
            voiced = (project / 'audio/raw' / f"beat_{beat['id']:02d}.mp3").exists()
            all_used = used + [u for u in used_ssml if u not in used]
            entry = {
                'id': beat['id'],
                'ttsText': proposed,
                'rules': used,
                'voiced': voiced,
                'needsListening': [u for u in all_used if status[u] != 'confirmed'],
            }
            if ssml_changed:
                entry['ttsSsml'] = proposed_ssml
                entry['ssmlRules'] = used_ssml
            changes.append(entry)
        spoken = proposed
        for entry in watch:
            if re.search(entry['match'], spoken):
                hits.append({'id': beat['id'], 'watch': entry['id'], 'note': entry['note']})
    return {'speaker': speaker, 'changes': changes, 'watch': hits}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--project', required=True, type=project_path)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--include-voiced', action='store_true')
    args = ap.parse_args()
    project = args.project
    data, beats = load_beats(project)
    result = report(project, load_config(project)['tts']['speakerId'], beats)
    skipped = [c['id'] for c in result['changes'] if c['voiced'] and not args.include_voiced]
    if args.write:
        planned = {c['id']: c for c in result['changes'] if c['id'] not in skipped}
        updated = []
        for b in data['beats']:
            if b['id'] in planned:
                c = planned[b['id']]
                nb = {**b, 'ttsText': c['ttsText']}
                if 'ttsSsml' in c:
                    nb['ttsSsml'] = c['ttsSsml']
                updated.append(nb)
            else:
                updated.append(b)
        write_json(project / 'beats.json', {**data, 'beats': updated})
        result['written'] = sorted(planned)
    result['skippedVoiced'] = skipped
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
