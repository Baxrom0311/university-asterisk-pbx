from flask import Flask, render_template, request, jsonify, redirect, url_for, Response
from flask_cors import CORS
import subprocess
import sqlite3
import os
import json
import time
from datetime import datetime

app = Flask(__name__)
CORS(app)
app.secret_key = 'university-pbx-secret-2024'

DB_PATH = '/app/data/pbx.db'
ASTERISK_CMD = "docker exec university-pbx asterisk -rx"

def run_asterisk(cmd):
    try:
        result = subprocess.run(
            f'{ASTERISK_CMD} "{cmd}"', shell=True,
            capture_output=True, text=True, timeout=10
        )
        return result.stdout.strip()
    except:
        return "Error: Asterisk not reachable"

def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.executescript('''
        CREATE TABLE IF NOT EXISTS extensions (
            id INTEGER PRIMARY KEY,
            extension TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT,
            password TEXT NOT NULL,
            email TEXT,
            voicemail_pin TEXT DEFAULT '1234',
            enabled INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS cdr (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            call_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            src TEXT,
            dst TEXT,
            duration INTEGER DEFAULT 0,
            status TEXT,
            recording_file TEXT
        );
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        );
    ''')
    # Insert default extensions - to'liq universitet
    extensions = [
        ('100','Rektor','Boshqaruv','Rektor2024!','rektor@university.uz'),
        ('101','Prorektor (oquv ishlari)','Boshqaruv','ProRektor2024!','prorektor1@university.uz'),
        ('102','Prorektor (ilmiy ishlar)','Boshqaruv','ProRektor2_2024!','prorektor2@university.uz'),
        ('103','Oquv-uslubiy bolim','Boshqaruv','OquvBolim2024!','oquv@university.uz'),
        ('104','Kadrlar bolimi','Boshqaruv','Kadrlar2024!','kadrlar@university.uz'),
        ('105','Moliya-iqtisod bolimi','Boshqaruv','Moliya2024!','moliya@university.uz'),
        ('106','Yuridik bolim','Boshqaruv','Yuridik2024!','yuridik@university.uz'),
        ('107','Xalqaro aloqalar','Boshqaruv','Xalqaro2024!','xalqaro@university.uz'),
        ('108','Devonxona','Boshqaruv','Devonxona2024!','devonxona@university.uz'),
        ('109','Qabul komissiyasi','Boshqaruv','QabulKom2024!','qabul@university.uz'),
        ('200','Dekan (Informatika)','Informatika fakulteti','DekanIT2024!','dekan-it@university.uz'),
        ('201','Dasturiy injiniring kaf.','Informatika fakulteti','KafDastur2024!','dastur-kaf@university.uz'),
        ('202','Kompyuter tarmoqlari kaf.','Informatika fakulteti','KafTarmoq2024!','tarmoq-kaf@university.uz'),
        ('203','Axborot texnologiyalari kaf.','Informatika fakulteti','KafAT2024!','at-kaf@university.uz'),
        ('204','Suniy intellekt kaf.','Informatika fakulteti','KafSuniy2024!','ai-kaf@university.uz'),
        ('205','Kompyuter laboratoriyasi','Informatika fakulteti','LabIT2024!','lab@university.uz'),
        ('300','Dekan (Iqtisodiyot)','Iqtisodiyot fakulteti','DekanIqt2024!','dekan-iqt@university.uz'),
        ('301','Menejment kafedrasi','Iqtisodiyot fakulteti','KafMenej2024!','menejment@university.uz'),
        ('302','Moliya kafedrasi','Iqtisodiyot fakulteti','KafMoliya2024!','moliya-kaf@university.uz'),
        ('303','Marketing kafedrasi','Iqtisodiyot fakulteti','KafMarket2024!','marketing@university.uz'),
        ('400','Dekan (Filologiya)','Filologiya fakulteti','DekanFil2024!','dekan-fil@university.uz'),
        ('401','Ozbek tili kafedrasi','Filologiya fakulteti','KafUzbTil2024!','uzbek-kaf@university.uz'),
        ('402','Ingliz tili kafedrasi','Filologiya fakulteti','KafIngTil2024!','english-kaf@university.uz'),
        ('500','Kutubxona','Umumiy xizmatlar','Kutubxona2024!','kutubxona@university.uz'),
        ('501','Sport zali','Umumiy xizmatlar','SportZal2024!','sport@university.uz'),
        ('502','Tibbiyot punkti','Umumiy xizmatlar','Tibbiyot2024!','med@university.uz'),
        ('503','Oshxona','Umumiy xizmatlar','Oshxona2024!','oshxona@university.uz'),
        ('504','Qorovulxona','Umumiy xizmatlar','Qorovul2024!','security@university.uz'),
        ('600','IT bolim boshligi','Texnik xizmatlar','ITboshlig2024!','it-boss@university.uz'),
        ('601','Tizim administratori','Texnik xizmatlar','SysAdmin2024!','sysadmin@university.uz'),
        ('602','Tarmoq administratori','Texnik xizmatlar','TarmoqAdm2024!','netadmin@university.uz'),
        ('603','Xojalik bolimi','Texnik xizmatlar','XojalikBol2024!','xojalik@university.uz'),
        ('700','TTJ Mudiri','Talabalar turar joyi','TTJMudir2024!','ttj@university.uz'),
        ('701','TTJ 1-qavat','Talabalar turar joyi','TTJ1Qavat2024!','ttj1@university.uz'),
        ('702','TTJ 2-qavat','Talabalar turar joyi','TTJ2Qavat2024!','ttj2@university.uz'),
    ]
    for ext in extensions:
        db.execute('INSERT OR IGNORE INTO extensions (extension, name, department, password, email) VALUES (?,?,?,?,?)', ext)
    db.commit()
    db.close()

# ============ ROUTES ============

@app.route('/')
def dashboard():
    peers = run_asterisk("sip show peers")
    channels = run_asterisk("core show calls")
    uptime = run_asterisk("core show uptime")
    db = get_db()
    ext_count = db.execute('SELECT COUNT(*) FROM extensions WHERE enabled=1').fetchone()[0]
    cdr_count = db.execute('SELECT COUNT(*) FROM cdr').fetchone()[0]
    db.close()
    
    online = peers.count("OK")
    return render_template('dashboard.html', 
        online=online, ext_count=ext_count, 
        cdr_count=cdr_count, uptime=uptime, channels=channels)

@app.route('/extensions')
def extensions_list():
    db = get_db()
    exts = db.execute('SELECT * FROM extensions ORDER BY extension').fetchall()
    db.close()
    peers = run_asterisk("sip show peers")
    return render_template('extensions.html', extensions=exts, peers=peers)

@app.route('/extensions/add', methods=['POST'])
def add_extension():
    ext = request.form['extension']
    name = request.form['name']
    dept = request.form['department']
    pwd = request.form['password']
    email = request.form.get('email', '')
    
    db = get_db()
    db.execute('INSERT INTO extensions (extension, name, department, password, email) VALUES (?,?,?,?,?)',
               (ext, name, dept, pwd, email))
    db.commit()
    db.close()
    regenerate_sip_conf()
    return redirect(url_for('extensions_list'))

@app.route('/extensions/delete/<ext>')
def delete_extension(ext):
    db = get_db()
    db.execute('DELETE FROM extensions WHERE extension=?', (ext,))
    db.commit()
    db.close()
    regenerate_sip_conf()
    return redirect(url_for('extensions_list'))

@app.route('/cdr')
def cdr_list():
    db = get_db()
    records = db.execute('SELECT * FROM cdr ORDER BY call_date DESC LIMIT 100').fetchall()
    db.close()
    return render_template('cdr.html', records=records)

@app.route('/queues')
def queues_page():
    raw = run_asterisk("queue show")
    queues = []
    current = None
    for line in raw.split('\n'):
        if 'has' in line and 'calls' in line and 'strategy' in line:
            name = line.split(' has ')[0].strip()
            calls = line.split('has ')[1].split(' calls')[0]
            parts = line.split(',')
            holdtime = '0'
            completed = '0'
            abandoned = '0'
            for p in parts:
                if 'holdtime' in p: holdtime = p.strip().split('s ')[0].split('(')[0].strip()
                if 'C:' in p: completed = p.split('C:')[1].strip()
                if 'A:' in p: abandoned = p.split('A:')[1].strip().split(',')[0]
            current = {'name': name, 'calls': calls, 'holdtime': holdtime, 'completed': completed, 'abandoned': abandoned, 'members': []}
            queues.append(current)
        elif current and 'SIP/' in line:
            member_name = line.strip().split(' ')[0]
            status = 'Unavailable'
            if 'Not in use' in line: status = 'Available'
            elif 'In use' in line: status = 'Band'
            current['members'].append({'name': member_name, 'status': status})
    return render_template('queues.html', queues=queues)

@app.route('/monitoring')
def monitoring():
    peers = run_asterisk("sip show peers")
    channels = run_asterisk("core show channels")
    uptime = run_asterisk("core show uptime")
    version = run_asterisk("core show version")
    codecs = run_asterisk("core show codecs audio")
    return render_template('monitoring.html', 
        peers=peers, channels=channels, uptime=uptime, 
        version=version, codecs=codecs)

@app.route('/api/status')
def api_status():
    peers = run_asterisk("sip show peers")
    channels = run_asterisk("core show calls")
    online = peers.count("OK")
    active = "0"
    for line in channels.split('\n'):
        if 'active call' in line:
            active = line.split()[0]
            break
    return jsonify({
        'online_peers': online,
        'active_calls': active,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/stream')
def api_stream():
    """Server-Sent Events - real-time yangilanish"""
    def generate():
        while True:
            peers = run_asterisk("sip show peers")
            channels = run_asterisk("core show calls")
            online = peers.count("OK")
            active = "0"
            for line in channels.split('\n'):
                if 'active call' in line:
                    active = line.split()[0]
                    break
            data = json.dumps({
                'online_peers': online,
                'active_calls': active,
                'timestamp': datetime.now().strftime('%H:%M:%S')
            })
            yield f"data: {data}\n\n"
            time.sleep(3)
    return Response(generate(), mimetype='text/event-stream')

@app.route('/api/cdr/log', methods=['POST'])
def log_cdr():
    data = request.json
    db = get_db()
    db.execute('INSERT INTO cdr (src, dst, duration, status, recording_file) VALUES (?,?,?,?,?)',
               (data.get('src'), data.get('dst'), data.get('duration', 0),
                data.get('status', 'ANSWERED'), data.get('recording', '')))
    db.commit()
    db.close()
    return jsonify({'status': 'ok'})

def regenerate_sip_conf():
    db = get_db()
    exts = db.execute('SELECT * FROM extensions WHERE enabled=1').fetchall()
    db.close()
    
    conf = """[general]
context=default
allowoverlap=no
udpbindaddr=0.0.0.0
tcpenable=yes
tcpbindaddr=0.0.0.0
transport=udp
srvlookup=yes
allowguest=no
disallow=all
allow=ulaw
allow=alaw
allow=gsm
localnet=192.168.0.0/255.255.0.0
localnet=10.0.0.0/255.0.0.0
localnet=172.16.0.0/255.240.0.0

"""
    for ext in exts:
        conf += f"""[{ext['extension']}]
type=friend
secret={ext['password']}
host=dynamic
context=university
callerid="{ext['name']}" <{ext['extension']}>
mailbox={ext['extension']}@default
qualify=yes
nat=force_rport,comedia

"""
    conf_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config', 'sip.conf')
    with open(conf_path, 'w') as f:
        f.write(conf)
    run_asterisk("sip reload")

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=8080, debug=True)
