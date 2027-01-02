
# ---------- fewer houses, and pins that grow when zoomed in ----------
NEW={'gov':('#33568c','M8 0l8 4v1.500H0V4zM2 6.500h2v6H2zM7 6.500h2v6H7zM12 6.500h2v6h-2zM0 13.500h16V16H0z',['townhall','civic','adobe']),
 'medical':('#b0232a','M5.500 1h5v4.500H15v5h-4.500V15h-5v-4.500H1v-5h4.500z',['hosp']),
 'shop':('#8a4b9c','M3.500 5h9l1 11h-11zM5.500 5V3.500a2.500 2.500 0 015 0V5H9V3.700a1 1 0 00-2 0V5z',['weil1','weil','blossom','sac','mayf','omill']),
 'food':('#b5611a','M2 0h1.200v4.500h.8V0h1.200v4.500H6V0h1v6c0 1-.5 1.6-1.400 1.900V16H3.800V7.900C2.800 7.600 2 7 2 6zM10 5c0-6 4-6 4-4v15h-1.800v-6H10z',['junction','lindas','clarkes']),
 'stage':('#6b5a3a','M8 0a8 8 0 100 16a8 8 0 000-16zm0 2a6 6 0 110 12a6 6 0 010-12zM7.200 2h1.600v12H7.200zM2 7.200h12v1.600H2z',['stage'])}
move={i:c for c,v in NEW.items() for i in v[2]}
for i in ('pickle','minton','arrow'): move[i]='work'
for i in ('chinatown','spanish'): move[i]='people'
for i in ('church','stj'): move[i]='faith'
move.update(ferry='farm',theatre='fun',hs1='school')
done=set();out=[]
for line in s.split('\n'):
    m=re.match(r"""\{(?:"id"|id):\s*(['"])(\w+)\1""",line)
    if m and m.group(2) in move and not re.search(r"""(?:"g"|\bg):""",line[:200]):
        line,c=re.subn(r"""((?:"c"|\bc):\s*)(['"])town\2""",r"\g<1>\g<2>"+move[m.group(2)]+r"\g<2>",line)
        if c: done.add(m.group(2))
    out.append(line)
s='\n'.join(out);print('symbols moved',len(done),'of',len(move),sorted(set(move)-done))
sub("const MC={","const MC={"+''.join("%s:'%s',"%(k,v[0]) for k,v in NEW.items()))
sub("const icon=m=>","Object.assign(ICON,"+J(dict({k:v[1] for k,v in NEW.items()},farm='M8 0a5.500 5.500 0 015 7.800A4 4 0 0111 13H9v3H7v-3H5a4 4 0 01-2-5.200A5.500 5.500 0 018 0zM6 3.500a1.400 1.400 0 100 2.800a1.400 1.400 0 000-2.800zM10 7a1.400 1.400 0 100 2.800a1.400 1.400 0 000-2.800zM5.200 8.500a1.200 1.200 0 100 2.400a1.200 1.200 0 000-2.400z'))+");\nconst icon=m=>")
sub("const PN={","const PN={gov:'City and government building',medical:'Hospital',shop:'Shops',food:'Food and lodging',stage:'Stage stop',")
sub("school:'High school or landmark school',","school:'High or historic school',")
sub("  for(const[e,x,y,m]of order){const s=e.lastChild,","  const z=Math.max(1,Math.min(1.9,1+(k-1.6)/3.5)),g=(z-1)*9;$('pins').style.setProperty('--z',z);\n  for(const[e,x,y,m]of order){const s=e.lastChild,")
sub("[['r',x+14+l/2,y],['l',x-14-l/2,y],['u',x,y-17],['d',x,y+17]]","[['r',x+14+g+l/2,y],['l',x-14-g-l/2,y],['u',x,y-17-g],['d',x,y+17+g]]")
sub('.pin.photo i{border-radius:3px}','.pin.photo i{border-radius:3px}\n#pins .pin i{scale:var(--z,1)}\n#pins .pin span{margin-left:calc((var(--z,1) - 1)*9px)}\n#pins .pin.l span{margin:0 calc((var(--z,1) - 1)*9px) 0 0}\n#pins .pin.u span{margin:calc((1 - var(--z,1))*9px) 0 0}\n#pins .pin.d span{margin:calc((var(--z,1) - 1)*9px) 0 0}')
