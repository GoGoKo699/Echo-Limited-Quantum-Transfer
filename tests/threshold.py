"""Generate the physical-time figure and check the threshold trajectory."""
from math import isclose
from pathlib import Path


def sender(x):
    """Population at physical time x * t0 for kappa * t0 = log(2)."""
    if x <= 1:
        return (2 - 2**(x-1))*2/3
    if x <= 2:
        return 2**(2-x)/3
    if x <= 3:
        z = 2**(3-x)
        return (5/4 - 1/z - (z-1)/4)*2/3
    if x <= 4:
        z = 2**(x-3)
        return (1-z/2)**2*2/(3*z)
    return 0.0


def populations(x):
    a, b = sender(x), sender(5-x)
    return a, 1-a-b, b


def figure():
    colors = ['#2158a0', '#b95915', '#007967']
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 365" width="900" height="365" role="img">',
           '<title>Where is the excitation during the threshold pulse?</title>',
           '<desc>At one flight the line holds one third. At two and three flights it holds one half. The receiver holds everything by the fifth flight.</desc>',
           '<rect width="900" height="365" rx="10" fill="#f7f9fb"/>',
           '<g font-family="Arial, sans-serif" font-size="17" fill="#213148">']
    def line(x,y,u,v,color):
        svg.append(f'<path d="M{x},{y} L{u},{v}" stroke="{color}"/>')

    def label(x,y,text,align='middle'):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}">{text}</text>')

    label(65,32,'Population', 'start')
    for i, name in enumerate(['Sender', 'In flight', 'Receiver']):
        x = 350 + 166*i
        svg.append(f'<path d="M{x},26 h32" stroke="{colors[i]}" stroke-width="4"/>')
        label(x+43,32,name,'start')
    for i in range(6):
        x = 66 + 158*i
        line(x,56,x,296,'#d2dbe6')
        label(x,321,i)
    for i in range(5):
        y = 296-60*i
        line(66,y,856,y,'#d2dbe6')
        label(52,y+6,f'{i/4:g}','end')
    label(461,350,'Elapsed time in one-way flights')
    for i,color in enumerate(colors):
        points = ' '.join(f'{66+158*j/100:.2f},{296-240*populations(j/100)[i]:.2f}'
                          for j in range(501))
        svg.append(f'<polyline fill="none" points="{points}" stroke="{color}" '
                   'stroke-linejoin="round" stroke-width="4"/>')
    return '\n'.join(svg+['</g>', '</svg>', ''])


if __name__ == '__main__':
    from scipy.integrate import quad

    for j in range(501):
        assert min(populations(j/100)) >= -1e-14
    assert isclose(populations(2)[1], 1/2)
    assert populations(5) == (0, 0, 1)
    area = quad(lambda t: populations(t)[1], 0, 5, points=[1,2,3,4])[0]
    assert isclose(area, 5/3, abs_tol=1e-12, rel_tol=0)
    print(f'Integrated channel population in flight units = {area:.12g}')
    out = Path(__file__).resolve().parents[1]/'science'/'threshold.svg'
    out.write_text(figure(), encoding='utf-8')
