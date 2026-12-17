from pathlib import Path
OUT = Path(__file__).resolve().parent.parent  # site root

def page(name, slug, title, desc, body, sb=True):
    lib = '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.2/dist/umd/supabase.js" defer></script>\n' if sb else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0b0d">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="assets/icon-64.png" type="image/png">
<link rel="stylesheet" href="style.css?v=12">
{lib}<script src="config.js" defer></script>
<script src="app.js?v=12" defer></script>
</head>
<body data-page="{slug}">
<header class="site"></header>
<main>
{body.strip()}
</main>
<footer class="site"></footer>
</body>
</html>
'''
    (OUT / name).write_text(html)

DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 21h16"/></svg>'

def ico(d):
    return f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg></div>'

home = r'''<section class="hero"><div class="wrap">
 <div class="top">
  <div class="in">
   <p class="new">New in V1.04: a much smoother aim test with raw mouse input and a speed check. <a href="#inside">See the tools</a></p>
   <h1>Turn your game colours up to 300%.</h1>
  </div>
  <div class="in">
   <p class="lead">Prisma is a 2.7 MB Windows app with a colour booster, your own crosshair, a stats and ping overlay, an aim test and 20+ game tweaks.</p>
   <div class="ctas"><a class="btn pri" data-dl href="download.html"><svg viewBox="0 0 24 24"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>Download for Windows</a><a class="btn sec" href="demo.html">Try it in your browser</a></div>
   <p class="meta">Free · Windows 10 and 11 · No account needed</p>
  </div>
 </div>
 <div class="stage"><div class="shot"><img src="assets/screenshots/hero.png" width="1344" height="901" alt="Prisma colour page: a game picture split into before and after, with saturation, brightness, contrast and gamma sliders"></div></div>
</div></section>

<section class="sec" id="inside"><div class="wrap">
 <div class="sec-head"><h2>Six tools you would normally need six apps for.</h2><p class="muted">Every change can be reset. Click a tool to see its real screen from the app.</p></div>
 <div class="tour">
  <div class="tabs" role="tablist" id="tabs"></div>
  <div class="view"><div class="shot" id="vshot"><img id="vimg" src="assets/features/colour.png" width="1344" height="901" alt="Prisma Colour screen"></div><ul id="vtags"></ul></div>
 </div>
</div></section>

<section class="sec" id="demo" style="padding-top:24px"><div class="wrap">
 <div class="band">
  <div><h2>Try the whole app before you download it.</h2><p class="muted">The demo is a copy of Prisma that runs on this website. Move the sliders, build a crosshair and turn on the overlay.</p><a class="btn pri" href="demo.html">Open the demo</a></div>
  <div class="shot"><img src="assets/features/overlay.png" width="1344" height="901" alt="Prisma overlay settings with ping, clock and playtime turned on" loading="lazy"></div>
 </div>
</div></section>

<section class="sec" id="faq" style="padding-top:48px"><div class="wrap">
 <div class="sec-head"><h2>Questions</h2></div>
 <div class="qa">
  <div class="q"><h3>Is Prisma free?</h3><p>Yes. Downloading and using it is free. An account is optional and only backs up your looks.</p></div>
  <div class="q"><h3>Why does Windows show a blue warning?</h3><p>Prisma is not code signed yet, so Windows does not know the publisher. Click More info, then Run anyway.</p></div>
  <div class="q"><h3>Do I need an NVIDIA card?</h3><p>NVIDIA gets the most out of it. Without one, the colour boost, crosshair, overlay and optimizer still work.</p></div>
  <div class="q"><h3>How does 300% saturation work?</h3><p>Up to 100% uses your NVIDIA driver. Above that, Prisma adds a Windows colour boost, which shows in windowed and borderless games.</p></div>
  <div class="q"><h3>Can I undo the changes?</h3><p>Yes. Every slider has a reset, and Undo all in the optimizer puts Windows back.</p></div>
  <div class="q"><h3>Which languages does it speak?</h3><p>10 languages. You can switch in Settings, and Prisma restarts in the new language.</p></div>
 </div>
</div></section>

<div class="final"><div class="wrap"><div class="box">
 <div><h2>Free, 2.7 MB, ready in a minute.</h2><p class="muted">Windows 10 and 11. No account needed.</p></div>
 <div class="ctas" style="margin:0"><a class="btn pri" data-dl href="download.html"><svg viewBox="0 0 24 24"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>Download for Windows</a><a class="btn sec" href="demo.html">Try it in your browser</a></div>
</div></div></div>

<script>
{
const T=[
 ["Colour","Saturation up to 300%, brightness, contrast and gamma for your whole screen. Shadow boost brightens dark corners, night mode cuts blue light.","colour",["Before and after preview","Settings per monitor","Shadow boost","Night mode"]],
 ["Crosshair","Your own crosshair on top of any game. It never blocks your mouse.","crosshair",["10 built-in crosshairs","Any colour, size and gap","Share codes for friends"]],
 ["Overlay","CPU, GPU, RAM, GPU temperature, ping and playtime in a small corner box.","overlay",["Any corner","Text size and opacity","Ping, clock and playtime"]],
 ["Optimizer","20+ real Windows tweaks. Game mode frees RAM and turns on Game boost in one click.","optimize",["Game mode","Undo all","Says when a restart is needed"]],
 ["Game profiles","Finds your Steam and Epic games and switches to the right look when one starts.","games",["Find my games","Look and crosshair per game","Play button"]],
 ["Presets and hotkeys","Save looks and switch them with a key, even in the middle of a match.","binds",["5 built-in looks","Your own hotkeys","Optional cloud backup"]]];
const tabs=document.getElementById('tabs'),img=document.getElementById('vimg'),shot=document.getElementById('vshot'),tags=document.getElementById('vtags');
tabs.innerHTML=T.map((t,i)=>`<button class="tab" role="tab" aria-selected="${i==0}" data-i="${i}"><b>${t[0]}</b><span>${t[1]}</span></button>`).join('');
T.forEach(t=>{const p=new Image();p.src='assets/features/'+t[2]+'.png'});
function show(i){const t=T[i];[...tabs.children].forEach((b,j)=>b.setAttribute('aria-selected',j==i));
 shot.classList.add('fade');setTimeout(()=>{img.src='assets/features/'+t[2]+'.png';img.alt='Prisma '+t[0]+' screen';tags.innerHTML=t[3].map(x=>`<li>${x}</li>`).join('');shot.classList.remove('fade')},180)}
tabs.addEventListener('click',e=>{const b=e.target.closest('.tab');if(b)show(+b.dataset.i)});
tabs.addEventListener('keydown',e=>{const c=[...tabs.children].findIndex(b=>b.getAttribute('aria-selected')=='true');let n=-1;if(e.key=='ArrowDown'||e.key=='ArrowRight')n=(c+1)%T.length;if(e.key=='ArrowUp'||e.key=='ArrowLeft')n=(c+T.length-1)%T.length;if(n>=0){show(n);tabs.children[n].focus();e.preventDefault()}});
tags.innerHTML=T[0][3].map(x=>`<li>${x}</li>`).join('');
const hs=document.querySelector('.stage .shot'),hero=document.querySelector('.hero');
setTimeout(()=>{hs.style.opacity=1;hs.style.animation='none'},1500);
hero.addEventListener('mousemove',e=>{if(innerWidth<900)return;const r=hero.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;hs.style.transform=`rotateY(${x*-5}deg) rotateX(${y*4}deg)`});
hero.addEventListener('mouseleave',()=>hs.style.transform='');
}
</script>'''
page("index.html", "home", "Prisma · 300% colour, crosshair and aim test for Windows", "Prisma is a free 2.7 MB Windows app: colour up to 300%, a custom crosshair, a stats overlay, an aim test and 20+ game tweaks. No account needed.", home)

def auth(title, sub, inner, foot=""):
    return f'''<div class="wrap auth"><div class="card"><h1>{title}</h1><p class="sub">{sub}</p>
<div id="msg" class="msg" hidden role="alert"></div>
{inner}
{foot}</div></div>'''

page("signup.html", "signup", "Create account · Prisma", "Create a Prisma account to sync your presets.", auth(
  "Create an account", "Optional. Prisma works without one. An account only syncs your looks between PCs and lets you write reviews.",
  '''<form id="form" novalidate>
  <label>Email<input type="email" name="email" autocomplete="email" required></label>
  <label>Password<input type="password" name="password" autocomplete="new-password" minlength="8" required placeholder="At least 8 characters"></label>
  <label>Confirm password<input type="password" name="confirm" autocomplete="new-password" required></label>
  <label class="check"><input type="checkbox" name="terms" required><span>I agree to the <a href="terms.html">Terms</a> and have read the <a href="privacy.html">Privacy policy</a>.</span></label>
  <button class="btn" type="submit">Create account</button>
</form>
<div id="done" hidden><div class="msg ok">Almost there! We sent a confirmation link to <b id="doneEmail"></b>. Click it to activate your account, then log in here or in the app.</div><p class="alt">Didn't get it? Check spam, or <a href="login.html">log in</a> to resend.</p></div>''',
  '<p class="alt">Already have an account? <a href="login.html">Log in</a></p>').replace('<form id="form" novalidate>', '<form id="form">'))

page("login.html", "login", "Log in · Prisma", "Log in to your Prisma account.", auth(
  "Welcome back", "Optional. You only need to log in to sync your looks or write a review.",
  '''<form id="form">
  <label>Email<input type="email" name="email" autocomplete="email" required></label>
  <label>Password<input type="password" name="password" autocomplete="current-password" required></label>
  <div class="row-between"><span></span><a href="forgot.html">Forgot password?</a></div>
  <button class="btn" type="submit">Log in</button>
</form>''',
  '<p class="alt">New to Prisma? <a href="signup.html">Create an account</a></p>'))

page("forgot.html", "forgot", "Reset password · Prisma", "Reset your Prisma password.", auth(
  "Forgot your password?", "Enter your email and we'll send you a link to choose a new one.",
  '''<form id="form">
  <label>Email<input type="email" name="email" autocomplete="email" required></label>
  <button class="btn" type="submit">Send reset link</button>
</form>''',
  '<p class="alt"><a href="login.html">Back to log in</a></p>'))

page("reset.html", "reset", "Choose a new password · Prisma", "Choose a new password for your Prisma account.", auth(
  "Choose a new password", "Pick something you don't use anywhere else.",
  '''<form id="form">
  <label>New password<input type="password" name="password" autocomplete="new-password" minlength="8" required placeholder="At least 8 characters"></label>
  <label>Confirm new password<input type="password" name="confirm" autocomplete="new-password" required></label>
  <button class="btn" type="submit">Save password</button>
</form>'''))

page("account.html", "account", "Your account · Prisma", "Manage your Prisma account.", f'''
<div class="wrap page">
  <h1>Your account</h1><p class="muted">Manage your Prisma account and synced presets.</p>
  <div id="msg" class="msg" hidden role="alert" style="margin-top:24px"></div>
  <div id="acct" hidden>
  <div class="acct">
    <div class="card">
      <h2>Profile</h2>
      <div class="kv"><span>Email</span><b id="email"></b></div>
      <div class="kv"><span>Member since</span><b id="since"></b></div>
      <div class="actions"><button class="btn btn-ghost" id="logout">Log out</button></div>
    </div>
    <div class="card">
      <h2>Preset sync</h2>
      <p class="status" id="syncStatus"><i></i>Checking…</p>
      <p class="muted" id="syncWhen" style="margin:8px 0 18px;font-size:14px"></p>
      <div class="actions"><a class="btn btn-ghost" data-dl href="download.html">{DL} Get the app</a><button class="btn btn-ghost" id="export">Export my data</button></div>
    </div>
    <div class="card">
      <h2>Change password</h2>
      <form id="pwForm">
        <div id="pwMsg" class="msg" hidden role="alert"></div>
        <label>New password<input type="password" name="password" autocomplete="new-password" minlength="8" required></label>
        <label>Confirm new password<input type="password" name="confirm" autocomplete="new-password" required></label>
        <button class="btn" type="submit">Update password</button>
      </form>
    </div>
    <div class="card danger-zone">
      <h2>Delete account</h2>
      <p class="muted" style="font-size:15px;margin-bottom:18px">Permanently deletes your account and all synced presets. This can't be undone. The Prisma app keeps working offline without an account.</p>
      <button class="btn btn-danger" id="delete">Delete my account</button>
    </div>
  </div>
  </div>
</div>
<dialog id="delDialog">
  <h3>Delete your account?</h3>
  <p class="muted" style="margin-bottom:16px;font-size:15px">Your account and synced presets will be permanently erased. Type <b>DELETE</b> to confirm.</p>
  <div id="delMsg" class="msg" hidden></div>
  <form method="dialog" onsubmit="return false"><input type="text" id="delInput" autocomplete="off" placeholder="DELETE">
  <div class="actions"><button type="button" class="btn btn-danger" id="delConfirm" disabled>Delete forever</button><button type="button" class="btn btn-ghost" id="delCancel">Cancel</button></div></form>
</dialog>''')

page("download.html", "download", "Download Prisma for Windows", "Download the latest Prisma installer for Windows. Free, 2.7 MB, no account needed.", f'''
<div class="wrap page">
  <h1>Download Prisma</h1><p class="muted">Free for Windows 10 and 11. One small installer, no account needed.</p>
  <div class="dl">
    <div class="card dl-main">
      <p class="muted" style="font-size:14px">Latest version</p>
      <div class="ver" data-version>&nbsp;</div>
      <p class="muted" style="margin:4px 0 28px;font-size:15px">Released <span id="relDate">–</span></p>
      <a class="btn btn-lg" data-dl href="#">{DL} Download Prisma-Setup.exe</a>
      <p class="muted" style="margin-top:14px;font-size:14px">Not working? <a href="demo.html">Try the demo</a> in your browser first. <a id="relLink" href="#" hidden></a></p>
    </div>
    <div class="card facts">
      <div><span class="muted">File</span><b>Prisma-Setup.exe</b></div>
      <div><span class="muted">Size</span><b id="relSize">2.7 MB</b></div>
      <div><span class="muted">System</span><b>Windows 10 / 11, 64-bit</b></div>
      <div><span class="muted">Graphics card</span><b>NVIDIA recommended</b></div>
      <div><span class="muted">Price</span><b>Free</b></div>
      <div id="hashRow" hidden><span class="muted">SHA-256</span><code id="relHash"></code></div>
    </div>
  </div>
  <div class="acct">
    <div class="card">
      <h2>Install in three steps</h2>
      <ol class="steps"><li><span>Run <b>Prisma-Setup.exe</b> and follow the installer.</span></li><li><span>If a blue Windows box appears, click <b>More info</b>, then <b>Run anyway</b>. It shows because Prisma is not code signed yet.</span></li><li><span>Open Prisma and start. No account needed.</span></li></ol>
    </div>
    <div class="card" id="notesCard" hidden><h2>What's new</h2><div class="notes" id="notes"></div></div>
  </div>
</div>''', sb=True)

LEGAL_DATE = "23 November 2026"
privacy = f'''
<article class="wrap legal">
<h1>Privacy policy</h1><p class="muted">Last updated {LEGAL_DATE}</p>

<h2>1. Who is responsible</h2>
<p>The data controller for this website and the Prisma account service is <span data-cfg="OWNER_NAME">[Owner name]</span>, Denmark. Contact: <a data-cfg="CONTACT_EMAIL" href="#">[contact email]</a>. Write to this address for any privacy question or to use your rights.</p>

<h2>2. What we collect and why</h2>
<table>
<tr><th>Data</th><th>Purpose</th><th>Legal basis (GDPR)</th></tr>
<tr><td>Email address and password (stored only as a secure hash, we never see it)</td><td>Create and run your account, log you in, send confirmation and password-reset emails</td><td>Art. 6(1)(b): contract</td></tr>
<tr><td>Synced app data (your presets, profiles and settings) and the time of the last sync</td><td>Back up and sync your settings between the app and your devices</td><td>Art. 6(1)(b): contract</td></tr>
<tr><td>Anonymous usage count from the app: a random install ID, app version, language and when the app was first and last opened (no name, email or IP address)</td><td>Count how many people use Prisma and which versions are in use</td><td>Art. 6(1)(f): legitimate interest in improving Prisma</td></tr>
<tr><td>Reviews you choose to post (the name you pick, your text and date)</td><td>Show your review publicly on the Reviews page</td><td>Art. 6(1)(a): your consent (delete it any time)</td></tr>
<tr><td>Technical data: IP address, browser/device info, timestamps in server and login logs</td><td>Security, preventing abuse and fixing errors</td><td>Art. 6(1)(f): legitimate interest in a secure service</td></tr>
</table>
<p>We don't use analytics, advertising or tracking cookies, and we never sell your data. Creating an account is optional: Prisma can be downloaded and used without one.</p>

<h2>3. Storage in your browser</h2>
<p>When you log in, a login session token is kept in your browser's local storage so you stay signed in. The site also briefly caches the latest version number. Both are strictly necessary for the service you ask for, so no consent banner is required. Logging out removes the session token.</p>

<h2>4. Who processes your data</h2>
<p>We use these providers ("processors"), who handle data only on our instructions:</p>
<ul>
<li><b>Supabase</b>: account login and database hosting.</li>
<li><b>Resend</b>: sending account emails (confirmation, password reset).</li>
<li><b>GitHub Pages</b>: hosts this website and serves these pages.</li>
<li><b>jsDelivr</b>: delivers a code library this site needs to log you in.</li>
<li><b>GitHub</b>: hosts the installer. When you click Download, your browser gets the file directly from GitHub under <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub's privacy statement</a>.</li>
</ul>
<p>Some of these providers are based in, or may access data from, the USA. Such transfers are protected by the EU–US Data Privacy Framework and/or the EU Standard Contractual Clauses.</p>

<h2>5. How long we keep it</h2>
<p>Account and synced data are kept until you delete your account. Deleting it from the <a href="account.html">Account page</a> erases them from our database right away; encrypted backups roll over within about 7 days. Technical logs are kept for a short period by our providers (usually days to a few weeks). Accounts that were never confirmed may be removed after 30 days.</p>

<h2>6. Your rights</h2>
<p>Under the GDPR you can ask to <b>access</b>, <b>correct</b>, <b>delete</b> or <b>export</b> your data, and to <b>restrict</b> or <b>object to</b> processing. You can do most of this yourself on the Account page (change password, export your data, delete your account), or email us. We reply within one month.</p>
<p>You may also complain to the Danish Data Protection Agency (Datatilsynet), <a href="https://www.datatilsynet.dk" rel="noopener">datatilsynet.dk</a>, or the authority where you live.</p>

<h2>7. Children</h2>
<p>Accounts are not intended for children under 13. If you believe a child has created an account, contact us and we'll delete it.</p>

<h2>8. Security</h2>
<p>All traffic uses HTTPS, passwords are hashed, and database rules ensure each account can only read its own synced data.</p>

<h2>9. Changes</h2>
<p>If we change this policy we'll update the date above, and notify account holders by email about significant changes.</p>
</article>'''
page("privacy.html", "privacy", "Privacy policy · Prisma", "How Prisma handles your personal data.", privacy)

terms = f'''
<article class="wrap legal">
<h1>Terms of use</h1><p class="muted">Last updated {LEGAL_DATE}</p>

<h2>1. About these terms</h2>
<p>These terms apply to the Prisma website, the Prisma software and Prisma accounts, provided by <span data-cfg="OWNER_NAME">[Owner name]</span>, Denmark. By downloading Prisma or creating an account you agree to them.</p>

<h2>2. Using Prisma</h2>
<p>You may download Prisma and use it on your own computers. Don't resell it, redistribute modified versions, or try to break, overload or gain unauthorised access to the service or other users' accounts.</p>

<h2>3. Your account</h2>
<p>Give a valid email address, keep your password safe, and tell us if you think someone else has accessed your account. You can delete your account at any time on the Account page. We may suspend accounts that misuse the service.</p>

<h2>4. Games, anti-cheat and system changes</h2>
<p>Some games and anti-cheat systems restrict overlays or third-party tools. It's your responsibility to check a game's rules before using Prisma's overlays or crosshair with it. The Windows optimizer changes system settings: we recommend creating a restore point first. Use these features at your own risk.</p>

<h2>5. No warranty</h2>
<p>Prisma is provided "as is". We work to keep it reliable but can't promise it will be error-free, always available or compatible with every game, driver or PC.</p>

<h2>6. Liability</h2>
<p>To the extent Danish law allows, we are not liable for indirect losses, lost data, game bans or damage resulting from using Prisma. Nothing in these terms limits your rights as a consumer under mandatory law.</p>

<h2>7. Trademarks</h2>
<p>Prisma is an independent project and is not affiliated with or endorsed by NVIDIA or Microsoft. NVIDIA, GeForce and Windows are trademarks of their respective owners.</p>

<h2>8. Changes and law</h2>
<p>We may update these terms; the date above shows the latest version. These terms are governed by Danish law. Questions: <a data-cfg="CONTACT_EMAIL" href="#">[contact email]</a>.</p>
</article>'''
page("terms.html", "terms", "Terms of use · Prisma", "Terms of use for Prisma.", terms)
print("ok")


page("reviews.html", "reviews", "Reviews · Prisma", "What Prisma users say.", '''
<div class="wrap page">
  <h1>Reviews</h1><p class="muted">Written by real Prisma users. Writing a review needs a free account. Using Prisma does not.</p>
  <div class="card rv-form" id="rvBox" style="margin-top:28px">
    <div id="rvMsg" class="msg" hidden></div>
    <form id="rvForm" hidden>
      <label>Name shown on your review<input type="text" name="name" maxlength="32" required></label>
      <label>Your review<textarea name="body" maxlength="300" minlength="3" rows="3" required></textarea></label>
      <button class="btn" type="submit">Post review</button>
    </form>
    <p id="rvLogin" class="muted" hidden><a href="login.html?next=reviews.html">Log in</a> or <a href="signup.html">create an account</a> to write a review.</p>
    <p id="rvMine" class="muted" hidden>Thanks for your review! <button class="lnk2" id="rvDel">Delete my review</button></p>
  </div>
  <div class="rv-grid" id="rvGrid"></div>
  <p class="muted" id="rvEmpty" hidden style="text-align:center;margin-top:30px">No reviews yet. Be the first!</p>
</div>''')

SECS = [
 ("colour","Colour","Change how your whole screen looks.",[
  "<b>Saturation up to 300%</b>: up to 100% through your NVIDIA driver (digital vibrance), above that a Windows colour boost on top. Works without NVIDIA too.",
  "<b>Shadow boost</b>: dark corners get brighter, bright parts stay the same. Spot enemies in the shadows.",
  "<b>Night mode</b>: warmer colours and less blue light for late gaming.",
  "<b>New: Colour-blind help</b>: filters for weak red, green or blue seeing (Protan, Deutan, Tritan) with a strength slider.",
  "<b>New: RGB sliders</b>: make red, green or blue stronger or weaker on your whole screen.",
  "<b>Brightness</b> (−100 to +100, keeps black black), <b>Contrast</b> (50–150%, soft punch without lost detail) and <b>Gamma</b> (0.50–2.00).",
  "<b>Whole screen</b>: apply your look to your real monitor and your games. Turn it off for normal colours.",
  "<b>Filter on/off</b> button at the top to compare quickly.",
  "<b>Before / after preview</b>: drag the line over the picture to compare.",
  "<b>Load screenshot</b>: test your look on your own game pictures.",
  "<b>Every monitor</b> has its own settings, or use <b>All displays</b> to change them all at once.",
  "One-click reset per slider, per display or for all displays."]),
 ("presets","Presets","Save looks you like.",[
  "5 built-in looks to start with: <b>Competitive</b>, <b>Vivid</b>, <b>Cinematic</b>, <b>Night</b> and <b>Natural</b>.",
  "Give your own look a name and press <b>Save look</b>.",
  "Click a saved look to use it again. Right-click to delete it.",
  "Looks are used by Game profiles and can be synced with your account."]),
 ("games","Game profiles","The right look for every game, automatically.",[
  "<b>Find my games</b> lists your installed <b>Steam</b> and <b>Epic Games</b> games. Click one to add it.",
  "Or add a game by its program name (for example <code>RainbowSix.exe</code>) or with <b>Find game…</b>.",
  "Pick a <b>look</b> and a <b>crosshair</b> for that game.",
  "When the game starts, Prisma switches to that look. When it closes, your normal colours come back.",
  "<b>Auto-apply</b> on/off, and a <b>Play</b> button to start the game from Prisma."]),
 ("crosshair","Crosshair","Your own crosshair on top of any game.",[
  "4 styles: <b>Cross</b>, <b>Dot</b>, <b>Circle</b> and <b>Cross + dot</b>.",
  "10 built-in crosshairs: Classic, Tiny dot, Red dot, Ring, Thin cross, Big cross, Pro gap, Cross + dot, Sniper and Soft ring.",
  "8 colours plus any custom colour.",
  "Size, thickness, gap, opacity, offset X / Y and a black outline.",
  "Live preview, save your own crosshairs, and <b>share codes</b> (<code>PRISMA-XH1-…</code>) for friends.",
  "Works in windowed and borderless games. Click-through, so it never blocks your mouse."]),
 ("overlay","Overlay","Your PC stats while you play.",[
  "Shows <b>CPU use</b>, <b>GPU use</b>, <b>RAM</b>, <b>GPU temperature</b> and <b>video memory</b>.",
  "<b>Ping</b>, <b>Clock</b> and <b>Playtime</b> (counts from when your game starts).",
  "Pick any corner, text size (9–24 pt) and opacity.",
  "GPU numbers use your NVIDIA driver.",
  "<b>New: Game stats</b>: when a game closes you see your playtime, GPU use, hottest temperature and total time in that game."]),
 ("optimize","Optimizer","20 real Windows tweaks for smoother games. All can be undone.",[
  "High performance power plan · Game Mode · Background recording off · Windowed game boost",
  "Mouse acceleration off · Sticky Keys popup off · Pop-up notifications off · Background apps off",
  "Transparency off · Window animations off · Game Bar popups off · Taskbar animations off",
  "Menus open instantly · Windows tips off · Faster key repeat · Faster startup apps",
  "Fullscreen optimizations off · Visual effects: best performance · Crash popups off",
  "<b>Game mode</b>: one click frees RAM, turns on Game boost and your colours. Press it right before you play.",
  "<b>Game boost</b>: your games get high CPU priority and the best graphics card when they start.",
  "<b>Optimize all</b> in one click, or turn single tweaks on and off. <b>Undo all</b> puts everything back.",
  "Tools: <b>Free up RAM</b>, <b>Clean temp files</b>, <b>Empty recycle bin</b> and <b>Flush DNS cache</b>.",
  "<b>New: Refresh rate check</b>: finds screens running below their max Hz (like 60 instead of 144) and fixes it in one click.",
  "<b>New: Ping to game regions</b>: your ping to 12 server regions in Europe, the US, Asia and more.",
  "<b>New: Aim test</b>: flick to 20 targets. Prisma tells you if you overflick or underflick and what sensitivity to try (Valorant, CS2, Apex, R6 Siege, Fortnite or cm/360). Results vary.", "Tweaks that need a restart say so, so you know when they kick in."]),
 ("binds","Binds","Control Prisma without leaving your game.",[
  "Hotkeys for: Filter on/off, Whole screen on/off, Crosshair on/off, Show/hide Prisma and Reset all displays.",
  "Use any key with Ctrl, Alt or Shift, for example <code>Ctrl + Alt + F</code>.",
  "Prisma tells you if another program already uses that key."]),
 ("themes","Themes","Make Prisma look the way you like.",[
  "7 themes: <b>Crimson</b> (default), Purple, Ocean, Matrix, Sunset, Mono and Custom.",
  "Custom: pick your own accent, background and panel colours.",
  "<b>Roundness</b> slider for how round the corners are."]),
 ("account","Account & sync","Your setup on every PC.",[
  "No account needed to use Prisma. A free account is optional, for syncing. It's the same account as on this website.",
  "<b>Upload</b> your looks, crosshairs and game profiles. <b>Download</b> them on another PC.",
  "Safe login: 5 wrong tries, then a 5 minute wait. Forgot your password? Reset it by email.",
  "Delete your account and data any time on the website."]),
 ("ask","Ask Prisma","Help built right in.",[
  "Press <b>? Ask Prisma</b> and click one of 20 popular questions to get the answer.",
  "Covers colours, presets, crosshair, overlay, FPS, games, binds, account, monitors, uninstalling and more.",
  "Works offline."]),
 ("settings","Settings","Make Prisma fit you.",[
  "Start with Windows · Start minimised · Show start screen · Start animation",
  "Keep colours applied · Sound cues · Background animation · Instant mode (turns off all motion)",
  "Check for updates · Replay the tour · Open settings folder · Reset Prisma settings",
  "<b>Language</b>: English, 中文, Español, हिन्दी, العربية, Français, Português, Русский, Deutsch or 日本語.",
  "A short first-run tour shows you everything in about a minute."]),
]
FAQ = [
 ("Is Prisma free?","Yes. Prisma is free, and no account is needed."),
 ("What do I need?","Windows 10 or 11 (64-bit). An NVIDIA graphics card gets the most out of it. Without one, the colour boost, crosshair, overlay and optimizer still work."),
 ("Does it change my games?","No. Prisma changes your screen colours through your driver and Windows. It never touches game files."),
 ("Can I get banned?","Prisma doesn't touch game files, but some games don't allow overlays like a crosshair. Check each game's rules before you use the crosshair or overlay in ranked matches."),
 ("Why does Windows warn me when I install?","Prisma is new and not code-signed yet, so Windows SmartScreen doesn't know it. Click <b>More info → Run anyway</b>."),
 ("Can I undo the Optimizer?","Yes. Every tweak can be turned off, and <b>Undo all</b> puts everything back the way it was."),
 ("How do I get normal colours back?","Turn <b>Whole screen</b> off, or press <b>Reset all displays</b>."),
 ("Where are my settings?","In <code>%APPDATA%\\Prisma</code> on your PC. Synced settings are in your account."),
 ("How do I uninstall?","Turn Whole screen off, then Windows Settings → Apps → Installed apps → Prisma → Uninstall."),
]
nav_feat = "".join(f'<a href="#{k}">{t}</a>' for k,t,_,_ in SECS)
body = "".join(f'''<section class="frow" id="{k}"><div class="txt"><h2>{t}</h2><p class="sub">{sub}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in items)}</ul></div><div class="shot"><img src="assets/features/{k}.png" width="1344" height="901" alt="Prisma {t} screen" loading="lazy"></div></section>''' for k,t,sub,items in SECS)
faq = "".join(f'<details class="fq"><summary>{q}</summary><p class="muted">{a}</p></details>' for q,a in FAQ)
page("features.html","features","Features · Prisma","Everything Prisma can do: colour up to 300%, presets, game profiles, crosshair, overlay, optimizer, hotkeys, themes and more.", f'''
<div class="wrap page">
  <h1>Everything Prisma can do</h1><p class="muted">Every screen in the app, with what each part does.</p>
  <div class="jump">{nav_feat}<a href="#faq">FAQ</a></div>
  {body}
  <section class="frow" id="faq" style="display:block"><h2 style="margin-bottom:12px">FAQ</h2>{faq}</section>
  <div class="final" style="padding-bottom:0"><div class="box"><div><h2>See it for yourself.</h2><p class="muted">Try the full app in your browser, or download it. Free, no account.</p></div>
  <div class="actions"><a class="btn btn-lg" data-dl href="download.html">{DL} Download Prisma</a><a class="btn btn-lg btn-ghost" href="demo.html">Try the demo</a></div></div></div>
</div>''')
