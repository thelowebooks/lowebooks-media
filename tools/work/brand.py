"""Lowe Books brand system (approved Nov 30 2026). Shared shell for every video, pin, carousel and photo post:
cream page, ink text, header (LOWE BOOKS + book chip), one big rounded card in the book's accent, footer."""
import html

CREAM, INK = '#FFF5DC', '#1E1A16'
BOOKS = {
 'couples': dict(acc='#C2255C', on=CREAM, chip='Couples Questions', series='Ask Your Partner', title='300 Questions Couples Should Ask'),
 'parents': dict(acc='#E8553A', on=CREAM, chip='Ask Your Parents', series='Ask Your Parents', title='300 Questions to Ask Your Parents'),
 'memory':  dict(acc='#F5C842', on=INK, chip='Memory Lane Trivia', series='Memory Lane Quiz', title='Memory Lane Trivia Book for Seniors'),
 'aboutme': dict(acc='#1F6F6A', on=CREAM, chip='About Me Questions', series='Ask Yourself', title='300 Questions About Me'),
 'mazes':   dict(acc='#2E7D4F', on=CREAM, chip='Easy Maze Puzzles', series='Maze of the Day', title='Easy Maze Puzzle Book for Seniors'),
 'random':  dict(acc='#2B4C9B', on=CREAM, chip='Random Knowledge', series='Quick Trivia', title='Random Knowledge Trivia Book'),
 'gamenight': dict(acc='#A61E4D', on=CREAM, chip='Couple Game Night', series='Who Knows Who Better?', title='Couple Game Night Book'),
 'heist': dict(acc='#6B0F2A', on=CREAM, chip='The Rose Ruby Heist', series='Date Night Case File', title='The Rose Ruby Heist'),
}
e = html.escape

def vars_(key):
    b = BOOKS[key]
    # yellow is unreadable on cream, so the Memory footer link and labels on cream use ink
    link = INK if key == 'memory' else b['acc']
    return f":root{{--acc:{b['acc']};--on:{b['on']};--link:{link}}}"

CSS = """
body{background:#FFF5DC;color:#1E1A16}
.frame{background:#FFF5DC;display:flex;flex-direction:column}
.hd{display:flex;justify-content:space-between;align-items:center}
.hd .logo{font-family:'DM Sans';font-weight:800;letter-spacing:.18em;text-transform:uppercase}
.hd .chip{background:var(--acc);color:var(--on);border-radius:999px;font-weight:700;padding:.5em 1.1em}
.bc{flex:1;min-height:0;background:var(--acc);color:var(--on);border-radius:56px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.ser{font-family:'DM Sans';font-weight:800;letter-spacing:.18em;text-transform:uppercase}
.ft{display:flex;justify-content:space-between;align-items:center}
.ft .f{font-weight:800;color:var(--link)}
.ft .t{font-weight:600}
.tile{background:#FFF5DC;color:#1E1A16;border-radius:32px}
"""

def header(key):
    return f'<div class="hd"><span class="logo">Lowe Books</span><span class="chip">{e(BOOKS[key]["chip"])}</span></div>'

def footer():
    return '<div class="ft"><span class="f">Follow @thelowebooks</span><span class="t">Get curious. Scroll less.</span></div>'
