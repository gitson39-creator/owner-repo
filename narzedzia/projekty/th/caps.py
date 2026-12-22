# RAINBOW captions (analysis s32): Montserrat ExtraBold 76 px @1080, white, black outline ~4.5 px, hard black shadow dx+2 dy+5,
# centre y = 62.3 % of the height, one lowercase word, change exactly at the word onset.
import json, os, re
ROOT = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(ROOT, 'work')
TM = json.load(open(os.path.join(W, 'timing.json'))); WD = TM['words']; END = TM['end']
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return '%d:%02d:%05.2f' % (h, m, s)
def show(w):
    w = w.lower().replace('wifi', 'wi-fi'); return re.sub(r"[^\w'\-]", '', w)
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Montserrat ExtraBold,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,4.5,0,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for i in range(1, len(WD)):
    if WD[i]['t0'] <= WD[i - 1]['t0'] + 0.05: WD[i]['t0'] = WD[i - 1]['t0'] + 0.1
for i, w in enumerate(WD):
    t0 = w['t0']; t1 = WD[i + 1]['t0'] if i + 1 < len(WD) else END
    if i + 1 < len(WD) and WD[i + 1]['t0'] - w['t1'] > 0.6: t1 = w['t1'] + 0.3
    ev.append('Dialogue: 0,%s,%s,W,,0,0,0,,{\\pos(540,1196)\\xshad2\\yshad5\\4c&H000000&\\4a&H00&}%s' % (ts(t0), ts(t1), show(w['w'])))
open(os.path.join(W, 'subs.ass'), 'w').write(hdr + '\n'.join(ev) + '\n'); print(len(ev), 'caption words')
