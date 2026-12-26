SEA=(120,900,.0030);IN=(60,340,.0026);NI=(100,520,.0022);BO=(45,240,.0055)
_bd={'a':IN,'b':SEA,'c':IN,'d':IN,'e':BO,'f':NI,'g':IN,'h':NI,'i':NI,'j':NI,'k':NI,'l':IN};_k=[c for c in 'abcdefghijkl'];_s=[H(c+'1') for c in _k]+[T['dur']]
for c,a,b in zip(_k,_s,_s[1:]): bed(max(0,a-.2),min(b+.2,N/sr),*_bd[c])
