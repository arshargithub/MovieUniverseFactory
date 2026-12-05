"""Keep a rejected child proof inside its parent's production grant."""
from . import production_knowledge as pk, review_control as rc


def validate(root, state, reason, progress, evidence):
    if not (root/'docs/knowledge/PARENT_GRANT_554.md').is_file():
        return
    package = state.get('brief', {}).get('parent_package554')
    stopped = reason in {'method_stop', 'material_decision'} and progress['remaining'] > 0
    if not stopped and not (package and reason in {'completed','director_review'}):
        return
    binding = evidence.get('parent_disposition554')
    if not binding:
        raise ValueError('PARENT554_MISSING_DISPOSITION')
    rc.binding(root, binding)
    record = pk.read_json(root, binding['path'])
    if (record.get('task'),record.get('cycle'),record.get('remaining')) != (state['task'],state['cycle'],progress['remaining']):
        raise ValueError('PARENT554_STALE')
    rows = record.get('outcomes', {})
    if not rows or (package and set(rows) != set(package['outcomes'])):
        raise ValueError('PARENT554_INCOMPLETE_SCOPE')
    if package:
        rc.binding(root, package['authority'])
        if record.get('authority') != package['authority']:
            raise ValueError('PARENT554_WRONG_GRANT')
    for row in rows.values():
        if row.get('action') == 'continue_internally':
            raise ValueError('PARENT554_AUTHORIZED_WORK_REMAINS')
        if row.get('action') not in {'integrated','material_choice','external_blocker','no_viable_route'}:
            raise ValueError('PARENT554_UNKNOWN_DISPOSITION')
        rc.binding(root,row['evidence'])
        if row['action'] != 'integrated':
            if not stopped or not row.get('reason') or not row.get('alternatives_examined'):
                raise ValueError('PARENT554_OPEN_OUTCOME')
    if stopped:
        for row in rows.values():
            if row['action'] == 'integrated':
                continue
            for option in row['alternatives_examined']:
                if not isinstance(option, dict) or not option.get('method'):
                    raise ValueError('PARENT577_UNASSESSED_ALTERNATIVE')
                boundary = option.get('boundary')
                if boundary == 'within_grant':
                    raise ValueError('PARENT554_AUTHORIZED_WORK_REMAINS')
                if boundary not in {'external_dependency', 'material_direction', 'missing_authority', 'demonstrated_infeasibility'} or not option.get('consequence'):
                    raise ValueError('PARENT577_UNSUPPORTED_STOP')
                rc.binding(root, option['evidence'])
    if stopped and all(row['action']=='integrated' for row in rows.values()):
        raise ValueError('PARENT554_NO_BLOCKER')


def pre_final(controller, task, *, next_action=None, reason=None, cycle=None,
              evidence=None, event_id=None):
    """Route a proposed chat ending. Only the established handoff can authorize it."""
    state = controller.state(task)
    context = {'task': task, 'cycle': state['cycle']}
    if next_action and next_action.strip():
        return {**context, 'decision': 'continue', 'action': next_action.strip()}
    if reason is None:
        return {**context, 'decision': 'continue',
                'action': 'Reassess the remaining parent outcomes and in-grant alternatives.'}
    if cycle != state['cycle'] or not event_id or not evidence:
        raise ValueError('PRE_FINAL_CURRENT_CYCLE_AND_HANDOFF_EVIDENCE_REQUIRED')
    if reason == 'authority_exhausted' and state['cycle'] < state['max_corrections']:
        raise ValueError('PRE_FINAL_PARENT_CORRECTIONS_REMAIN')
    decisions = {'completed': 'deliver', 'director_review': 'deliver',
                 'authority_exhausted': 'report_grant_end', 'material_decision': 'ask_director',
                 'method_stop': 'ask_director'}
    if reason not in decisions:
        raise ValueError('PRE_FINAL_UNSUPPORTED_REASON')
    receipt = controller.handoff438(task, reason, evidence, event_id)
    if (receipt['task'], receipt['cycle'], receipt['reason']) != (task, cycle, reason):
        raise ValueError('PRE_FINAL_HANDOFF_CHANGED')
    return {**context, 'decision': decisions[reason], 'handoff_receipt': event_id}


def main(argv=None):
    """Run from the checkout root against the canonical production controller."""
    import argparse
    import json
    from pathlib import Path
    from .production_workflow import Controller

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task', required=True)
    parser.add_argument('--next-action', help='Useful work executable within existing authority')
    parser.add_argument('--reason', choices=('completed', 'director_review', 'authority_exhausted',
                                            'material_decision', 'method_stop'))
    parser.add_argument('--cycle', type=int)
    parser.add_argument('--evidence', type=Path, help='JSON mapping of existing handoff evidence bindings')
    parser.add_argument('--id', help='Existing or new handoff438 event ID')
    args = parser.parse_args(argv)
    root = Path.cwd()
    try:
        db = '.runtime/factory-entry.sqlite3'
        if not (root / db).is_file():
            raise ValueError('PRE_FINAL_CANONICAL_DATABASE_REQUIRED')
        controller = Controller(root, db)
        evidence = json.loads(args.evidence.read_text()) if args.evidence else None
        result = pre_final(controller, args.task, next_action=args.next_action, reason=args.reason,
                           cycle=args.cycle, evidence=evidence, event_id=args.id)
    except (OSError, ValueError, KeyError, TypeError, pk.KnowledgeError, rc.Blocked) as exc:
        print(json.dumps({'decision': 'hold_handoff', 'error': str(exc)}))
        return 2
    print(json.dumps(result))
    return 0 if result['decision'] != 'continue' else 2


if __name__ == '__main__':
    raise SystemExit(main())
