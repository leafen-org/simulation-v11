// v11(30명) 화면 도구 — v10 본판 바탕(자리 36·쉼 300초). v10에서 바뀐 것: 자리 32·쉼 150초, lastUrl 의 '#…' 지움, 다시 열 때 로그인 확인(signedOut).
// (아래는 10명 판 머리)  v10 10명 리허설 화면 도구 — 20명 판 driver.mjs 바탕. 사람마다 자기 폴더로 복사해 쓴다: persons/<slug>/tools/driver.mjs (make-person-dirs.py 가 복사).
// 띄우기:  source persons/<slug>/tools/env.sh && node persons/<slug>/tools/driver.mjs &      (백그라운드로)
// 쓰기:    curl -s --unix-socket persons/<slug>/tools/driver.sock -d '<async 함수 몸통>' http://x/
//          몸통의 인자: page, ctx, browser, shot, sleep, S, api — 돌려준 값이 JSON 으로 온다. 'QUIT' 이면 닫고 끝.
//          api.ctx('second') → 다른 로그인 묶음(예: 같은 서버의 둘째 계정) — 자기 프로필 폴더가 따로다. api.page = p 로 바꿈.
// 20명 판과 다른 점(로그인 저장 — 20명 판에서 드라이버가 다시 켜질 때 로그인을 잃음):
//  - 로그인 상태를 브라우저 프로필 폴더에 둔다: persons/<slug>/browser/profile/ (둘째 기기 profile-2/, 다른 묶음 profile-<묶음>/).
//    Playwright launchPersistentContext 라 쿠키·localStorage·IndexedDB 가 디스크에 바로 남는다 — 쉬다 닫혀도, 드라이버가 죽거나 다시 띄워져도,
//    탭(page)을 닫아도 로그인이 그대로다. (20명 판은 닫을 때만 browser/<묶음>.json 에 저장해서, 저장 전에 끊기면 잃었다.)
//  - 탭을 다 닫았거나 page 가 닫혀 있으면 다음 요청에 새 탭을 연다.
//  - 같은 사람·같은 기기의 드라이버가 이미 떠 있으면(pid 파일) 둘째 것은 뜨지 않고 알린다 — 한 프로필을 두 브라우저가 잡지 않게.
//  - 브라우저 자리 BROWSER_SLOTS 기본 14(10명 + 둘째 기기 셋이 함께 켜져도 기다림 없음). 자리는 ops/run/browser-slots.
// 그대로인 것: 첫 요청에 켜고 IDLE_SEC(기본 180초) 쉬면 닫는다(다시 요청하면 다시 켜서 마지막 주소로 — 결과에 relaunched:true).
//   엔진: SIM_ENGINE=chromium(헤드리스 셸) | webkit(Mac Safari·폰·태블릿 흉내 — SIM_DEVICE 는 Playwright 기기 이름) | firefox. 로캘·시간대는 SIM_LOCALE·SIM_TZ.
//   둘째 기기: SIM_PROFILE=2 로 하나 더 띄우면 SIM_SECOND('엔진:기기')를 쓰고 소켓 driver-2.sock·프로필 profile-2/ 가 따로다.
// 건드리지 않는 것: 자기 폴더(persons/<slug>/)와 브라우저 자리 말고는 아무것도. 다른 사람의 소켓·프로필을 열지 않는다.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { chromium, webkit, firefox, devices } from 'playwright-core';   // harness/package.json — 판 폴더에서 npm install

const toolsDir = path.dirname(new URL(import.meta.url).pathname);
const P = process.env.SIM_PERSON_DIR || path.dirname(toolsDir);
const REH = process.env.SIM_ROOT || path.resolve(P, '..', '..');
const slug = process.env.SIM_SLUG || path.basename(P);
const PROFILE = process.env.SIM_PROFILE && process.env.SIM_PROFILE !== '1' ? process.env.SIM_PROFILE : '';
const sock = path.join(toolsDir, PROFILE ? `driver-${PROFILE}.sock` : 'driver.sock');
const pidFile = path.join(toolsDir, PROFILE ? `driver-${PROFILE}.pid` : 'driver.pid');
const shotsDir = path.join(P, 'shots');
const stateDir = path.join(P, 'browser');
const slotDir = path.join(REH, 'ops', 'run', 'browser-slots');
const SLOTS = Number(process.env.BROWSER_SLOTS || 36);
const IDLE_MS = Number(process.env.IDLE_SEC || 300) * 1000;
const WAIT_MS = Number(process.env.SLOT_WAIT_SEC || 600) * 1000;
const [ENGINE, DEV] = PROFILE ? (process.env.SIM_SECOND || 'chromium:-').split(':') : [process.env.SIM_ENGINE || 'chromium', process.env.SIM_DEVICE || '-'];
const DEVICE = DEV && DEV !== '-' ? DEV : null;
if (DEVICE && !devices[DEVICE]) { console.error(`${DEVICE} 는 Playwright 기기가 아님`); process.exit(2); }
const HEADLESS_SHELL = process.env.SIM_HEADLESS_SHELL || '';   // 원래 판은 Playwright 의 chromium headless shell 을 직접 가리켰다. 비우면 Playwright 기본 크로미움
for (const d of [shotsDir, stateDir, slotDir]) fs.mkdirSync(d, { recursive: true });
fs.chmodSync(stateDir, 0o700);

const alive = pid => { try { process.kill(pid, 0); return true; } catch { return false; } };
// 같은 사람·같은 기기의 드라이버가 이미 떠 있으면 뜨지 않는다(한 프로필을 두 브라우저가 잡으면 크로미움이 거절하고, 로그인이 섞인다)
try {
  const old = Number(fs.readFileSync(pidFile, 'utf8').trim());
  if (old && old !== process.pid && alive(old) && fs.existsSync(sock)) {
    console.error(`드라이버가 이미 떠 있음(pid ${old}) — 그 소켓 ${path.basename(sock)} 을 그대로 쓴다`);
    process.exit(3);
  }
} catch {}
fs.writeFileSync(pidFile, String(process.pid));
try { fs.unlinkSync(sock); } catch {}

const S = { logs: [], lastUrl: {}, slot: null, launches: 0 };
let ctxs = {}, page = null, idleTimer = null;
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function takeSlot() {
  const start = Date.now();
  for (;;) {
    for (let i = 1; i <= SLOTS; i++) {
      const d = path.join(slotDir, `slot-${i}`);
      try { fs.mkdirSync(d); fs.writeFileSync(path.join(d, 'owner'), `${process.pid} ${slug}${PROFILE ? '#' + PROFILE : ''} ${new Date().toISOString()}\n`); S.slot = d; return Date.now() - start; }
      catch {
        try { const pid = Number(fs.readFileSync(path.join(d, 'owner'), 'utf8').split(' ')[0]); if (pid && !alive(pid)) { fs.rmSync(path.join(d, 'owner'), { force: true }); fs.rmdirSync(d); } } catch {}
      }
    }
    if (Date.now() - start > WAIT_MS) throw new Error(`browser slot wait over ${WAIT_MS / 1000}s (${SLOTS} slots busy)`);
    await sleep(2000 + Math.random() * 2000);
  }
}
function releaseSlot() {
  if (!S.slot) return;
  try { fs.rmSync(path.join(S.slot, 'owner'), { force: true }); fs.rmdirSync(S.slot); } catch {}
  S.slot = null;
}

function hook(p, tag = '') {
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') S.logs.push(`${tag}[${m.type()}] ${m.text()}`.slice(0, 400)); });
  p.on('pageerror', e => S.logs.push(`${tag}[pageerror] ${e.message}`.slice(0, 400)));
  p.on('framenavigated', f => { if (f === p.mainFrame()) S.lastUrl[p.__name || 'main'] = f.url().split('#')[0]; });  // 본판: '#…'(초대 토큰 등)은 남기지 않음
}

const profileDir = name => path.join(stateDir, `profile${PROFILE ? '-' + PROFILE : ''}${name === 'main' ? '' : '-' + name.replace(/[^A-Za-z0-9_-]/g, '_')}`);

// 묶음 하나 = 브라우저 프로필 폴더 하나(launchPersistentContext). 'main' 이 기본.
async function ctxNamed(name = 'main', opts = {}) {
  if (ctxs[name]) return ctxs[name];
  const base = DEVICE ? { ...devices[DEVICE] } : { viewport: { width: 1440, height: 900 } };
  delete base.defaultBrowserType;
  const launcher = ENGINE === 'webkit' ? webkit : ENGINE === 'firefox' ? firefox : chromium;
  const engineOpts = ENGINE === 'chromium' ? (HEADLESS_SHELL ? { executablePath: HEADLESS_SHELL } : {}) : {};
  const dir = profileDir(name);
  fs.mkdirSync(dir, { recursive: true }); fs.chmodSync(dir, 0o700);
  const c = await launcher.launchPersistentContext(dir, { headless: true, ...engineOpts, ...base,
    locale: process.env.SIM_LOCALE || 'en-US', timezoneId: process.env.SIM_TZ || 'UTC', ...opts });
  // 화면이 클립보드로만 내주는 값(예: '초대 링크 복사')을 사람이 읽게 이 탭에서 마지막으로 복사한 글을 window.__simClipboard 에 잡아 둔다
  // (실제 클립보드는 쓰지 않는다 — 헤드리스 WebKit 은 클립보드 권한을 줄 수 없다, 마른 점검 2 dry3 12-05). 페이지 동작은 바꾸지 않는다.
  await c.addInitScript(() => {
    const keep = t => { if (t) window.__simClipboard = String(t); };
    const cb = navigator.clipboard;
    if (cb && cb.writeText) { const w = cb.writeText.bind(cb); cb.writeText = t => { keep(t); return w(t); }; }
    window.addEventListener('copy', e => {
      const a = document.activeElement;
      const sel = a && (a.tagName === 'TEXTAREA' || a.tagName === 'INPUT') ? a.value.slice(a.selectionStart ?? 0, a.selectionEnd ?? a.value.length) : String(document.getSelection() || '');
      keep((e.clipboardData && e.clipboardData.getData('text/plain')) || sel);
    });
  });
  c.__name = name; ctxs[name] = c;
  c.on('close', () => { if (ctxs[name] === c) delete ctxs[name]; if (name === 'main') { page = null; if (!Object.keys(ctxs).length) releaseSlot(); } });
  return c;
}

async function mainPage() {
  const c = await ctxNamed('main');
  if (page && !page.isClosed()) return page;
  page = c.pages().find(p => !p.isClosed()) || await c.newPage();
  page.__name = 'main';
  if (!page.__hooked) { page.__hooked = true; hook(page); }
  return page;
}

async function ensure() {
  if (ctxs.main) { await mainPage(); return { relaunched: false, waitedMs: 0 }; }
  const waitedMs = S.slot ? 0 : await takeSlot();
  try { await mainPage(); } catch (e) { releaseSlot(); throw e; }
  S.launches++;
  const relaunched = S.launches > 1;
  if (relaunched && S.lastUrl.main && /^https?:/.test(S.lastUrl.main) && (page.url() === 'about:blank' || !page.url())) {
    try { await page.goto(S.lastUrl.main, { timeout: 30000 }); } catch {}
  }
  // 본판: 다시 열린 뒤 로그인이 살아 있는지 — 주소가 로그인·가입 화면이면 signedOut:true(결과에 실림). 그러면 서버 주소 첫 화면에서 다시 로그인한다.
  let signedOut = false;
  if (relaunched) { try { signedOut = /\/(login|signin|sign-in|auth)(\/|\?|$)/.test(new URL(page.url()).pathname) || !!(await page.$('input[type=email]')); } catch {} }
  return { relaunched, waitedMs, signedOut };
}

async function closeAll() {
  for (const c of Object.values(ctxs)) { try { await c.close(); } catch {} }
  ctxs = {}; page = null;
  releaseSlot();
}
function touchIdle() { clearTimeout(idleTimer); idleTimer = setTimeout(() => { closeAll().catch(() => {}); }, IDLE_MS); }

async function shot(name, opts = {}) {
  const p = path.join(shotsDir, name.endsWith('.png') ? name : name + '.png');
  await (opts.page || page).screenshot({ path: p, fullPage: !!opts.full });
  return p;
}
const api = {
  get page() { return page; }, set page(v) { page = v; if (!v.__hooked) { v.__hooked = true; hook(v); } },
  newPage: async (ctxName = 'main', name) => { const c = await ctxNamed(ctxName); const p = await c.newPage(); p.__name = name || ctxName; p.__hooked = true; hook(p, `[${p.__name}]`); return p; },
  ctx: ctxNamed, slot: () => S.slot, profile: profileDir,
};
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;

let queue = Promise.resolve();
const server = http.createServer((req, res) => {
  let body = '';
  req.on('data', c => body += c);
  req.on('end', () => {
    queue = queue.then(async () => {
      clearTimeout(idleTimer);
      let out;
      if (body.trim() === 'QUIT') {
        await closeAll(); res.setHeader('content-type', 'application/json'); res.end('{"ok":true,"result":"bye"}');
        server.close(); try { fs.unlinkSync(sock); } catch {} try { fs.unlinkSync(pidFile); } catch {} process.exit(0);
      }
      try {
        const st = await ensure();
        const fn = new AsyncFunction('page', 'ctx', 'browser', 'shot', 'sleep', 'S', 'api', body);
        const result = await fn(page, page.context(), page.context().browser(), shot, sleep, S, api);
        out = { ok: true, result, ...(st.relaunched ? { relaunched: true, lastUrl: S.lastUrl.main, signedOut: st.signedOut } : {}), ...(st.waitedMs > 1000 ? { waitedMs: st.waitedMs } : {}) };
      } catch (e) { out = { ok: false, error: String(e && e.stack || e).slice(0, 2500) }; }
      touchIdle();
      res.setHeader('content-type', 'application/json'); res.end(JSON.stringify(out, null, 1));
    });
  });
});
const bye = async () => { await closeAll().catch(() => {}); try { fs.unlinkSync(sock); } catch {} try { fs.unlinkSync(pidFile); } catch {} process.exit(0); };
process.on('SIGTERM', bye); process.on('SIGINT', bye);
server.listen(sock, () => console.log(`v11 driver ${slug}${PROFILE ? ' #' + PROFILE : ''} on ${sock} — ${ENGINE}${DEVICE ? ' ' + DEVICE : ''}, profile ${path.relative(P, profileDir('main'))}, slots ${SLOTS}, idle ${IDLE_MS / 1000}s`));
