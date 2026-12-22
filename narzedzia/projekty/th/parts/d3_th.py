# ======================== EVERYONE CAN SEE MY THOUGHTS extras: thought bubbles, trail dots, extra kitchen chair, props, UI billboards
def _asp(png):
    im = bpy.data.images.load(os.path.join(ROOT, 'tex', png), check_existing=True); w, h = im.size; return w / h
def ui_plane(name, png, h, emit=1.2):
    return noshadow(tex_plane(name, h * _asp(png), h, tex_mat('ui_' + name, png, 0.6, emit=emit, alpha=True), HIDE))
rbox('KChair3', (2.2, 2.2, 0.35), (KTABLE.x, KTABLE.y - 3.4, 2.0), mat('kchair', '#E2382E', 0.5), None, 0.06)
rbox('KChair3B', (2.2, 0.35, 2.6), (KTABLE.x, KTABLE.y - 4.4, 3.4), mat('kchair', '#E2382E', 0.5), None, 0.06)
for k, (dx, c) in enumerate(((-2.4, '#F2F2F2'), (2.4, '#F2F2F2'), (0.0, '#F2F2F2'))):
    obj_from(CYL, 'Plate', (KTABLE.x + dx, KTABLE.y + (1.4 if k < 2 else -1.4), 3.44), None, mat('plate', c, 0.3), (0.9, 0.9, 0.06))
obj_from(SPH, 'Roast', (KTABLE.x, KTABLE.y, 3.8), None, mat('roast', '#A8582A', 0.6), (1.2, 0.8, 0.5))
noshadow(tex_plane('Menu', 5.0, 3.0, tex_mat('menu', 's_menu.png', 0.5, emit=0.3), (FX - 5.0, 12.7, 6.0)))
BOWL = obj_from(SPH, 'DogBowl', (KX + 7.5, -4.0, 0.3), None, mat('bowl', '#2D63C8', 0.4), (0.8, 0.8, 0.3))
MEAT = empty('Meat', HIDE); rbox('MeatB', (1.8, 1.0, 0.8), (0, 0, 0.4), mat('meatl', '#6A4A2A', 0.8), MEAT, 0.2)
for k in range(3): obj_from(SPH, 'Fly%d' % k, (0.6 * math.cos(k * 2.1), 0.6 * math.sin(k * 2.1), 1.6 + 0.3 * k), MEAT, mat('fly', '#1E1E24', 0.5), (0.1, 0.1, 0.1))
CARD = noshadow(tex_plane('Card', 1.6, 2.0, mat('cardm', '#FAFAF4', 0.8), HIDE))
CRUMB = [obj_from(SPH, 'Crumb%d' % k, HIDE, None, mat('crumb', '#B8823A', 0.7), (0.12, 0.12, 0.1)) for k in range(6)]
# ---- thought-bubble trail dots (white, dark rim via two spheres)
DOTS = []
for k in range(36):
    g = empty('Dot%d' % k, HIDE); obj_from(SPH, 'DotW', (0, 0, 0), g, mat('dotw', '#FFFFFF', 0.4, '#FFFFFF', 0.6), (1.0, 1.0, 1.0))
    obj_from(SPH, 'DotK', (0, 0.06, 0), g, mat('dotk', '#1E1E24', 0.5), (1.12, 1.0, 1.12)); DOTS.append(g)
UI = {}
for nm, png, h in [('school', 'b_school.png', 2.0), ('oops', 'b_oops.png', 2.0), ('pizza', 'b_pizza.png', 2.0), ('hw', 'b_hw.png', 2.2), ('unfair', 'b_unfair.png', 2.0),
                   ('same', 'b_same.png', 2.0), ('nothing', 'b_nothing.png', 2.0), ('heart', 'b_heart.png', 2.4), ('finally', 'b_finally.png', 2.0), ('monday', 'b_monday.png', 2.0),
                   ('meat', 'b_meat.png', 2.0), ('cookies', 'b_cookies.png', 2.0), ('tv', 'b_tv.png', 2.0), ('fav', 'b_fav.png', 2.6), ('sorry', 'b_sorry.png', 1.8), ('card', 'b_card.png', 1.8),
                   ('x1', 'b_pizza.png', 1.6), ('x2', 'b_oops.png', 1.6), ('x3', 'b_school.png', 1.6), ('x4', 'b_same.png', 1.6), ('x5', 'b_nothing.png', 1.6), ('x6', 'b_heart.png', 1.6),
                   ('dexcuse', 'ui_d_excuse.png', 1.05), ('dhw', 'ui_d_hw.png', 1.05), ('dyes', 'ui_d_yes.png', 1.0), ('detention', 'ui_detention.png', 1.1), ('silent', 'ui_silent.png', 1.1),
                   ('report', 'ui_report.png', 1.2), ('opt1', 'ui_opt1.png', 1.2), ('opt2', 'ui_opt2.png', 1.2), ('or', 'ui_or.png', 0.8)]:
    UI[nm] = ui_plane('UI_' + nm, png, h)
UIQ = []
def ui_at(nm, pos, k=1.0, face=None):
    UIQ.append((nm, Vector(pos), k, face))
def ui_flush():
    bpy.context.view_layer.update()
    for nm, p, k, face in UIQ:
        o = UI[nm]; c = face if face is not None else CAM.location
        o.location = p; o.rotation_euler = (0, 0, math.atan2(c[0] - p[0], -(c[1] - p[1]))); o.scale = (max(1e-3, k),) * 3
    UIQ.clear()
