'use strict';
/*
 * 생각의 방 : The Mystery Manor — 온라인 합동 서버
 *  - 외부 패키지 없이 Node.js(14+)만으로 동작합니다.  실행: node server.js  (기본 포트 3000, PORT 환경변수로 변경)
 *  - 정적 파일(index.html, assets/)을 서빙하고, 같은 포트에서 WebSocket(방 코드 기반 2인 방)을 처리합니다.
 *  - 공유 상태(열린 문 · 단서 · 수첩 · 힌트)는 "합집합" 방식으로 병합하므로 한쪽이 먼저 풀어도 서로 덮어쓰지 않습니다.
 */
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const os = require('os');

const PORT = Number(process.env.PORT) || 3000;
const ROOT = __dirname;
const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.gif': 'image/gif', '.svg': 'image/svg+xml', '.ico': 'image/x-icon',
  '.json': 'application/json; charset=utf-8', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.wav': 'audio/wav', '.txt': 'text/plain; charset=utf-8'
};

/* ---------------- 입장 비밀번호 ---------------- */
// 환경변수 GAME_PASSWORD로 바꿀 수 있고, 빈 값이면 잠금이 꺼진다
const GAME_PASSWORD = process.env.GAME_PASSWORD ?? '1208';
const ALERT_WEBHOOK_URL = process.env.ALERT_WEBHOOK_URL || '';
// 서버만 아는 임의의 키로 서명해서, 쿠키를 직접 만들 수 없게 한다
const AUTH_COOKIE = 'room_auth=' + crypto.createHmac('sha256', crypto.randomBytes(32)).update(GAME_PASSWORD).digest('hex');
const isAuthorized = req => !GAME_PASSWORD || String(req.headers.cookie || '').split(';').some(p => p.trim() === AUTH_COOKIE);

// 같은 접속자가 5번 틀리면 15분 잠금. IP를 바꿔 가며 시도하는 경우를 위해 전체 30번 상한도 둔다
const MAX_TRIES = 5, TOTAL_MAX_TRIES = 30, LOCK_MS = 15 * 60 * 1000;
const failures = new Map();
function failureRecord(key) {
  const now = Date.now();
  for (const [k, v] of failures) if (v.resetAt <= now) failures.delete(k);
  if (!failures.has(key)) failures.set(key, { count: 0, resetAt: now + LOCK_MS });
  return failures.get(key);
}
function sendAlert(text) {
  console.warn('[비밀번호 경고] ' + text);
  if (!ALERT_WEBHOOK_URL || typeof fetch !== 'function') return;
  fetch(ALERT_WEBHOOK_URL, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ content: text }), signal: AbortSignal.timeout(5000) })
    .then(r => { if (!r.ok) console.error('알림 전송 실패: HTTP ' + r.status); })
    .catch(e => console.error('알림 전송 실패: ' + e.message));
}
function sendLoginPage(res, status, message) {
  res.writeHead(status, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(`<!doctype html>
<html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>생각의 방 · 비밀번호</title>
<style>
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;padding:20px;background:#17121f;font-family:serif;color:#eadfc6}
form{width:100%;max-width:320px;padding:32px 24px;border:3px double #a98a4f;background:#241b30;text-align:center}
h1{margin:0 0 8px;font-size:28px}
input,button{width:100%;margin-top:12px;padding:14px;font:inherit;font-size:18px;border:1px solid #a98a4f}
input{background:#17121f;color:inherit;text-align:center}
button{background:#a98a4f;color:#17121f;font-weight:700;cursor:pointer}
p{margin:0}
.error{margin-top:12px;color:#ff9a9a}
</style></head><body>
<form method="post" action="/login">
<h1>생각의 방</h1>
<p>비밀번호를 입력해 주세요</p>
<input type="password" name="password" inputmode="numeric" autocomplete="current-password" aria-label="비밀번호" required autofocus>
<button type="submit">들어가기</button>
${message ? `<p class="error" role="alert">${message}</p>` : ''}
</form></body></html>`);
}
function handleLogin(req, res) {
  let body = '';
  req.on('data', d => { body += d; if (body.length > 1024) req.destroy(); });
  req.on('end', () => {
    // Render는 Cloudflare를 거치므로 cf-connecting-ip가 실제 접속 주소
    const ip = String(req.headers['cf-connecting-ip'] || req.socket.remoteAddress || 'unknown');
    const mine = failureRecord('ip:' + ip), total = failureRecord('total');
    const isLocked = () => mine.count >= MAX_TRIES || total.count >= TOTAL_MAX_TRIES;
    const locked = () => sendLoginPage(res, 429, '너무 많이 틀렸어요. 15분 뒤에 다시 시도해 주세요.');
    if (isLocked()) return locked(); // 잠긴 동안에는 맞는 비밀번호도 받지 않는다
    if (new URLSearchParams(body).get('password') !== GAME_PASSWORD) {
      mine.count++; total.count++;
      const when = new Date().toLocaleString('ko-KR', { timeZone: 'Asia/Seoul' });
      if (mine.count === MAX_TRIES) { mine.resetAt = Date.now() + LOCK_MS; sendAlert(`🚨 생각의 방: 비밀번호를 ${MAX_TRIES}번 틀려서 15분간 잠겼어요. (${when}, IP ${ip})`); }
      if (total.count === TOTAL_MAX_TRIES) { total.resetAt = Date.now() + LOCK_MS; sendAlert(`🚨 생각의 방: 전체 비밀번호 오류가 ${TOTAL_MAX_TRIES}번이라 15분간 모든 로그인을 막았어요. (${when})`); }
      if (isLocked()) return locked();
      return sendLoginPage(res, 401, `비밀번호가 틀렸어요. ${MAX_TRIES - mine.count}번 남았어요.`);
    }
    failures.delete('ip:' + ip);
    const secure = req.headers['x-forwarded-proto'] === 'https' ? '; Secure' : '';
    res.writeHead(303, { Location: '/', 'Set-Cookie': AUTH_COOKIE + '; Path=/; HttpOnly; SameSite=Lax' + secure, 'Cache-Control': 'no-store' });
    res.end();
  });
}

/* ---------------- 정적 파일 ---------------- */
const server = http.createServer((req, res) => {
  let u;
  try { u = decodeURIComponent((req.url || '/').split('?')[0]); } catch (e) { res.writeHead(400); return res.end('Bad request'); }
  if (u === '/healthz') { res.writeHead(200, { 'Content-Type': 'text/plain' }); return res.end('ok'); }
  if (u === '/login' && req.method === 'POST') return handleLogin(req, res);
  if (!isAuthorized(req)) return sendLoginPage(res, 200);
  if (u === '/' || u === '/login') u = '/index.html';
  // index.html 과 assets/ 아래 파일만 공개 (server.js, tools/ 등은 노출하지 않음)
  if (u !== '/index.html' && !u.startsWith('/assets/')) { res.writeHead(404); return res.end('Not found'); }
  const file = path.normalize(path.join(ROOT, u));
  if (!file.startsWith(ROOT + path.sep)) { res.writeHead(403); return res.end('Forbidden'); }
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end('Not found'); }
    res.writeHead(200, {
      'Content-Type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream',
      'Cache-Control': u === '/index.html' ? 'no-cache' : 'public, max-age=300'
    });
    res.end(data);
  });
});

/* ---------------- 최소 WebSocket (RFC 6455) ---------------- */
const GUID = '258EAFA5-E914-47DA-95CA-C5AB0DC85B11';
const MAX_PAYLOAD = 64 * 1024;

class Conn {
  constructor(socket) {
    this.socket = socket; this.buf = Buffer.alloc(0); this.frag = []; this.fragOp = 0;
    this.alive = true; this.closed = false; this.msgs = 0;
    this.room = null; this.slot = -1; this.name = '탐험가'; this.pos = null;
    socket.setNoDelay(true);
    socket.on('data', d => this.onData(d));
    socket.on('close', () => this.onClose());
    socket.on('error', () => this.onClose());
  }
  onData(d) {
    this.alive = true;
    this.buf = Buffer.concat([this.buf, d]);
    for (;;) {
      const b = this.buf;
      if (b.length < 2) return;
      const fin = (b[0] & 0x80) !== 0, op = b[0] & 0x0f, masked = (b[1] & 0x80) !== 0;
      let len = b[1] & 0x7f, off = 2;
      if (len === 126) { if (b.length < 4) return; len = b.readUInt16BE(2); off = 4; }
      else if (len === 127) { if (b.length < 10) return; len = Number(b.readBigUInt64BE(2)); off = 10; }
      if (len > MAX_PAYLOAD) return this.close(1009);
      if (!masked) return this.close(1002); // 클라이언트 프레임은 반드시 마스킹
      if (b.length < off + 4 + len) return;
      const mask = b.subarray(off, off + 4);
      const payload = Buffer.alloc(len);
      for (let i = 0; i < len; i++) payload[i] = b[off + 4 + i] ^ mask[i & 3];
      this.buf = b.subarray(off + 4 + len);
      if (op === 0x8) return this.close(1000);
      if (op === 0x9) { this.sendFrame(0xA, payload); continue; }
      if (op === 0xA) continue;
      if (op === 0x1 || op === 0x2) { this.frag = [payload]; this.fragOp = op; }
      else if (op === 0x0) { this.frag.push(payload); }
      else return this.close(1002);
      if (fin) {
        const full = Buffer.concat(this.frag); this.frag = [];
        if (this.fragOp === 0x1) this.onText(full.toString('utf8'));
      }
    }
  }
  onText(s) {
    if (++this.msgs > 80) return; // 초당 80개 초과는 무시 (남용 방지)
    let m; try { m = JSON.parse(s); } catch (e) { return; }
    if (m && typeof m === 'object') handle(this, m);
  }
  sendFrame(op, payload) {
    if (this.closed || this.socket.destroyed) return;
    const n = payload.length; let h;
    if (n < 126) h = Buffer.from([0x80 | op, n]);
    else if (n < 65536) { h = Buffer.alloc(4); h[0] = 0x80 | op; h[1] = 126; h.writeUInt16BE(n, 2); }
    else { h = Buffer.alloc(10); h[0] = 0x80 | op; h[1] = 127; h.writeBigUInt64BE(BigInt(n), 2); }
    try { this.socket.write(Buffer.concat([h, payload])); } catch (e) { /* ignore */ }
  }
  send(o) { this.sendFrame(0x1, Buffer.from(JSON.stringify(o))); }
  close(code) {
    if (this.closed) return;
    const p = Buffer.alloc(2); p.writeUInt16BE(code || 1000);
    this.sendFrame(0x8, p);
    try { this.socket.end(); } catch (e) { /* ignore */ }
    setTimeout(() => { try { this.socket.destroy(); } catch (e) { /* ignore */ } }, 500).unref();
    this.onClose();
  }
  onClose() {
    if (this.closed) return;
    this.closed = true;
    leaveRoom(this);
  }
}

server.on('upgrade', (req, socket) => {
  const key = req.headers['sec-websocket-key'];
  if (!key || String(req.headers.upgrade || '').toLowerCase() !== 'websocket') { socket.destroy(); return; }
  if (!isAuthorized(req)) { socket.end('HTTP/1.1 401 Unauthorized\r\nConnection: close\r\n\r\n'); return; }
  const accept = crypto.createHash('sha1').update(key + GUID).digest('base64');
  socket.write('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ' + accept + '\r\n\r\n');
  const c = new Conn(socket);
  clients.add(c);
  socket.on('close', () => clients.delete(c));
});

const clients = new Set();
setInterval(() => { for (const c of clients) c.msgs = 0; }, 1000).unref(); // 메시지 속도 제한 초기화
setInterval(() => { // 25초마다 연결 확인: 응답 없는 연결은 정리
  for (const c of clients) {
    if (!c.alive) { try { c.socket.destroy(); } catch (e) { /* ignore */ } c.onClose(); clients.delete(c); continue; }
    c.alive = false; c.sendFrame(0x9, Buffer.alloc(0));
  }
}, 25000).unref();

/* ---------------- 방 / 게임 상태 ---------------- */
const rooms = new Map();
const CODE_CHARS = 'ABCDEFGHJKLMNPQRSTUVWXYZ';
function newCode() {
  for (let t = 0; t < 200; t++) {
    let c = ''; for (let i = 0; i < 4; i++) c += CODE_CHARS[crypto.randomInt(CODE_CHARS.length)];
    if (!rooms.has(c)) return c;
  }
  return null;
}
const cleanName = n => String(n == null ? '' : n).replace(/[<>&"'\u0000-\u001f]/g, '').trim().slice(0, 8) || '탐험가';
const pub = r => ({ doors: [...r.doors], c: r.c, n: r.n, bd: r.bd, hl: r.hl });

function merge(r, st) {
  if (!st || typeof st !== 'object') return;
  if (Array.isArray(st.doors)) for (const i of st.doors) if (Number.isInteger(i) && i >= 0 && i < 256) r.doors.add(i);
  if (st.c && typeof st.c === 'object') for (const k of Object.keys(st.c)) if (st.c[k] && /^[A-Za-z0-9_]{1,8}$/.test(k) && Object.keys(r.c).length < 96) r.c[k] = true;
  if (Array.isArray(st.n)) for (const x of st.n) if (typeof x === 'string' && x.length <= 200 && !r.n.includes(x) && r.n.length < 64) r.n.push(x);
  if (st.bd) r.bd = true;
  if (Array.isArray(st.hl)) for (let i = 0; i < 3; i++) { const v = Number(st.hl[i]); if (v > r.hl[i] && v <= 2) r.hl[i] = Math.floor(v); }
}

function other(c) { const r = c.room; return r ? r.players.find(p => p && p !== c) || null : null; }

function leaveRoom(c) {
  const r = c.room; if (!r) return;
  r.players[c.slot] = null;
  c.room = null;
  const o = r.players.find(Boolean);
  if (o) o.send({ t: 'left', name: c.name });
  r.lastActive = Date.now();
  if (!o && !r.started) rooms.delete(r.code); // 시작 전 빈 방은 즉시 삭제, 시작된 방은 재접속을 위해 잠시 보관
}

function handle(c, m) {
  switch (m.t) {
    case 'create': {
      if (c.room) leaveRoom(c);
      const code = newCode();
      if (!code) return c.send({ t: 'err', msg: '방을 만들 수 없습니다. 잠시 후 다시 시도하세요.' });
      const r = { code, players: [c, null], doors: new Set(), c: {}, n: [], bd: false, hl: [0, 0, 0], started: false, lastActive: Date.now() };
      rooms.set(code, r);
      c.room = r; c.slot = 0; c.name = cleanName(m.name); c.pos = null;
      c.send({ t: 'created', code, slot: 1 });
      break;
    }
    case 'join': {
      if (c.room) leaveRoom(c);
      const code = String(m.code || '').toUpperCase().slice(0, 4);
      const r = rooms.get(code);
      if (!r) return c.send({ t: 'err', msg: '해당 코드의 방이 없습니다.' });
      const slot = r.players[0] ? (r.players[1] ? -1 : 1) : 0;
      if (slot < 0) return c.send({ t: 'err', msg: '방이 가득 찼습니다.' });
      c.name = cleanName(m.name); c.room = r; c.slot = slot; c.pos = null;
      const host = r.players.find(p => p && p !== c) || null;
      const wasStarted = r.started;
      r.players[slot] = c; r.started = true; r.lastActive = Date.now();
      c.send({ t: 'joined', code, slot: slot + 1, started: wasStarted, state: pub(r), peer: host ? { name: host.name, slot: host.slot + 1, pos: host.pos } : null });
      if (host) host.send({ t: 'peer', name: c.name, slot: slot + 1, state: pub(r), pos: null });
      break;
    }
    case 'pos': {
      const r = c.room; if (!r) return;
      const f = m.f | 0, x = Number(m.x), y = Number(m.y), d = m.d | 0, a = Number(m.a) || 0;
      if (!(f >= 0 && f <= 2) || !isFinite(x) || !isFinite(y)) return;
      c.pos = { f, x, y, d };
      const o = other(c);
      if (o) o.send({ t: 'pos', f, x, y, d, a });
      break;
    }
    case 'sync': {
      const r = c.room; if (!r) return;
      merge(r, m.state);
      const st = pub(r);
      for (const p of r.players) if (p) p.send({ t: 'state', state: st });
      break;
    }
    case 'end': {
      const r = c.room; if (!r) return;
      for (const p of r.players) if (p) p.send({ t: 'end' });
      break;
    }
  }
}

setInterval(() => { // 오래 비어 있는 방 정리 (10분)
  const now = Date.now();
  for (const [code, r] of rooms) if (!r.players.some(Boolean) && now - r.lastActive > 10 * 60 * 1000) rooms.delete(code);
}, 60 * 1000).unref();

server.listen(PORT, () => {
  console.log('생각의 방 : The Mystery Manor 서버 실행 중');
  console.log('  이 PC      : http://localhost:' + PORT);
  for (const list of Object.values(os.networkInterfaces()))
    for (const i of list || []) if (i.family === 'IPv4' && !i.internal) console.log('  같은 와이파이 : http://' + i.address + ':' + PORT);
  console.log('  (인터넷의 친구와 하려면 Render·Railway·Fly.io 같은 곳에 올리거나 ngrok/cloudflared 터널을 쓰세요)');
});
