# ciche tło otoczenia, żeby cisza nie była martwa
UL=(110,900,.0040);WN=(60,420,.0030);ZI=(90,600,.0050);CI=(60,320,.0024);MI=(80,1200,.0036)
_t=[('a1',UL),('a2:everything',CI),('a5',UL),('b4',CI),('b5',UL),('c1',WN),('c5',CI),('c8',UL),('c12',MI),('d1',WN),('d2',CI),('d5',UL),('d6',WN),('e1',UL),('e2:safe',WN),('e3',ZI),('e4',CI),('e5',ZI),('f1',WN),('f4',CI),('f6',WN),('g1',UL),('g3',WN),('h1',CI),('h4',WN),('h6',UL),('i1',WN),('i1:drive',MI),('i4',UL),('j1',WN),('j5',MI),('j6',WN),('k1',MI),('k5',CI),('k7',WN),('k9',MI),('k11',CI),('k12',MI)]
_s=[0]+[H(i) for i,_ in _t[1:]]+[T['dur']]
for (i,k),a,b in zip(_t,_s,_s[1:]): bed(max(0,a-.2),min(b+.2,N/sr),*k)
