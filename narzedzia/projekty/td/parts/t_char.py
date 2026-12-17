
# ---------------------------------------------------------------- TEST: character lineup
floor = box('Floor', (60, 60, 1), (0, 0, -0.5), mat('tfloor', '#D9D6CC', 0.8)); box('Wall', (60, 1, 30), (0, 14, 15), mat('twall', '#E8E2D0', 0.8))
MAX = kid('Max', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
NOAH = kid('Noah', '#F08A24', '#2F5FA8', front='noah', sleeve=0.45, hair='curly', hairc='#1C1A1A', extra=('phones',))
LILY = kid('Lily', '#FF8FC0', '#FFFFFF', front='lily', sleeve=0.45, hair='waves', hairc='#F2C45A', extra=('bow',))
MOM = kid('Mom', '#F5C93A', '#3A4A6A', 1.08, front='mom', sleeve=0.6, hair='bun', hairc='#5A3420')
TEA = kid('Teacher', '#7A3FB0', '#3A3A44', 1.08, front='teacher', hair='bob', hairc='#B8B8C0', extra=('glasses',))
OLD = kid('OldMax', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#D8D8DC', extra=('beard',))
ks = [MAX, NOAH, LILY, MOM, TEA, OLD]
fcs = os.environ.get('TFACES', 'neutral,skeptic,stars,shock,angry,cry').split(',')
for i, k in enumerate(ks):
    pose(k, Vector(((i - 2.5) * 3.2, 0, 0)), armL=-10 * i, armR=5); set_face(k, fcs[i % len(fcs)])
if os.environ.get('TCU'):
    tx = float(os.environ.get('TX', '0')); look((tx, -11, 5.2), (tx, 0, 4.4), 30)
else:
    look((0, -60, 7), (0, 0, 3.2), 26)
r.resolution_percentage = 100; r.filepath = OUT + '/lineup.jpg'
bpy.ops.render.render(write_still=True)
