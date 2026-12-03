import cloth
p=cloth.p
with p.scope():
    assert p.c.state(p.TASK)['cycle']==366
    b=cloth.stages(*cloth.args)['STRATEGIZING']['brief']
    p.c.revise(p.TASK,b,p.bind(cloth.A),'The exact seated jacket passed the builder and independent checks. Adopt the already-ordered single-panel wearing-state target on its recorded native.','mounted578-adopt-successor-intent')
