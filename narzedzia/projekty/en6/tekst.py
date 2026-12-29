# kwestie dla lektora = dokładnie tekst z script.py: (id, tekst, pauza po, PL)
import script
S=[(r.split('|')[0],r.split('|')[1],float(r.split('|')[5]),r.split('|')[2]) for r in script.S.split('\n')]
