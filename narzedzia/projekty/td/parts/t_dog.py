# ---------------------------------------------------------------- TEST: dog poses + Rex crawl
floor = box('Floor', (80, 80, 1), (0, 0, -0.5), mat('tfloor', '#D9D6CC', 0.8)); box('Wall', (80, 1, 30), (0, 16, 15), mat('twall', '#E8E2D0', 0.8))
MAX = kid('Max', '#D92B2F', '#1E1E24', front='max', hair='swoop', hairc='#6B4226')
REX = kid('Rex', '#D92B2F', '#1E1E24', front='rex', hair='swoop', hairc='#6B4226')
D = [dog('B%d' % i, collar='#2D63C8' if i == 0 else None) for i in range(5)]
pose(MAX, Vector((-14, 0, 0))); set_face(MAX, 'smile')
crawl(REX, (-8, 0, 0), math.radians(-60), 0.1, 'grin', scratch=float(os.environ.get('SCR', '0')))
for i, (m, j) in enumerate([('stand', 0), ('sit', 25), ('up', 30), ('lie', 0), ('run', 10)]): dpose(D[i], ((i - 1) * 5.5 + 1, 0, 0), math.radians(-35), m, 0.13, jaw=j)
for j, x in enumerate((-11, -1, 9)):
    look((x, -22, 5), (x, 0, 2.6), 40); r.resolution_percentage = 50; r.filepath = OUT + '/dogs%d.jpg' % j; bpy.ops.render.render(write_still=True)
