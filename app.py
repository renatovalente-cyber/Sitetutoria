import os, sqlite3, secrets, hmac
from pathlib import Path
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, abort, g
from werkzeug.security import generate_password_hash, check_password_hash
app=Flask(__name__)
app.secret_key=os.environ.get('SECRET_KEY') or secrets.token_hex(32)
DB=Path(os.environ.get('DATABASE_PATH', Path(__file__).parent/'instance'/'tutoria.db'))
def db():
    if 'db' not in g:
        DB.parent.mkdir(parents=True,exist_ok=True)
        g.db=sqlite3.connect(DB); g.db.row_factory=sqlite3.Row; g.db.execute('PRAGMA foreign_keys=ON')
    return g.db
@app.teardown_appcontext
def close(e):
    if 'db' in g: g.db.close()
def init():
    c=db(); c.executescript((Path(__file__).parent/'database/schema.sql').read_text()); c.execute('INSERT OR IGNORE INTO users(email,password) VALUES (?,?)',('demo@exemplo.com',generate_password_hash(os.environ.get('DEMO_PASSWORD','TutoriaDemo2026!')))); c.commit()
@app.before_request
def protect():
    if request.method=='POST' and (not session.get('csrf') or not hmac.compare_digest(session['csrf'],request.form.get('csrf',''))): abort(400)
@app.context_processor
def csrf():
    if 'csrf' not in session: session['csrf']=secrets.token_hex(24)
    return dict(csrf=session['csrf'])
def login_required(f):
    @wraps(f)
    def w(*a,**k):
        if not session.get('uid'): return redirect(url_for('login'))
        return f(*a,**k)
    return w
@app.route('/login',methods=['GET','POST'])
def login():
    error=None
    if request.method=='POST':
        u=db().execute('SELECT * FROM users WHERE email=?',(request.form.get('email',''),)).fetchone()
        if u and check_password_hash(u['password'],request.form.get('password','')):
            session.clear();session['uid']=u['id'];return redirect('/')
        error='Credenciais inválidas.'
    return render_template('login.html',error=error)
@app.post('/logout')
def logout():
    session.clear();return redirect('/login')
@app.get('/')
@login_required
def home():
    return render_template('home.html',students=db().execute('SELECT * FROM students ORDER BY name').fetchall(), records=db().execute('SELECT t.*,s.name FROM tutorials t JOIN students s ON s.id=t.student_id ORDER BY t.date DESC,t.id DESC').fetchall())
@app.post('/students')
@login_required
def add():
    name=request.form.get('name','').strip();group=request.form.get('group','').strip()
    if not name or not group: abort(400)
    db().execute('INSERT INTO students(name,classroom) VALUES (?,?)',(name,group));db().commit();return redirect('/')
@app.post('/students/<int:id>/edit')
@login_required
def edit(id):
    name=request.form.get('name','').strip();group=request.form.get('group','').strip()
    if not name or not group: abort(400)
    db().execute('UPDATE students SET name=?,classroom=? WHERE id=?',(name,group,id));db().commit();return redirect('/')
@app.post('/students/<int:id>/delete')
@login_required
def delete(id):
    db().execute('DELETE FROM students WHERE id=?',(id,));db().commit();return redirect('/')
@app.post('/tutorials')
@login_required
def record():
    from datetime import date
    try:
        d=date.fromisoformat(request.form['date']).isoformat(); sid=int(request.form['student']); notes=request.form['notes'].strip()
        if not notes or not db().execute('SELECT id FROM students WHERE id=?',(sid,)).fetchone(): abort(400)
    except (ValueError,KeyError): abort(400)
    db().execute('INSERT INTO tutorials(student_id,date,notes) VALUES (?,?,?)',(sid,d,notes));db().commit();return redirect('/')
with app.app_context(): init()
if __name__=='__main__': app.run(host='127.0.0.1',port=5000)
