"""Finite feasibility of seven plotted Al+ motion bars with a free clock offset."""
import argparse
import hashlib
import json
import math
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]/'data'/'chou-clock-controls.json'
C = 299792458.


def boxes(record, pad=0., vertical=1.):
    result = []
    for mark in record['points']:
        x0,x1,y0,y1 = mark['rectangle']
        xref,dx,yref,dy = record['axes'][mark['panel']]
        v0,v1 = (x0-pad-xref)/dx,(x1+pad-xref)/dx
        y = (yref-(y0+y1)/2)/dy
        spread = (vertical*(y1-y0)/2+pad)/dy
        result.append((max(0.,v0)**2*1e15/(2*C*C),v1**2*1e15/(2*C*C),y-spread,y+spread))
    return result


def scale_range(rectangles):
    # For scale >=0, each rectangle permits a contiguous intercept interval.
    # All lower endpoints must lie below every upper endpoint, including their own.
    low,high = 0.,math.inf
    for x0,_,y0,_ in rectangles:
        for _,x1,_,y1 in rectangles:
            slope = x0-x1
            if slope > 0:
                high = min(high,(y1-y0)/slope)
            elif slope < 0:
                low = max(low,(y1-y0)/slope)
            elif y0 > y1:
                return None
    return (low,high) if low <= high else None


def verify_image(image_path,record):
    from PIL import Image
    assert hashlib.sha256(image_path.read_bytes()).hexdigest() == record['jpeg_sha256']
    im = Image.open(image_path).point(lambda c:255-c).convert('RGB')
    for mark in record['points']:
        x,y=mark['seed']
        pixels=[]
        for i in range(x-65,x+65):
            for j in range(y-45,y+45):
                red,green,blue=im.getpixel((i,j))
                if red-green>65 and red-blue>45 and red>120:
                    pixels.append((i,j))
        xx,yy=zip(*pixels)
        assert [min(xx),max(xx),min(yy),max(yy)] == mark['rectangle']


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-jpeg',type=Path)
    args=parser.parse_args()
    record=json.loads(SOURCE.read_text())
    if args.verify_jpeg:
        verify_image(args.verify_jpeg,record)
    for pad,multiple in [(0.,1.),(1.,1.),(2.,1.),(2.,2.)]:
        print(f'pixel pad {pad}, vertical bars ×{multiple}, scale interval '
              f'{scale_range(boxes(record,pad,multiple))}')
    g,h=record['g_m_s2'],record['lift_m']
    response=g*h/C**2
    print(f'height excess coefficient {record["shift"]/response-1:.6f} '
          f'± {record["statistical_sigma"]/response:.6f}')
    print(f'RF Stark fraction in companion calibration {(59/400)**2:.8f}')


if __name__ == '__main__':
    main()
