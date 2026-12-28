"""Grove directory operations."""
from datetime import date
import re

actions = ['department', 'add']


def handle(a, d, uid, manager, q, rows, field, require, now, download):
    event = a
    result = {}
    if a=='department':
        event+=' '+field(d,'department')
        q('insert into dept values(?)',(field(d,'department'),))
    if a=='add':
        email=field(d,'email')
        require(re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email),'Invalid email address')
        q('insert into staff values(null,?,?,?,?)',(field(d,'name'),email,field(d,'dept'),date.today()))
        event+=' '+email
    return event, result
