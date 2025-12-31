let active = false;

async function updateStats() {
    try {
        const r = await fetch('/api/stats');
        const d = await r.json();
        document.getElementById('cpu').textContent = d.cpu || '--';
        document.getElementById('ram').textContent = d.ram || '--';
    } catch(e) {}
}

function updateTime() {
    const t = new Date();
    document.getElementById('time').textContent = 
        String(t.getHours()).padStart(2,'0') + ':' + String(t.getMinutes()).padStart(2,'0');
}

function toggleVoice() {
    active = !active;
    document.getElementById('orb').classList.toggle('active', active);
    toast(active ? ' Listening' : ' Stopped');
}

function openModal(type) {
    const templates = {
        music: '<input id="song" placeholder="Song name"><button class="btn" onclick="playMusic()"> Play</button>',
        whatsapp: '<input id="contact" placeholder="Contact"><textarea id="msg" placeholder="Message"></textarea><button class="btn" onclick="sendMsg()"> Send</button>',
        ai: '<textarea id="query" placeholder="Ask AI..."></textarea><button class="btn" onclick="askAI()"> Ask</button><div id="out" class="output"></div>',
        files: '<input id="fileq" placeholder="Search"><button class="btn" onclick="searchFiles()"> Search</button><div id="fout" class="output"></div>',
        code: '<textarea id="code" placeholder="Python code"></textarea><button class="btn" onclick="runCode()"> Run</button><div id="cout" class="output"></div>',
        system: '<button class="btn" onclick="sys(\'shutdown\')"> Shutdown</button><button class="btn" onclick="sys(\'restart\')"> Restart</button>'
    };
    
    document.getElementById('mtitle').textContent = type.toUpperCase();
    document.getElementById('mcontent').innerHTML = templates[type] || 'N/A';
    document.getElementById('modal').classList.add('show');
}

function closeModal() {
    document.getElementById('modal').classList.remove('show');
}

async function playMusic() {
    const song = document.getElementById('song').value;
    if (!song) return toast(' Enter song');
    try {
        await fetch('/api/music/play', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({song, platform: 'youtube'})
        });
        toast(' Playing');
        closeModal();
    } catch(e) { toast(' Error'); }
}

async function sendMsg() {
    const contact = document.getElementById('contact').value;
    const message = document.getElementById('msg').value;
    if (!contact || !message) return toast(' Fill fields');
    try {
        await fetch('/api/whatsapp/send', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({contact, message})
        });
        toast(' Sent');
        closeModal();
    } catch(e) { toast(' Error'); }
}

async function askAI() {
    const q = document.getElementById('query').value;
    const o = document.getElementById('out');
    if (!q) return toast(' Enter query');
    o.classList.add('show');
    o.textContent = 'Thinking...';
    try {
        const r = await fetch('/api/ai/chat', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({query: q})
        });
        const d = await r.json();
        o.textContent = d.response || d.error;
    } catch(e) { o.textContent = 'Error'; }
}

async function searchFiles() {
    const q = document.getElementById('fileq').value;
    const o = document.getElementById('fout');
    if (!q) return toast(' Enter search');
    o.classList.add('show');
    o.textContent = 'Searching...';
    try {
        const r = await fetch('/api/files/search', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({query: q})
        });
        const d = await r.json();
        o.innerHTML = d.files?.map(f => ' ' + f).join('<br>') || 'None';
    } catch(e) { o.textContent = 'Error'; }
}

async function runCode() {
    const c = document.getElementById('code').value;
    const o = document.getElementById('cout');
    if (!c) return toast(' Enter code');
    o.classList.add('show');
    o.textContent = 'Running...';
    try {
        const r = await fetch('/api/code/execute', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({code: c})
        });
        const d = await r.json();
        o.textContent = d.output || d.error || 'Done';
    } catch(e) { o.textContent = 'Error'; }
}

async function sys(a) {
    if (!confirm('Sure?')) return;
    await fetch('/api/system/control', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({action: a})
    });
    toast(' ' + a);
    closeModal();
}

function toast(msg) {
    const t = document.getElementById('toast');
    document.getElementById('tmsg').textContent = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 3000);
}

setInterval(updateStats, 5000);
setInterval(updateTime, 1000);
updateStats();
updateTime();
setTimeout(() => toast(' Ready'), 1000);
