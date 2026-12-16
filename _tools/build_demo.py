import sys; sys.argv=["x"]
from build_pages import page, DL
page("demo.html","demo","Try Prisma in your browser","Try the Prisma app in your browser: colour, presets, themes, optimizer, crosshair, overlay, games and binds.", f'''
<link rel="stylesheet" href="demo.css?v=10">
<div class="wrap page">
  <div class="demo-head"><div><h1>Try Prisma</h1><p class="muted">The real Prisma app layout, running in your browser. Every tab works. Turn on <b>Whole screen</b> to colour this whole page, just like the app colours your monitor.</p></div>
  <a class="btn" data-dl href="download.html">{DL} Get the real app</a></div>
  <div id="prismaWrap"></div>
  <p class="demo-note">Browser demo: the Optimizer tweaks only pretend, and nothing on your PC is changed. Ping and the aim test are real, simpler browser versions. The crosshair and overlay appear on this page instead of over your games.</p>
</div>
<script src="demo.js?v=10" defer></script>''')
