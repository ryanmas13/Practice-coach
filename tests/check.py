"""Automated checks for Practice Coach. Run from the repo root: python3 tests/check.py
Needs Python Playwright with Chromium. Uses made-up sound, not a real instrument."""
import functools, http.server, math, pathlib, struct, tempfile, threading, wave
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
handler.log_message = lambda *a: None
server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{server.server_address[1]}/index.html'
failures, errors = [], []

def check(name, ok, got=''):
    print('ok  ' if ok else 'FAIL', name, '' if ok else f'(got: {got})')
    if not ok: failures.append(name)

def tone(path, freq, secs=8, rate=48000):
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(b''.join(struct.pack('<h', int(8000 * sum(math.sin(2*math.pi*freq*k*i/rate)/k for k in (1, 2, 3, 4)))) for i in range(rate * secs)))

def open_app(p, sound=None):
    args = ['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream']
    if sound: args.append(f'--use-file-for-fake-audio-capture={sound}')
    browser = p.chromium.launch(args=args)
    page = browser.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(URL)
    return browser, page

def tuner(p, tmp):
    cases = [('viola', 'C', 130.81, 0), ('viola', 'G', 196.0, 0), ('viola', 'D', 293.66, -20), ('viola', 'A', 440, 35),
             ('violin', 'G', 196.0, 0), ('violin', 'D', 293.66, 0), ('violin', 'A', 440, -20), ('violin', 'E', 659.26, 0)]
    for i, (instrument, string, freq, cents) in enumerate(cases):
        sound = tmp / f'{i}.wav'; tone(sound, freq * 2 ** (cents / 1200))
        browser, page = open_app(p, sound)
        page.evaluate("i => localStorage.setItem('pc_settings', JSON.stringify({instrument: i}))", instrument); page.reload()
        page.click('#tuneBtn'); page.wait_for_timeout(1500)
        want = 'In tune!' if cents == 0 else 'Flat' if cents < 0 else 'Sharp'
        got = (page.inner_text('#tString'), page.inner_text('#tMsg'))
        check(f'tuner: {instrument} {string} {cents:+d} cents', got[0] == string and got[1].startswith(want), got)
        browser.close()

def weekly_goal(p):
    browser, page = open_app(p)
    check('weekly: new player is welcomed', page.inner_text('#week').startswith('Welcome'), page.inner_text('#week'))
    cases = [([9], 'Try for 2 days'), ([0], 'Just one more day'), ([0, 0, 2], 'Great work'), ([0, 2, 6], 'You inspire me'), ([7], '0 days')]
    for days_ago, want in cases:
        page.evaluate("""a => localStorage.setItem('pc_log', JSON.stringify(a.map(n => {
            const d = new Date(); d.setHours(12,0,0,0); d.setDate(d.getDate()-n); return {d: d.toISOString(), secs: 60}; })))""", days_ago)
        page.reload()
        check(f'weekly: practiced {days_ago} days ago', want in page.inner_text('#week'), page.inner_text('#week'))
    browser.close()

def speeds(p):
    browser, page = open_app(p)
    at = lambda: page.inner_text('.speed.on')
    def runs(color, n, pct=80):
        for _ in range(n): page.evaluate("([c, p]) => window.finish({color: c, text: '', pct: p}, {bpm: 58, mode: 'scale'})", [color, pct])
    check('speeds: starts at Practice', at() == 'Practice', at())
    check('speeds: Perform cannot be tapped', page.locator('.speed').nth(2).is_disabled())
    saved = page.evaluate("() => { sessionStart = Date.now() - 20000; window.finish({color: 'yellow', text: '', pct: null}, {bpm: 58, level: 1, mode: 'scale'}); return JSON.parse(localStorage.getItem('pc_log')).slice(-1)[0]; }")
    check('speeds: saved take records its level', saved.get('level') == 1, saved)
    page.evaluate("localStorage.clear()"); page.reload()
    runs('green', 2); runs('green', 1, None)
    check('speeds: unheard take does not count', at() == 'Practice' and page.locator('#dots i.on').count() == 2, at())
    runs('yellow', 1); runs('green', 2)
    check('speeds: yellow restarts the count', at() == 'Practice', at())
    runs('green', 1); check('speeds: 3 greens move up', at() == 'Perform', at())
    runs('red', 2); check('speeds: 2 reds do not move down', at() == 'Perform', at())
    runs('red', 1); check('speeds: 3 reds move down', at() == 'Practice', at())
    page.locator('.speed').nth(0).click()
    check('speeds: slower can be tapped', at() == 'Learn', at())
    page.reload(); check('speeds: level is remembered', at() == 'Learn', at())
    page.click('#big'); page.wait_for_timeout(800)
    check('speeds: locked while playing', all(b.is_disabled() for b in page.locator('.lvl').all()))
    page.click('#big'); page.wait_for_timeout(1200)
    check('basic: Stop shows a result', page.locator('#result').is_visible())
    browser.close()

def modes(p):
    browser, page = open_app(p)
    state = lambda: (page.inner_text('.mode.on'), page.inner_text('.speed.on'), page.inner_text('#tempoLine'))
    page.evaluate("localStorage.setItem('pc_settings', JSON.stringify({bpm: 80, songBpm: 60, mode: 'piece'}))"); page.reload()
    check('modes: opens on Scales', state() == ('Scales', 'Practice', 'Beat: 64 · Scales'), state())
    for _ in range(3): page.evaluate("window.finish({color: 'green', text: '', pct: 90}, {bpm: 64, mode: 'scale'})")
    page.click('[data-mode=piece]')
    check('modes: Song has its own tempo and level', state() == ('Song', 'Practice', 'Beat: 48 · Song'), state())
    page.locator('.speed').nth(0).click(); page.click('[data-mode=scale]')
    check('modes: Scales keeps its level', state() == ('Scales', 'Perform', 'Beat: 80 · Scales'), state())
    page.reload(); page.click('[data-mode=piece]')
    check('modes: Song level is remembered', state() == ('Song', 'Learn', 'Beat: 36 · Song'), state())
    browser.close()

# Feed analyze() a made-up take: count-in clicks, then an A on every beat (or faster than the beat).
TAKE = """gap => {
  const sr = new AudioContext().sampleRate, period = 60/72, start = 0.5, first = start + 4*period;
  const x = new Float32Array(Math.ceil(sr*(first + 14*period)));
  for(let k=0;k<4;k++){ const i0 = Math.round((start+k*period)*sr); for(let i=0;i<sr*0.02;i++) x[i0+i] = (Math.random()*2-1)*0.5*Math.exp(-i/(sr*0.005)); }
  for(let n=0;n<12;n++){ const i0 = Math.round((first+n*period*gap)*sr), len = Math.round(period*gap*0.7*sr);
    for(let i=0;i<len;i++) x[i0+i] = 0.3*Math.sin(2*Math.PI*440*i/sr)*Math.min(1, i/(sr*0.005), (len-i)/(sr*0.02)); }
  const beats = []; for(let k=0;k<17;k++) beats.push({t: start+k*period, inCount: k<4});
  const r = window.analyze([{t:0, d:x}], {start, period, bpb:4, countIn:4, beats, bpm:72, perBeat:1, pattern:'always', mode:'scale', stopAt: first+12*period});
  return [r.color, r.text];
}"""

def feedback(p):
    browser, page = open_app(p)
    page.click('#tuneBtn'); page.wait_for_timeout(800); page.click('#tDone')  # sets up audio
    color, text = page.evaluate(TAKE, 1.0)
    check('feedback: on the beat is green', color == 'green', (color, text))
    color, text = page.evaluate(TAKE, 0.8)
    check('feedback: too fast says rushed', 'rushed' in text, (color, text))
    browser.close()

with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    tuner(p, pathlib.Path(tmp)); weekly_goal(p); speeds(p); modes(p); feedback(p)
check('no errors on the page', not errors, errors)
print(f'\n{len(failures)} failed' if failures else '\nAll checks passed')
raise SystemExit(1 if failures else 0)
