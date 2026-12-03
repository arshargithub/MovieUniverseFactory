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
