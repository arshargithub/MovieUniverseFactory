"""Task-specific active-blob selection. Archives/files and all rules stay intact."""
from pathlib import Path
# Manual source/interface review: original baseline, qualified current targets,
# accepted horse/tail and any explicit typed binding/string stay active.
REQUIRED_NATIVE={'.runtime/factory-native/leader457-c392-source457/scene.blend',
 '.runtime/factory-native/leader463-c396-author463/scene.blend',
 '.runtime/factory-native/leader463-c397-author463/scene.blend'}

def selection(brief, inputs, required_native=()):
    active=set(REQUIRED_NATIVE)|set(required_native)
    def walk(x):
        if isinstance(x,dict):
            if 'path' in x and 'sha256' in x:active.add(x['path'])
            for v in x.values():walk(v)
        elif isinstance(x,list):
            for v in x:walk(v)
        elif isinstance(x,str) and x.endswith('.blend') and '\n' not in x:active.add(x)
    walk({k:v for k,v in brief.items() if k not in {'source_bindings','history_archive463'}})
    def unused(path):return path.endswith('.blend') and path not in active
    bindings={k:v for k,v in brief['source_bindings'].items() if unused(v['path'])}
    oldinputs={k:v for k,v in inputs.items() if unused(k)}
    return dict(active=sorted(active),source_bindings=bindings,knowledge_inputs=oldinputs)
