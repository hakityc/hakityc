"""Regenerate profile.svg with Python 3 from the original icon providers."""
import re
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

groups = [
    ('🌐 Skills', 'html,css,sass,less,js,ts,jquery,vue,pinia,react,tailwind,nodejs,python,mysql,electron,tauri,vitest,bash,linux,md'),
    ('📚 Learning', 'nextjs,bun,deno,rust,go,nestjs'),
    ('🔧 Tools', 'git,github,gitlab,vscode,npm,yarn,pnpm,webpack,vite,docker,kubernetes,nginx,jenkins,githubactions,supabase,prisma,sentry,figma,postman,obsidian'),
]

def fetch(url):
    return subprocess.check_output(['curl', '-fsSL', '--retry', '2', url]).decode()

license_text = fetch('https://raw.githubusercontent.com/tandpfun/skill-icons/main/LICENSE')
ai = Path('ai.svg').read_text()
out = ['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="720" height="376" viewBox="0 0 720 376">
<title>I'm hak1, a frontend engineer turned full-stack AI engineer.</title>
<desc>46 skills and tools disappear. All I need now is OpenAI, Claude, Gemini and DeepSeek.</desc>
<style>
text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;fill:#24292f;font-size:22px;font-weight:600}
.intro{font-family:"Courier New",monospace;fill:#2469bb;font-size:30px;font-weight:bold}
.note{font-size:21px;font-weight:400;font-style:italic;fill:#57606a}
@media(prefers-color-scheme:dark){text{fill:#e6edf3}.intro{fill:#79c0ff}.note{fill:#b1bac4}}
@keyframes vanish{to{opacity:0;transform:translateY(-6px) scale(.65)}}
@keyframes show{from{opacity:0;transform:translateY(6px)}}
@keyframes pop{0%{opacity:0;transform:scale(.65)}75%{transform:scale(1.06)}100%{transform:scale(1)}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0}}
@keyframes type{
 0%{transform:translateX(0);animation-timing-function:steps(30)}
 25%,40%{transform:translateX(540px);animation-timing-function:steps(20)}
 55%,60%{transform:translateX(180px);animation-timing-function:steps(25)}
 83%,100%{transform:translateX(630px)}
}
.move{animation:type 10s linear both}
.old{animation:vanish .15s ease-in forwards;transform-box:fill-box;transform-origin:center}
.new{animation:show .35s ease-out backwards}
.logo{animation:pop .32s ease-out backwards;transform-box:fill-box;transform-origin:center}
@media(prefers-reduced-motion:reduce){.old,.cursor,.first{display:none}.move,.new,.logo{animation:none}.move{transform:translateX(630px)}.second{opacity:1!important}}
</style>
<defs><clipPath id="reveal"><rect class="move" x="-720" width="720" height="60"/></clipPath></defs>
<g clip-path="url(#reveal)" xml:space="preserve">
<text class="intro" y="36" textLength="162" lengthAdjust="spacingAndGlyphs">I'm hak1,</text>
<text class="intro first" x="180" y="36" textLength="360" lengthAdjust="spacingAndGlyphs" style="animation:hide 5.6s step-end forwards">a frontend engineer.</text>
<text class="intro second" x="180" y="36" textLength="450" lengthAdjust="spacingAndGlyphs" style="animation:appear 5.6s step-end both">a full-stack AI engineer.</text>
</g>
<style>@keyframes hide{to{opacity:0}}@keyframes appear{from{opacity:0}to{opacity:1}}</style>
<g class="move cursor"><rect x="1" y="10" width="2" height="31" fill="#388bfd" style="animation:blink .8s step-end 11,hide 8.8s step-end forwards"/></g>''']
out.append('<!-- Skill Icons from skillicons.dev\n' + license_text + '-->')
out.append(re.search(r'<!--.*?-->', ai, re.S)[0])
# The last item exits first, followed by its section label.
order = 0
for (label, names), y in zip(groups, [66, 194, 268]):
    raw = fetch('https://skillicons.dev/icons?i=' + names + '&theme=light&perline=10')
    icons = re.findall(r'<svg\b[^>]*width="256".*?</svg>', raw, re.S)
    assert len(icons) == len(names.split(','))
    for pos, icon in enumerate([None] + icons):
        delay = 5392 - order * 29
        out.append(f'<g class="old" style="animation-delay:{delay}ms">')
        if icon is None:
            out.append(f'<text y="{y+31}">{label}</text>')
        else:
            for key in set(re.findall(r' id="([^"]+)"', icon)):
                new = f'i{order}_{key}'
                icon = icon.replace(f'id="{key}"', f'id="{new}"').replace(f'#{key})', f'#{new})').replace(f'href="#{key}"', f'href="#{new}"')
            x = 160 + (pos-1)%10*56
            top = y + (pos-1)//10*56
            out.append(f'<g transform="translate({x} {top}) scale(.1875)">{icon}</g>')
        out.append('</g>')
        order += 1
out.append('<text class="new" style="animation-delay:6.4s;font-size:28px" text-anchor="middle" x="360" y="128">🧠 All I Need Now</text>')
logos = re.findall(r'<g transform="translate\([^"]+\)">(.*?)\n</g>', ai, re.S)
assert len(logos) == 4
for i, logo in enumerate(logos):
    out.append(f'<g transform="translate({168+i*100} 163) scale(1.75)"><g class="logo" style="animation-delay:{6900+i*360}ms">{logo}</g></g>')
out.append('''<text class="new note" style="animation-delay:8.4s" text-anchor="middle" x="360" y="311">Turns out I could’ve just waited.</text>
</svg>''')
svg = '\n'.join(out)
root = ET.fromstring(svg)
assert not re.search(r'<(?:script|foreignObject)|\bon\w+=|href="(?!#)', svg, re.I)
Path('profile.svg').write_text(svg)
