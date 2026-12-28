"""Word Garden: experimental Anki deck-browser appearance."""
from datetime import date, datetime, time, timedelta
from aqt import gui_hooks, mw
from aqt.deckbrowser import DeckBrowser


def render_dashboard(browser, content):
    today = date.today()
    start = today - timedelta(days=111)
    since = int(datetime.combine(start, time.min).timestamp() * 1000)
    entries = browser.mw.col.db.all(
        "select id, time from revlog where id >= ? and type in (0,1,2,3)", since
    )
    counts = {}
    seconds_today = 0
    for timestamp, duration in entries:
        day = datetime.fromtimestamp(timestamp / 1000).date()
        if start <= day <= today:
            counts[day] = counts.get(day, 0) + 1
            if day == today:
                seconds_today += max(0, duration or 0) / 1000
    cells = []
    for offset in range(112):
        day = start + timedelta(days=offset)
        count = counts.get(day, 0)
        level = 0 if not count else 1 if count < 10 else 2 if count < 30 else 3
        cells.append(f'<span class="wg-l{level}" title="{day.isoformat()}: {count} reviews"></span>')
    cells_html = ''.join(cells)
    today_count = counts.get(today, 0)
    minutes = round(seconds_today / 60)
    content.stats = f'''<div id="wg-dashboard">
      <aside class="wg-sidebar"><div class="wg-brand">✿ <b>Word Garden</b></div>
        <nav class="wg-nav" aria-label="Navigation">
        <button class="wg-active" onclick="pycmd('wordgarden:decks')">⌂ &nbsp; Decks</button>
        <button onclick="pycmd('wordgarden:add')">✎ &nbsp; Add Cards</button>
        <button onclick="pycmd('wordgarden:browse')">⌕ &nbsp; Browse</button>
        <button onclick="pycmd('wordgarden:stats')">▥ &nbsp; Statistics</button>
        <button onclick="pycmd('wordgarden:sync')">⟳ &nbsp; Sync</button></nav></aside>
      <main class="wg-main"><div class="wg-top">MY STUDY SPACE / HOME <span>✿ &nbsp; USER</span></div>
        <section class="wg-hero"><small>✦ &nbsp; WELCOME BACK</small><h1>Ready to study? ✨</h1></section>
        <div class="wg-grid"><section><h2>📚 &nbsp; My decks</h2><div id="wg-decks"></div></section>
        <section><h2>🌱 &nbsp; Activity</h2><div class="wg-panel"><h3>Study history <small>Last 112 days</small></h3>
        <div class="wg-heat">{cells_html}</div><div class="wg-legend">Less &nbsp; ▫ ▪ &nbsp; More</div></div>
        <div class="wg-summary"><div>✦ &nbsp; Studied today<strong>{today_count} <small>reviews</small></strong></div>
        <div>♡ &nbsp; Study time<strong>{minutes} <small>min</small></strong></div></div></section></div>
        <p class="wg-foot">Word Garden · Preview</p></main></div>
      <script>setTimeout(function(){{const dash=document.getElementById('wg-dashboard');
      const table=dash && dash.parentElement.querySelector('table');
      if(table)document.getElementById('wg-decks').appendChild(table);
      if(dash)document.body.appendChild(dash);}},0);</script>'''


def style(web_content, context):
    if isinstance(context, DeckBrowser):
        web_content.head += '<style>' + CSS + '</style>'


def dispatch(handled, message, context):
    if handled[0] or not isinstance(context, DeckBrowser):
        return handled
    actions = {'wordgarden:decks': 'decks', 'wordgarden:add': 'add',
               'wordgarden:browse': 'browse', 'wordgarden:stats': 'stats',
               'wordgarden:sync': 'sync'}
    command = actions.get(message)
    if command is None:
        return handled
    mw.toolbar._linkHandler(command)
    return (True, None)


def update_toolbar(state, old_state):
    # The custom navigation currently exists only on the deck browser.
    mw.toolbarWeb.setVisible(state != 'deckBrowser')


CSS = '''
body {background:#f8f5ff!important;color:#393151!important;font-family:"Segoe UI",sans-serif!important;margin:0!important}
body>center {display:none} #wg-dashboard {display:flex;min-height:100vh;text-align:left;color:#393151}
.wg-sidebar {width:210px;flex-shrink:0;background:white;border-right:1px solid #eee8f5;padding:29px 18px;box-sizing:border-box}
.wg-brand {font-size:18px;color:#654a99;margin-bottom:33px}.wg-nav button{display:block;width:100%;padding:13px;border:0;background:transparent;text-align:left;border-radius:13px;color:#716880;font-family:inherit;font-weight:700;font-size:14px;cursor:pointer}.wg-nav button:hover,.wg-nav button:focus-visible{background:#f7f2ff}.wg-nav .wg-active{background:#f1eaff;color:#7854c6}
.wg-main{padding:32px 4%;flex:1;min-width:0}.wg-top{color:#9a91aa;font-size:11px;font-weight:700;margin-bottom:22px}.wg-top span{float:right;color:#756887;background:#fff;border-radius:20px;padding:8px 14px;margin-top:-8px}
.wg-hero{border-radius:24px;background:#e9dcff;padding:28px 32px;min-height:95px}.wg-hero small{color:#8d6dc7;font-size:11px;font-weight:bold;letter-spacing:.1em}.wg-hero h1{font-size:27px;margin:15px 0;color:#393151}
.wg-grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(240px,.8fr);gap:24px;margin-top:27px}.wg-grid h2{font-size:18px;margin:0 0 14px}#wg-decks table{width:100%;border-collapse:separate;border-spacing:0 10px;font-size:14px}#wg-decks tr.deck td{background:#fff;padding:16px 8px;border-top:1px solid #eee9f4;border-bottom:1px solid #eee9f4}#wg-decks tr.deck td:first-child{border-left:1px solid #eee9f4;border-radius:16px 0 0 16px}#wg-decks tr.deck td:last-child{border-right:1px solid #eee9f4;border-radius:0 16px 16px 0}#wg-decks a.deck{color:#393151!important;font-weight:700;text-decoration:none}#wg-decks th{font-size:11px;color:#9a91aa}#wg-decks .top-level-drag-row{display:none}#wg-decks .new-count{color:#4999a9}#wg-decks .learn-count{color:#d27589}#wg-decks .review-count{color:#8060c9}
.wg-panel{background:#fff;border:1px solid #eee9f4;border-radius:20px;padding:20px}.wg-panel h3{font-size:14px;margin:0 0 20px}.wg-panel h3 small{float:right;font-size:10px;color:#aaa0b5;font-weight:normal}.wg-heat{display:grid;grid-template-columns:repeat(16,1fr);gap:4px}.wg-heat span{aspect-ratio:1;border-radius:3px;background:#f0edf5}.wg-heat .wg-l1{background:#eadcf8}.wg-heat .wg-l2{background:#cbb1ed}.wg-heat .wg-l3{background:#a980df}.wg-legend{font-size:10px;color:#aaa0b5;text-align:right;margin-top:14px}.wg-summary{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}.wg-summary>div{background:#fff1d9;border-radius:16px;padding:15px;color:#a1929c;font-size:11px}.wg-summary>div+div{background:#fcecf1}.wg-summary strong{display:block;color:#393151;font-size:24px;margin-top:8px}.wg-summary strong small{font-size:11px;color:#a1929c}.wg-foot{text-align:right;font-size:10px;color:#aaa0b5;margin-top:24px}@media(max-width:780px){.wg-sidebar{width:145px}.wg-grid{grid-template-columns:1fr}}@media(max-width:500px){.wg-sidebar{width:110px;padding:18px 8px}.wg-nav button{font-size:12px;padding:10px 6px}.wg-main{padding:20px 3%}}
/* Reset Anki's global table and button styles within this dashboard. */
#wg-dashboard, #wg-dashboard * {box-sizing:border-box}
#wg-dashboard .wg-sidebar {width:210px;min-width:0}
#wg-dashboard .wg-nav {display:flex;flex-direction:column;gap:6px}
#wg-dashboard .wg-nav button {appearance:none;min-width:0;max-width:100%;width:100%;margin:0;box-shadow:none;line-height:1.4;white-space:normal}
#wg-dashboard .wg-main, #wg-dashboard .wg-grid > section, #wg-decks {min-width:0}
#wg-dashboard .wg-grid {grid-template-columns:minmax(0,1.3fr) minmax(0,.8fr);align-items:start;gap:24px}
#wg-decks table {table-layout:auto;max-width:100%;margin:0!important;padding:0!important;background:transparent!important;border:0!important;box-shadow:none!important;border-radius:0!important}
#wg-decks table th, #wg-decks table td {box-sizing:border-box}
#wg-decks table th {background:transparent!important;border:0!important;padding:5px 8px!important;white-space:nowrap}
#wg-decks table tr.deck td {background:#fff!important;box-shadow:none!important}
#wg-decks table .decktd {overflow-wrap:anywhere}
#wg-decks table .opts {width:34px;min-width:34px}
#wg-dashboard .wg-panel, #wg-dashboard .wg-summary > div {min-width:0}
@media(max-width:900px) {#wg-dashboard .wg-grid{grid-template-columns:minmax(0,1fr)} #wg-dashboard .wg-sidebar{width:150px}}
@media(max-width:500px) {#wg-dashboard .wg-sidebar{width:110px;padding:18px 8px} #wg-dashboard .wg-nav button{font-size:12px;padding:10px 6px} #wg-dashboard .wg-main{padding:20px 3%} #wg-decks{overflow-x:auto} #wg-decks table{min-width:310px}}
'''

gui_hooks.deck_browser_will_render_content.append(render_dashboard)
gui_hooks.webview_will_set_content.append(style)
gui_hooks.webview_did_receive_js_message.append(dispatch)
gui_hooks.state_did_change.append(update_toolbar)
