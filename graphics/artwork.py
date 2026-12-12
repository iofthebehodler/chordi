#!/usr/bin/env python3
"""v16: larger chord labels; preserve 17px melody/root note bindings."""
from pathlib import Path
from math import cos, sin, tau
P = 'maestroxy'
# Preserve the v7 color palette for every used COLOR donor. IDs 10/11
# were unused as live paint (the hidden pill is never shown).
C = ['#8A8B8A','#4A7A98','#A18147','#76648C','#4A8281','#538768','#626266','#A6A8AA','#141414','#F5F9FA']
G = ['#A0A0A0','#797979','#BEBEBE','#909090','#868686','#ADADAD','#646464','#D2D2D2','#141414','#F5F5F5']
T = 'transform="matrix(1 0 0 1 640 320)"'
# fill, stroke, stroke width: positive fill and stroke selectors even on
# black tiles. This is required by the SDK's retained palette binding.
MONO = [('#080808','#CCCCCC',1.5),('#080808','#777777',1.0),
        ('#C6C6C6','#C6C6C6',1),('#909090','#909090',1),
        ('#D3D3D3','#D3D3D3',0.5),('#080808','#080808',1)]
def dot_ring():
    # Explicit closed hexagons instead of SVG dash rendering (unsupported
    # dash behavior on some native artwork). 28 dots at r=22.5, rdot=1.15.
    def num(v):
        return f'{v:.1f}'.removesuffix('.0')
    # Same coordinates, omit redundant separators and decimal zeros.
    return ''.join(f'M{num(22.5*cos(tau*j/28)+1.15)},{num(22.5*sin(tau*j/28))}l-.575,1h-1.15l-.575-1 .575-1h1.15z' for j in range(28)).replace(',-','-')
# Draw at nominal 17px native text baseline, with glyphs rising above y=0.
# The native label prefix is separately centered together with the vector advance.
def ring():
    # Opposite winding makes a clear hole in the octagonal outline.
    return 'M5,-11 8,-10 9,-7 8,-4 5,-3 2,-4 1,-7 2,-10zM5,-10.3 2.6,-9.4 1.7,-7 2.6,-4.6 5,-3.7 7.4,-4.6 8.3,-7 7.4,-9.4z'
SEVEN='M10,-12h6v.65l-4,9.7h-.75l4,-9.7H10z'
TRIANGLE='M5,-12 9,-3 1,-3zM5,-10.3 2.1,-3.7 7.9,-3.7z'
SYMBOLS=(TRIANGLE+SEVEN,ring(),ring()+SEVEN,ring()+'M1.2,-3 8.2,-12 8.7,-11.6 1.7,-2.6z'+SEVEN)
def artwork(palette,gray):
    bg = '#000000' if gray else '#000005'
    ink = '#141414' if gray else '#101318'
    pill = '#B0B0B0' if gray else '#E52817'
    parts = [f'<g id="{P}_panel">',f'<rect x="0" y="0" width="480" height="220" fill="{bg}"/>']
    def circle(i,r,fill,stroke,width=1):
        return f'<circle id="{P}_node_{i}" {T} cx="0" cy="0" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'
    for i in range(24):parts.append(circle(i,24,palette[0],palette[0]))
    for i in range(224,248):parts.append(f'<path id="{P}_node_{i}" {T} d="{dot_ring()}" fill="#CCCCCC" stroke="none"/>')
    for i in range(24,48):parts.append(circle(i,23,'none',palette[9],2))
    # Reclaim thirteen obsolete tile count-dot nodes (hidden in the main view).
    # Fixed ink/geometry: no palette or retained slot allocation changes.
    def rect(i,w,h,fill):
        return f'<path id="{P}_node_{i}" {T} d="M0,0 H{w} V{h} H0 Z" fill="{fill}" stroke="none"/>'
    parts.append(rect(48,188,21,'#303030'))
    parts.append(rect(49,1,198,'#545454' if gray else '#34434b'))
    for i in range(50,59):parts.append(circle(i,2.6,'#D3D3D3' if gray else '#73a8c1','none',0.5))
    parts.append(rect(60,272,21,'#303030'))
    parts.append(circle(59,2.3,'#D3D3D3' if gray else '#c77857','none',0.5))
    for i in range(61,216):parts.append(circle(i,1.75,palette[8],palette[8],0.5))
    for i in range(216,223):parts.append(circle(i,1.75,palette[9],palette[9],0.5))
    parts.append(f'<path id="{P}_node_223" {T} d="M-35,-10 L35,-10 L38,-7 L38,7 L35,10 L-35,10 L-38,7 L-38,-7 Z" fill="{pill}" stroke="{pill}" stroke-width="1"/>')
    for i in range(25):
        for k,path in enumerate(SYMBOLS):
            parts.append(f'<path id="{P}_node_{248+i*4+k}" {T} d="{path}" fill="{ink}" stroke="{ink}" stroke-width="0.5"/>')
    def txt(i,size,fill):
        return f'<text id="{P}_text_{i}" {T} fill="{fill}" font-family="UniversNextPro-Light" font-size="{size}" text-anchor="start">-</text>'
    for i in range(24):parts.append(txt(i,17,ink))
    parts.append(txt(24,21,palette[9]))
    for i in range(25,30):parts.append(txt(i,15,palette[9]))
    for i in range(30,54):parts.append(txt(i,17,'#D3D3D3'))
    for tier,size in enumerate((19,15,13,8)):
        for light in range(2):
            for i in range(24):
                parts.append(txt(54+tier*48+light*24+i,size,'#D3D3D3' if light else ink))
    parts.append(txt(246,17,palette[9]));parts.append(txt(247,13,palette[9]))
    for i,(fill,stroke,width) in enumerate([(c,c,2 if i==9 else 0.5 if i==8 else 1) for i,c in enumerate(palette)]+MONO):
        parts.append(f'<circle id="{P}_palette_{i}" {T} cx="0" cy="0" r="1" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    parts.append('</g>')
    return ''.join(parts)+'\n'
if __name__=='__main__':
    root=Path(__file__).parent
    (root/'panel.svg.fragment').write_text(artwork(C,False))
    (root/'panel.grayscale.svg.fragment').write_text(artwork(G,True))
