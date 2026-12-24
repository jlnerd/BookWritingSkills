# The Relay: the disc round a dead star, and one shard holding a laser line.
glass = principled('glass', Base_Color=(.55, .72, 1, 1), Roughness=.035, IOR=1.6, Transmission_Weight=1.0)
weather(glass, 2.4, .35, .01, .28, (.45, .65, 1), .22)
small = [crystal_mesh(i, principled(f'g{i}', Base_Color=(.6 + .1 * (i % 3), .75, 1, 1), Roughness=.08 + .03 * i,
                                    IOR=1.55, Transmission_Weight=.85, Metallic=.15)) for i in range(5)]
look((0, -11, 1.5), (0, 2, -.3), 40, 0.35, (-.2, -2.6, -.5))
hero = inst(crystal_mesh(5, glass, 6), (-.2, -2.6, -.6), 1.6, Euler((.3, -.55, .25)))
for k in range(16):
    sphere('inc', R.uniform(.003, .008), emit('inc', (.7, .85, 1), R.uniform(2, 8)), Vector((-.2, -2.6, -.6)) + Vector((R.gauss(0, .14), R.gauss(0, .1), R.gauss(0, .35))), 2)
for k in range(-13, 14):  # the strata that make it a mirror: thin seams of light inside the stone
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=6, radius1=.33, radius2=.33, depth=.007)
    o = add(bpy.data.objects.new('layer', mesh_obj('layer', bm, emit('lay', (.45, .72, 1), .3 + 2.2 * abs(math.sin(k * 1.9)) ** 6))))
    o.parent = hero; o.location = (0, 0, k * .048); o.scale = (1, .66, 1)
for _ in range(14000):
    a = R.uniform(0, 6.283); rr = R.triangular(3.2, 30, 8)
    p = Vector((2.0 + rr * math.cos(a), 14 + rr * math.sin(a), -1.6 + R.gauss(0, .32) + .06 * rr * math.cos(a)))
    size = R.uniform(.03, .15)
    if (p.x + .2) ** 2 < 2.0 and p.y < 9: size *= .4  # keep the ground behind the hero quiet
    inst(R.choice(small), p, size, rrot())
for _ in range(90):
    inst(R.choice(small), Vector((R.uniform(-4, 4), R.uniform(-7, 0), R.gauss(-1.9, .6))), R.uniform(.03, .13), rrot())
add(bpy.data.objects.new('star', mesh_obj('s', (lambda b: (bmesh.ops.create_icosphere(b, subdivisions=4, radius=.13), b)[1])(bmesh.new()), emit('star', (.82, .9, 1), 500)))).location = (2.0, 14, .1)
beam((-4.2, -8, -2.9), (-.2, -2.95, -.65), (1, .035, .01), 26, .012)
beam((-.2, -2.95, -.65), (7, -1, -1.0), (.6, .8, 1), 8, .006)
light('POINT', (2.0, 14, .6), 26000, (.75, .85, 1))
light('AREA', (-5, -6, 4), 420, (.55, .7, 1), 1.2)
light('AREA', (4, -5, -1), 160, (1, .7, .5), .8)
light('POINT', (-.3, -3.5, -.6), 30, (1, .15, .06))
# rim light from the star's side, shards crossing in front of the beam, a flare where it turns
light('AREA', (1.3, -.6, .7), 110, (.6, .8, 1), .5, (-.2, -2.6, -.6))
light('AREA', (-2.2, -1.4, .2), 60, (.45, .65, 1), .4, (-.2, -2.6, -.6))
for p, q in (((-2.6, -6.3, -2.05), .085), ((-1.55, -5.0, -1.45), .055), ((-.95, -4.0, -1.15), .045)):
    inst(R.choice(small), p, q, rrot())
sphere('flare', .022, emit('flare', (1, .75, .6), 90), (-.2, -2.98, -.65), 3)
