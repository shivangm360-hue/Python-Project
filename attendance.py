"""Grove attendance operations."""
from datetime import date
import re

actions = ['in', 'out']


def handle(a, d, uid, manager, q, rows, field, require, now, download):
    event = a
    result = {}
    if a in ('in','out'):
        opened=q('select start from shifts where id=? and finish is null',(uid,)).fetchone()
        if a=='in':
            require(not opened,'Already checked in. Check out first.')
            require(not q('select 1 from shifts where id=? and date(start)=?',(uid,date.today())).fetchone(),'One shift per day.')
            q('insert into shifts values(?,?,null)',(uid,now()))
        else:
            require(opened,'Check in before checking out.')
            q('update shifts set finish=? where id=? and finish is null',(now(),uid))
    return event, result
