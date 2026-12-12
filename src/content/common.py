import json, os
H = os.path.dirname(os.path.abspath(__file__))
def N(title, html=None, children=None):
    d = {'title': title}
    if html: d['html'] = html
    if children: d['children'] = children
    return d
def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def L(title, *items, extra=''):
    return N(title, ul(list(items)) + extra)
def A(name, life, about, works=None):
    h = f'<p class="life">{life}</p>' if life else ''
    h += ul(about)
    if works: h += '<p class="wk">Eserleri</p>' + ul(works)
    d = N(name, h); d['author'] = True; return d
def save(tid, intro, tree):
    json.dump({'id': tid, 'intro': intro, 'tree': tree}, open(os.path.join(H, '..', tid + '.json'), 'w'), ensure_ascii=False, indent=1)
    c = lambda ns: sum(1 + c(n.get('children', [])) for n in ns)
    a = lambda ns: sum((1 if n.get('author') else 0) + a(n.get('children', [])) for n in ns)
    print(tid, 'nodes', c(tree), 'authors', a(tree))
