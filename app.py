import sqlite3, secrets, json, io, csv, re, webbrowser
from datetime import datetime, date, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from http.cookies import SimpleCookie
from pathlib import Path
from openpyxl import Workbook
from reportlab.pdfgen.canvas import Canvas

sqlite3.register_adapter(date, date.isoformat)
ROOT = Path(__file__).resolve().parent
sessions = {}
roles = {'Admin':1,'HR':2,'Employee':3}

def now():
    return datetime.now().isoformat(' ', 'seconds')

def setup(path):
    global db, q
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    q = db.execute
    q('pragma foreign_keys=on')
    if q("select 1 from sqlite_master where name='staff'").fetchone():
        return
    db.executescript("""
    create table dept(name text primary key collate nocase);
    create table staff(id integer primary key,name text,email text unique collate nocase,dept text references dept,joined text);
    create table shifts(id integer references staff, start text, finish text, unique(id,start));
    create table requests(id integer primary key,owner integer references staff,first text,last text,reason text,status text,submitted text,remarks text,decided text);
    create table pay(id integer primary key,owner integer references staff,period text,basic integer,hra integer,bonus integer,deduction integer,net integer,unique(owner,period));
    create table mail(owner integer references staff,sent text,subject text,body text);
    create table audit(time text,actor text,event text);
    """)
    deps = ['Operations','People','Engineering','Design','Sales']
    for d in deps:
        q('insert into dept values(?)',(d,))
    today = date.today()
    for i,name in enumerate(['Mira Shah','Kabir Das','Asha Rao','Neil Jain','Ira Seth','Ravi Raj','Aman Gill','Tara Dev','Diya Roy','Sam Paul','Zoya Ali','Aditi Sen'],1):
        q('insert into staff values(?,?,?,?,?)',(i,name,name.split()[0].lower()+'@grove.test',deps[(i-1)%5],today-timedelta(days=195-i*15)))
        for j in range(1,16):
            day = today-timedelta(days=j)
            if day.weekday()<5 and (i+j)%8:
                q('insert into shifts values(?,?,?)',(i,str(day)+' 09:15:00',str(day)+' 17:45:00'))
    for i in range(4,8):
        day=today+timedelta(days=i)
        status=['Pending','Approved','Rejected','Pending'][i-4]
        q('insert into requests values(null,?,?,?,?,?,?,?,?)',(i,day,day,'Personal day',status,now(),None if status=='Pending' else 'Team coverage reviewed',None if status=='Pending' else now()))
    db.commit()

def rows(sql,*params):
    return list(map(dict,q(sql,params)))

def require(ok,msg):
    if not ok:
        raise ValueError(msg)

def field(data,k):
    v=data.get(k,'').strip()
    require(0<len(v)<=80,'Enter 1–80 characters for '+k)
    return v

import importlib

# Each installed feature handles a fixed set of actions.
handlers = {}
for module_name in ('directory', 'attendance', 'leave', 'payroll', 'reports'):
    if (ROOT / (module_name + '.py')).is_file():
        feature = importlib.import_module(module_name)
        for key in feature.actions:
            handlers[key] = feature.handle

def action(role,a,d):
    uid=roles[role]
    manager=role!='Employee'
    allowed={'Admin':['department','add','generate','export','audit'],
             'HR':['add','review','generate','export'],
             'Employee':['in','out','apply']}
    if a=='state':
        scope='' if manager else ' where owner=3'
        return dict(role=role,uid=uid,today=str(date.today()),
            departments=rows('select * from dept') if manager else [],
            people=rows('select * from staff'+('' if manager else ' where id=3')),
            attendance=rows('select * from shifts'+('' if manager else ' where id=3')+' order by start desc'),
            leave=rows('select * from requests'+scope+' order by id desc'),
            payroll=rows('select * from pay'+scope+' order by id desc'),
            mail=rows('select mail.*,email from mail join staff on staff.id=mail.owner'+scope+' order by mail.rowid desc'),
            audit=rows('select * from audit order by rowid desc') if role=='Admin' else [])
    if a!='slip' and a not in allowed[role]:
        raise PermissionError
    if a not in handlers:
        raise PermissionError
    event, result = handlers[a](a, d, uid, manager, q, rows, field, require, now, download)
    q('insert into audit values(?,?,?)',(now(),role,event))
    return result

def download(fmt,title,data):
    stream=io.BytesIO()
    def safe(x):
        return "'"+x if isinstance(x,str) and x.lstrip().startswith(('=','+','-','@')) else x
    if fmt=='csv':
        s=io.StringIO()
        csv.writer(s).writerows([list(map(safe,r)) for r in data])
        stream.write(s.getvalue().encode('utf-8-sig'))
    elif fmt=='xlsx':
        book=Workbook()
        for r in data:
            book.active.append(list(map(safe,r)))
        for col in 'ABCDEF':
            book.active.column_dimensions[col].width=24
        book.save(stream)
    elif fmt=='pdf':
        c=Canvas(stream,pagesize=(720,820))
        for i,r in enumerate(data):
            if i%30==0:
                if i: c.showPage()
                c.setFillColorRGB(.04,.29,.24)
                c.setFont('Helvetica-Bold',20)
                c.drawString(36,765,'Grove   /   '+title+'   •   Demo')
                c.setFont('Helvetica',11)
                c.drawString(36,736,'All amounts in INR' if len(r)==2 else 'All staff   /   Recorded shifts and approved leave requests')
            y=696-22*(i%30)
            c.setFont('Helvetica-Bold' if not i or r[0]=='Net' else 'Helvetica',11)
            for x,v in zip([36,200] if len(r)==2 else [36,80,245,402,501,585],r):
                c.drawString(x,y,str(v)[:70 if len(r)==2 else 23])
        c.save()
    else: raise ValueError('Invalid format')
    return title+'.'+fmt,stream.getvalue()

class Handler(BaseHTTPRequestHandler):
    def respond(self,status,obj,cookie=None):
        self.send_response(status)
        if cookie: self.send_header('Set-Cookie','sid='+cookie+'; HttpOnly; SameSite=Strict; Path=/')
        if isinstance(obj,tuple):
            name,body=obj
            self.send_header('Content-Disposition','attachment; filename='+name)
            mime='application/octet-stream'
        elif isinstance(obj,bytes):
            mime='text/html; charset=utf-8'
            body=obj
        else:
            mime='application/json'
            body=json.dumps(obj).encode()
        self.send_header('Content-Type',mime)
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.respond(200,(ROOT/'index.html').read_bytes()) if self.path=='/' else self.send_error(404)

    def do_POST(self):
        if self.headers.get('Content-Type')!='application/json':
            return self.respond(400,'JSON required')
        sid=SimpleCookie(self.headers.get('Cookie','')).get('sid')
        token=sid.value if sid else ''
        role=sessions.get(token)
        a=self.path[1:]
        try:
            d=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            with db:
                if a=='login':
                    role=d['role']
                    if role not in roles or d['password']!='Grove123':
                        return self.respond(401,'Incorrect credentials')
                    sessions.pop(token,None)
                    token=secrets.token_hex(24)
                    sessions[token]=role
                    q('insert into audit values(?,?,?)',(now(),role,'Login'))
                    return self.respond(200,{},token)
                if a=='logout':
                    sessions.pop(token,None)
                    return self.respond(200,{},'expired')
                if not role: return self.respond(401,'Sign in')
                result=action(role,a,d)
            self.respond(200,result)
        except PermissionError:
            with db: q('insert into audit values(?,?,?)',(now(),role,'Denied '+a))
            self.respond(403,'Access denied for '+role)
        except sqlite3.IntegrityError:
            self.respond(400,'Check for duplicate department, email or payroll period and valid employee details.')
        except (ValueError,KeyError,TypeError,AttributeError) as e:
            self.respond(400,str(e))

if __name__=='__main__':
    setup(ROOT/'grove.db')
    server=HTTPServer(('127.0.0.1',8765),Handler)
    print('Open http://127.0.0.1:8765')
    webbrowser.open('http://127.0.0.1:8765')
    server.serve_forever()
