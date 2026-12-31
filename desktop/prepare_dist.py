# -*- coding: utf-8 -*-
"""把 game-hub 的「大厅 + 正式收录游戏」整理到 desktop/dist，供 Tauri 打包。

- 不改动 game-hub 源文件；只复制注册表里 path 指向的 9 款游戏 + 大厅。
- 桌面版专属的 F11 全屏 / Alt+← 返回大厅 只注入到 dist 副本（不影响网页版）。
- 试验场、设计稿、.bak 备份、截图一律不带。
"""
import io
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = os.path.join(ROOT, 'game-hub')
DIST = os.path.join(ROOT, 'desktop', 'dist')

# 桌面壳脚本：注入到 <body> 末尾（只加键盘快捷键，不改任何视觉/布局）
SHELL_TAG = (
    '<script data-gh-shell="1" data-home="%s">'
    '(function(){'
    'var s=document.currentScript,home=(s&&s.getAttribute("data-home"))||"";'
    'var TW=(window.__TAURI__&&window.__TAURI__.window)||null;'
    'function full(){'
    'if(TW){try{var w=TW.getCurrentWindow();w.isFullscreen().then(function(f){w.setFullscreen(!f);});return;}catch(e){}}'
    'try{if(document.fullscreenElement)document.exitFullscreen();else document.documentElement.requestFullscreen();}catch(e){}'
    '}'
    'window.addEventListener("keydown",function(ev){'
    'if(ev.key==="F11"){ev.preventDefault();full();return;}'
    'if(home&&ev.altKey&&ev.key==="ArrowLeft"){ev.preventDefault();location.href=home;}'
    '},true);'
    '})();'
    '</script>'
)


def inject_shell(html, home):
    """把桌面快捷键脚本插到 </body> 前；返回新字符串。"""
    i = html.rfind('</body>')
    if i < 0:
        raise RuntimeError('no </body> in page')
    return html[:i] + (SHELL_TAG % home) + '\n' + html[i:]


def read(path):
    return io.open(path, encoding='utf-8').read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, 'w', encoding='utf-8', newline='').write(text)


def main():
    reg_src = read(os.path.join(HUB, 'assets', 'games.js'))
    paths = re.findall(r'path:\s*"([^"]+)"', reg_src)
    if not paths:
        raise SystemExit('no games found in assets/games.js')

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST, exist_ok=True)

    # 大厅
    write(os.path.join(DIST, 'index.html'), inject_shell(read(os.path.join(HUB, 'index.html')), ''))
    os.makedirs(os.path.join(DIST, 'assets'), exist_ok=True)
    shutil.copyfile(os.path.join(HUB, 'assets', 'games.js'), os.path.join(DIST, 'assets', 'games.js'))

    total = 0
    for p in paths:
        src = os.path.join(HUB, 'games', p, 'index.html')
        if not os.path.isfile(src):
            raise SystemExit('missing game: ' + p)
        dst = os.path.join(DIST, 'games', p, 'index.html')
        write(dst, inject_shell(read(src), '../../index.html'))

    n = 0
    for root, _, files in os.walk(DIST):
        for f in files:
            n += 1
            total += os.path.getsize(os.path.join(root, f))
    print('[prepare_dist] %d files, %.2f MB -> %s' % (n, total / 1024.0 / 1024.0, DIST))
    print('[prepare_dist] games: ' + ', '.join(paths))


if __name__ == '__main__':
    main()
