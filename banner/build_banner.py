"""The banner of my GitHub profile, drawn in Blender by this script.

Chiheb (شهاب) is Arabic for shooting star, so my mark crosses the sky. Its three dots are the dots of the
first letter, ش. In one loop of 6 seconds, each light sets off the next:

    a bottle drops into the Skimmer > its message runs along the quay to the server racks > the sign with my
    name in Arabic lights up > the star flies on > a new star draws the mark and switches my name back on

    python build_banner.py --render banner.png --width 800 --samples 24 --skimmer ../../skimmer-fleet
    python build_banner.py --render frames --frames all --loop banner.webp --width 1000 --samples 24

Needs: pip install bpy==5.3.1 numpy pillow, Space Grotesk Bold (font), and a clone of skimmer-fleet.
"""
import importlib.util
import math
import os
import random
import re
import sys
import tempfile

os.environ["HOME"] = tempfile.mkdtemp()
import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CYAN, PINK, AMBER, WHITE = (0.0, 0.87, 1.0), (1.0, 0.0, 0.21), (1.0, 0.47, 0.0), (1.0, 1.0, 1.0)  # the colours of my site
VIOLET = (0.28, 0.12, 0.75)

# My mark, from the logo of chihebbencheikh.com (512 x 512, y down).
MARK_TAIL = [(-560, -345), (-120, -48), (180, 170), (330, 280)]
MARK_HOOK = [((330, 280), (358, 302), (382, 332), (378, 365)), ((378, 365), (374, 398), (348, 418), (305, 425)),
             ((305, 425), (270, 430), (240, 422), (215, 408))]
MARK_OUT = [(215, 408), (115, 352), (55, 215), (95, -80)]  # not in the logo: the way the star leaves
JOIN, HOLD, OUT = 90, 162, 222  # places on that path: the bright head, the end of the mark, out of the picture
MARK_AT, MARK_SCALE = (1.5, 60, 16.0), 0.034
MARK_DOTS = [((140, 123), 11, CYAN), ((200, 131), 12, PINK), ((260, 169), 11, AMBER)]
# My first name in Arabic, joined and drawn with the font Cairo (OFL licence).
NAME = ["M94.3 100L94.3 29.7L109.5 29.7L109.5 86.9L130.8 86.9Q130.7 86.2 130.6 85.5Q130.2 81.2 130.2 76.4"
        "Q130.2 71.4 130.7 66.8Q131.2 62.2 131.9 58.5Q132.6 54.7 133.2 52.4Q135.6 51.5 140.8 50.6Q146 49.7 152.4 49.7"
        "Q161.5 49.7 167.6 52.2Q173.6 54.7 176.7 60.3Q179.7 65.9 179.7 75.3L179.7 86.9L201.4 86.9L201.4 60L216.7 60"
        "L216.7 86.9L223.8 86.9Q226.9 86.9 228.6 86Q230.2 85 230.9 82Q231.5 79.1 231.5 73.1L231.5 55L246.8 55L246.8 73.1"
        "Q246.8 80 245.4 85.1Q246.4 85.7 247.4 86.2Q249.2 86.9 251 86.9L261.8 86.9L261.8 72.6Q261.8 71.1 261.5 67.8"
        "Q261.1 64.6 260.5 60.4Q259.8 56.3 259 52L274 49.7Q274.7 53.3 275.4 57.8Q276.1 62.3 276.6 66.3"
        "Q277.1 70.3 277.1 72.6L277.1 100L251 100Q246.6 100 242.4 98.3Q240.2 97.5 238.2 96.3Q237.5 96.8 236.8 97.2"
        "Q231.7 100 223.8 100L179.7 100L179.7 106.6Q179.7 114.1 176.7 118.6Q173.6 123.1 167.6 125.1"
        "Q161.5 127.1 152.3 127.1Q146 127.1 140.8 126.4Q135.6 125.7 133.2 125Q132.6 123.1 131.9 120.1"
        "Q131.2 117.2 130.7 113.5Q130.2 109.8 130.2 105.8Q130.2 102.8 130.5 100ZM38 100Q27 100 19.4 97"
        "Q11.8 94.1 7.9 88.3Q4 82.5 4 74Q4 71.6 4.3 69Q4.6 66.4 5 64Q5.4 61.6 5.8 59.7Q6.2 57.9 6.4 56.9L21.3 59.8"
        "Q21 61.3 20.5 63.7Q20 66.1 19.7 68.8Q19.3 71.4 19.3 73.8Q19.3 77.7 20.6 80.2Q21.9 82.8 24.4 84.3"
        "Q26.9 85.8 30.6 86.4Q34.2 86.9 38.9 86.9L64.7 86.9L64.7 49.7L80 49.7L80 100ZM164.5 86.9L164.5 75.2"
        "Q164.5 70.4 163.4 67.8Q162.3 65.1 159.7 63.9Q157.1 62.8 152.5 62.8Q149.4 62.8 146.5 63.1Q146.1 65.9 145.9 69"
        "Q145.5 72.9 145.5 76.4Q145.5 79.7 145.8 83.3Q146 85.2 146.2 86.9L164.5 86.9ZM145.9 100Q145.8 100.6 145.8 101.2"
        "Q145.5 103.9 145.5 105.9Q145.5 108.3 145.8 111.1Q145.9 112.4 146.1 113.7Q149.2 114 152.5 114"
        "Q157.3 114 159.9 113.2Q162.5 112.5 163.5 110.8Q164.5 109 164.5 106L164.5 100L145.9 100ZM35.4 122.4L35.4 110.2"
        "L50.8 110.2L50.8 122.4ZM222.1 40.4L222.1 28.2L236.7 28.2L236.7 40.4ZM241.8 40.4L241.8 28.2L256.4 28.2"
        "L256.4 40.4ZM232.7 24.5L232.7 13.9L245.8 13.9L245.8 24.5Z"]

FRAMES, SPEED = 96, 16  # a loop of 6 seconds
CATCH, SEND, ARRIVE, LEAVE, GONE, COME, LAND = 14, 16, 42, 48, 63, 66, 87  # the frames when things happen
SWAY, NAME_DISTANCE = 0.8, 34.2  # the camera glides this far to each side, and how far away the name stands


# ---- Time ----

def rise(frame, a, b):
    """0 before a, 1 after b, smooth between."""
    t = min(max((frame - a) / (b - a), 0), 1)
    return t * t * (3 - 2 * t)


def flash(frame, at, fade=14):
    """Goes up in two frames and fades out, also over the end of the loop."""
    age = (frame - at) % FRAMES
    return min(age / 2, 1) * max(0, 1 - age / fade) ** 1.5


def along(path, distance):
    """The point this far down a line."""
    for a, b in zip(path, path[1:]):
        step = math.dist(a, b)
        if distance <= step:
            return tuple(p + (q - p) * max(distance, 0) / step for p, q in zip(a, b))
        distance -= step
    return tuple(path[-1])


def length(path):
    return sum(math.dist(a, b) for a, b in zip(path, path[1:]))


# ---- Materials ----

def surface(name, color, rough=0.5, metal=0.0, glow=None, power=1.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    node = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    node.inputs["Base Color"].default_value = (*color, 1)
    node.inputs["Roughness"].default_value, node.inputs["Metallic"].default_value = rough, metal
    if glow:
        node.inputs["Emission Color"].default_value, node.inputs["Emission Strength"].default_value = (*glow, 1), power
    return mat


def neon(name, color, power=1.6):
    return surface(name, (0, 0, 0), glow=color, power=power)


def shine(mat, color, power, heat=0.0):
    """Change a neon light. With heat its colour moves towards white, as in an overloaded tube."""
    node = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    node.inputs["Emission Color"].default_value = (*[c + (1 - c) * heat for c in color], 1)
    node.inputs["Emission Strength"].default_value = power


def windows(name, color, second, cell, lit, power):
    """A dark wall with a grid of windows. Some are off, each has its own brightness, a few have a second colour."""
    mat = surface(name, (0.006, 0.007, 0.016), 0.35)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")

    def math_node(kind, a, b=0.0):
        node = nodes.new("ShaderNodeMath")
        node.operation = kind
        for socket, value in zip(node.inputs, (a, b)):
            if isinstance(value, (int, float)):
                socket.default_value = value
            else:
                links.new(value, socket)
        return node.outputs[0]

    uv, split = nodes.new("ShaderNodeUVMap"), nodes.new("ShaderNodeSeparateXYZ")
    links.new(uv.outputs[0], split.inputs[0])
    mask, place = None, nodes.new("ShaderNodeCombineXYZ")
    for axis, (size, low, high) in enumerate(((cell[0], 0.2, 0.8), (cell[1], 0.3, 0.75))):
        at = math_node("DIVIDE", split.outputs[axis], size)
        part = math_node("FRACT", at)
        inside = math_node("MULTIPLY", math_node("GREATER_THAN", part, low), math_node("LESS_THAN", part, high))
        mask = inside if mask is None else math_node("MULTIPLY", mask, inside)
        links.new(math_node("FLOOR", at), place.inputs[axis])
    links.new(nodes.new("ShaderNodeObjectInfo").outputs["Random"], place.inputs[2])
    noise = nodes.new("ShaderNodeTexWhiteNoise")
    links.new(place.outputs[0], noise.inputs["Vector"])
    tones = nodes.new("ShaderNodeSeparateColor")
    links.new(noise.outputs["Color"], tones.inputs[0])
    on = math_node("LESS_THAN", noise.outputs["Value"], lit)
    level = math_node("MULTIPLY", math_node("ADD", math_node("POWER", tones.outputs[0], 2.5), 0.12), power)
    clock = nodes.new("ShaderNodeValue")  # 0 to 1 over the loop: one window in twelve goes on and off
    clock.name = "Clock"
    awake = math_node("GREATER_THAN", math_node("FRACT", math_node("ADD", clock.outputs[0], math_node("MULTIPLY", tones.outputs[0], 13))), 0.4)
    awake = math_node("MAXIMUM", awake, math_node("GREATER_THAN", tones.outputs[2], 0.08))
    on = math_node("MULTIPLY", on, awake)
    links.new(math_node("MULTIPLY", math_node("MULTIPLY", mask, on), level), shader.inputs["Emission Strength"])
    mix = nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    colors = [s for s in mix.inputs if s.type == "RGBA"]
    colors[0].default_value, colors[1].default_value = (*color, 1), (*second, 1)
    links.new(math_node("GREATER_THAN", tones.outputs[1], 0.84), mix.inputs[0])
    links.new(next(s for s in mix.outputs if s.type == "RGBA"), shader.inputs["Emission Color"])
    return mat


# ---- Shapes ----

def add(name, data, mat=None):
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    if mat:
        data.materials.append(mat)
    return obj


def block(name, x, y, z, w, d, h, mat):
    """A box standing on z, its front at y. The texture coordinates are in metres, so all windows are one size."""
    a, b = x - w / 2, x + w / 2
    points = [(a, y, z), (b, y, z), (b, y + d, z), (a, y + d, z), (a, y, z + h), (b, y, z + h), (b, y + d, z + h), (a, y + d, z + h)]
    faces = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    layer = mesh.uv_layers.new(name="UVMap")
    for face, size in zip(mesh.polygons, (w, d, w, d, 0)):
        for loop, (u, v) in zip(face.loop_indices, ((0, 0), (size, 0), (size, h if size else 0), (0, h if size else 0))):
            layer.data[loop].uv = (u, v)
    return add(name, mesh, mat)


def bar(name, points, radius, mat, closed=False, pointed=False):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution = "3D", radius, 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for i, (p, at) in enumerate(zip(spline.points, points)):
        p.co = (*at, 1)
        p.radius = i / (len(points) - 1) if pointed else 1
    spline.use_cyclic_u = closed
    return add(name, curve, mat)


def ball(name, at, radius, mat, fine=24):
    mesh = bpy.data.meshes.new(name)
    rings = fine // 2
    points = [(radius * math.sin(math.pi * i / rings) * math.cos(2 * math.pi * j / fine),
               radius * math.sin(math.pi * i / rings) * math.sin(2 * math.pi * j / fine), radius * math.cos(math.pi * i / rings))
              for i in range(rings + 1) for j in range(fine)]
    faces = [(i * fine + j, i * fine + (j + 1) % fine, (i + 1) * fine + (j + 1) % fine, (i + 1) * fine + j)
             for i in range(rings) for j in range(fine)]
    mesh.from_pydata(points, [], faces)
    mesh.shade_smooth()
    obj = add(name, mesh, mat)
    obj.location = at
    return obj


def bezier(a, b, c, d, steps):
    for i in range(steps):
        t = i / steps
        yield tuple((1 - t) ** 3 * p + 3 * t * (1 - t) ** 2 * q + 3 * t * t * (1 - t) * r + t ** 3 * s for p, q, r, s in zip(a, b, c, d))


def in_the_sky(x, y):
    return MARK_AT[0] + (x - 256) * MARK_SCALE, MARK_AT[1], MARK_AT[2] + (256 - y) * MARK_SCALE


def star_path():
    """The whole flight, as points in the sky."""
    hook = [p for part in MARK_HOOK for p in bezier(*part, (HOLD - JOIN) // 3)]
    return [in_the_sky(*p) for p in [*bezier(*MARK_TAIL, JOIN), *hook, *bezier(*MARK_OUT, OUT - HOLD), MARK_OUT[-1]]]


def spot(path, i):
    """The point at place i of a path, also between two points."""
    i = min(max(i, 0), len(path) - 1.001)
    a, b, t = path[int(i)], path[int(i) + 1], i % 1
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def shooting_star(lights, path, first, last, head, dots=(1, 1, 1)):
    """My mark: a tail that appears out of nothing, a bright head, and the bowl of the letter.

    first, last and head are places on the path, so the star can write the mark and then fly on.
    """
    scale, around, steps, points, colors, made = MARK_SCALE, 16, 160, [], [], []
    leaving = min(first / 40, 1)
    for step in range(steps + 1):
        part = step / steps
        i = first + (last - first) * part
        p, before, after = spot(path, i), spot(path, i - 0.5), spot(path, i + 0.5)
        dx, dz = after[0] - before[0], after[2] - before[2]
        long = math.hypot(dx, dz)
        side, t = (-dz / long, dx / long), min(i / JOIN, 1)
        wide, white, bright = 0.08 + 0.92 * t ** 1.4, max(0.0, (t - 0.55) / 0.45) ** 1.5, t ** 2.2
        if JOIN < i <= HOLD:  # a pen stroke: a little thinner at the end
            wide *= 1 - 0.35 * ((i - JOIN) / (HOLD - JOIN)) ** 3
        if last < HOLD:  # still flying: white hot at the tip
            white, bright = max(white, part ** 6), max(bright, part ** 8)
        # On its way out it is a comet: thin and blue at the end, white at the head.
        wide, white, bright = (a + (b - a) * leaving for a, b in zip((wide, white, bright), (0.1 + 0.9 * part, part ** 3, part ** 1.6)))
        color = [(c * (1 - white) + white) * (0.03 + 2.4 * bright) for c in CYAN]
        for k in range(around):
            a = 2 * math.pi * k / around
            across, deep = math.cos(a) * 9 * scale * wide, math.sin(a) * 9 * scale * wide
            points.append((p[0] + side[0] * across, p[1] + deep, p[2] + side[1] * across))
            colors.append((*color, 1))
    faces = [(i * around + k, (i + 1) * around + k, (i + 1) * around + (k + 1) % around, i * around + (k + 1) % around)
             for i in range(steps) for k in range(around)]
    if last - first > 0.8:
        mesh = bpy.data.meshes.new("Shooting star")
        mesh.from_pydata(points, [], faces)
        paint = mesh.color_attributes.new("Light", "FLOAT_COLOR", "POINT")
        for point, color in zip(paint.data, colors):
            point.color = color
        made.append(add("Shooting star", mesh, lights["stroke"]))
        made.append(ball("Star head", spot(path, head), 19 * scale, lights["head"]))
        if last > head:
            made.append(ball("Star tip", spot(path, last), 9 * scale * (0.65 if last >= HOLD else 1), lights["tip"]))
    for i, ((x, y), radius, _) in enumerate(MARK_DOTS):
        if dots[i] > 0:
            made.append(ball(f"Dot {i}", in_the_sky(x, y), radius * scale * dots[i], lights["dots"][i]))
    return made


def star_lights():
    stroke = neon("Star light", WHITE, 1.0)
    attribute = stroke.node_tree.nodes.new("ShaderNodeVertexColor")
    attribute.layer_name = "Light"
    shader = next(n for n in stroke.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    stroke.node_tree.links.new(attribute.outputs[0], shader.inputs["Emission Color"])
    return {"stroke": stroke, "tip": neon("Star tip", WHITE, 2.4), "head": neon("Star head", WHITE, 4),
            "dots": [neon(f"Dot {i}", color, 1.1) for i, (_, _, color) in enumerate(MARK_DOTS)]}


def stardust(dice, path, looks):
    """Grains that fall off the star on its way. Each one knows the frame when the star drops it."""
    grains = []
    for _ in range(150):
        where = dice.uniform(0.25, 1)
        born = next(f for f in range(COME, LAND + 1) if rise(f, COME, LAND) >= where)
        at = Vector(spot(path, where * HOLD))
        grains.append((ball("Stardust", at, dice.uniform(0.1, 0.24), dice.choice(looks), 8), at, born, dice.uniform(9, 20),
                       Vector((dice.uniform(-0.13, 0.05), 0, dice.uniform(-0.13, 0.11)))))
    return grains


def fall(grains, frame):
    for grain, start, born, life, drift in grains:
        age = (frame - born) % FRAMES
        grain.hide_render = age >= life
        grain.location = start + drift * age - Vector((0, 0, 0.007 * age * age))
        grain.scale = [1 - age / life] * 3


def outline_sign(name, paths, at, scale, middle, mat):
    """A flat neon shape from drawing commands (y down), standing up. `middle` is its lowest point, halfway."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.fill_mode, curve.extrude = "2D", "BOTH", 0.08
    for path in paths:
        for part in re.findall(r"M[^M]+", path):
            points = []
            for kind, rest in re.findall(r"([MLQ])([^MLQZ]+)", part):
                v = [float(n) for n in re.findall(r"-?[\d.]+", rest)]
                if kind == "Q":
                    a, b, c = points[-1], v[0:2], v[2:4]
                    points += [tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * q + t * t * r for p, q, r in zip(a, b, c))
                               for t in (i / 12 for i in range(1, 12))]
                points.append(tuple(v[-2:]))
            spline = curve.splines.new("POLY")
            spline.points.add(len(points) - 1)
            for p, (x, y) in zip(spline.points, points):
                p.co = ((x - middle[0]) * scale, (middle[1] - y) * scale, 0, 1)
            spline.use_cyclic_u = True
    obj = add(name, curve, mat)
    obj.location, obj.rotation_euler = at, (math.radians(90), 0, 0)
    steel = surface("Steel", (0.05, 0.05, 0.07), 0.4, 0.8)
    for dx in (-0.4, 0.4):
        bar("Post", [(at[0] + dx, at[1] + 0.15, at[2] - 0.8), (at[0] + dx, at[1] + 0.15, at[2] + 0.6)], 0.04, steel)


def name_sign(font, y, z, size, middle):
    """The three words, in the colours of the site, standing on the quay."""
    face = bpy.data.fonts.load(font)
    words, x = [], 0.0
    for word, color, power in (("CHIHEB", WHITE, 1.25), ("BEN", CYAN, 1.7), ("CHEIKH", PINK, 1.7)):
        curve = bpy.data.curves.new(word, "FONT")
        curve.body, curve.font, curve.size, curve.extrude, curve.space_character = word, face, size, size * 0.06, 1.04
        mat = neon(word, color, power)
        obj = add(word, curve, mat)
        obj.rotation_euler.x = math.radians(90)
        bpy.context.view_layer.update()
        words.append((obj, x, mat, color, power))
        x += obj.dimensions.x + size * 0.36
    for obj, at, *_ in words:
        obj.location = (middle - (x - size * 0.36) / 2 + at, y, z)
    return [word[2:] for word in words]


def lattice_tower(x, y, height, base, mat, power=2.4):
    def half(h):
        return base / 2 * (1 - h) ** 2.4 + 0.12
    levels = [i / 13 for i in range(14)]
    signs = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    for sx, sy in signs:
        bar("Leg", [(x + sx * half(h), y + sy * half(h), h * height) for h in levels], 0.06, mat)
    for low, high in zip(levels, levels[1:]):
        a, b = half(low), half(high)
        bar("Ring", [(x + sx * b, y + sy * b, high * height) for sx, sy in signs], 0.035, mat, closed=True)
        for (sx, sy), (tx, ty) in zip(signs, signs[1:] + signs[:1]):
            bar("Brace", [(x + sx * a, y + sy * a, low * height), (x + tx * b, y + ty * b, high * height)], 0.022, mat)
            bar("Brace", [(x + tx * a, y + ty * a, low * height), (x + sx * b, y + sy * b, high * height)], 0.022, mat)
    bar("Mast", [(x, y, height), (x, y, height * 1.2)], 0.045, mat)
    deck = neon("Deck", (1, 0.75, 0.45), power)
    for h, w in ((0.36, 1.35), (0.66, 0.8)):
        block("Deck", x, y - w / 2 * 1.2, h * height, w * 1.25, w * 1.25, 0.32, deck)


def needle_tower(x, y, height, mat):
    def half(h):
        return 0.85 * (1 - h) ** 0.8 + 0.12
    levels = [i / 16 for i in range(17)]
    for k in range(8):
        a = 2 * math.pi * k / 8
        bar("Rib", [(x + half(h) * math.cos(a + h * 1.2), y + half(h) * math.sin(a + h * 1.2), h * height) for h in levels], 0.035, mat)
    for h in levels[1:]:
        bar("Ring", [(x + half(h) * math.cos(2 * math.pi * k / 20), y + half(h) * math.sin(2 * math.pi * k / 20), h * height) for k in range(20)], 0.02, mat, closed=True)
    for h, r in ((0.62, 1.05), (0.80, 0.8)):
        for dz in (0, 0.14, 0.28, 0.42):
            bar("Deck", [(x + r * (1 - dz * 0.5) * math.cos(2 * math.pi * k / 24), y + r * (1 - dz * 0.5) * math.sin(2 * math.pi * k / 24), h * height + dz) for k in range(24)], 0.05, mat, closed=True)
    bar("Mast", [(x, y, height), (x, y, height * 1.18)], 0.04, mat)


def rack(x, y, z, w, d, units, lights, dice):
    """A server rack as tall as a house: one shelf per unit, with its row of status lights."""
    shell, shelf = surface("Rack", (0.012, 0.013, 0.024), 0.35, 0.5), surface("Shelf", (0.03, 0.033, 0.055), 0.3, 0.6)
    step, blinking = 0.42, []
    block("Rack", x, y, z, w, d, units * step + 0.3, shell)
    for i in range(units):
        low = z + 0.15 + i * step
        block("Unit", x, y - 0.08, low + 0.03, w * 0.86, 0.1, step - 0.08, shelf)
        accent = lights[0] if dice.random() < 0.75 else dice.choice(lights)
        for k in range(dice.randint(3, 7)):
            lamp = block("Light", x - w * 0.36 + k * 0.17, y - 0.1, low + 0.14, 0.09, 0.03, 0.09, accent)
            if dice.random() < 0.3:
                blinking.append((lamp, dice.choice((3, 4, 6, 8)), dice.random()))
        if dice.random() < 0.7:
            wide = w * dice.uniform(0.12, 0.3)
            block("Slot", x + w * 0.38 - wide / 2, y - 0.1, low + 0.16, wide, 0.03, 0.045, accent)
    for side in (-1, 1):
        bar("Rack edge", [(x + side * w / 2, y - 0.02, z), (x + side * w / 2, y - 0.02, z + units * step + 0.3)], 0.022, lights[0])
    return blinking


# ---- The picture ----

def city(dice):
    styles = [windows("Cyan windows", CYAN, AMBER, (0.27, 0.38), 0.5, 1.6), windows("Pink windows", PINK, CYAN, (0.33, 0.34), 0.42, 1.6),
              windows("Amber windows", AMBER, PINK, (0.3, 0.42), 0.45, 1.4), windows("Violet windows", VIOLET, CYAN, (0.26, 0.34), 0.45, 1.7)]
    far = [windows("Far cyan", (0.05, 0.4, 0.75), VIOLET, (0.42, 0.55), 0.35, 0.5), windows("Far violet", VIOLET, PINK, (0.42, 0.55), 0.35, 0.55)]
    edges = [neon("Cyan edge", CYAN, 1.6), neon("Pink edge", PINK, 1.6), neon("Amber edge", AMBER, 1.5)]
    for y, count, reach, low, high, looks in ((46, 40, 46, 3, 8.5, far), (30, 30, 34, 2.5, 7, far), (16, 25, 25, 2.5, 5.6, styles), (8, 20, 20, 1.6, 4, styles)):
        for i in range(count):
            x = -reach + 2 * reach * (i + dice.uniform(0.2, 0.8)) / count
            w, h = dice.uniform(1.3, 2.8) * (1 + y / 60), dice.uniform(low, high)
            place = y + dice.uniform(0, 4)
            block("House", x, place, 0.5, w, w, h, dice.choice(looks))
            if looks is styles and dice.random() < 0.4:
                edge = dice.choice(edges)
                bar("Roof light", [(x - w / 2, place, h + 0.5), (x + w / 2, place, h + 0.5)], 0.03, edge)
            if looks is styles and dice.random() < 0.3:
                bar("Antenna", [(x, place + 0.4, h + 0.5), (x, place + 0.4, h + 0.5 + dice.uniform(0.6, 1.6))], 0.018, dice.choice(edges))
    return edges


def water():
    mat = surface("Water", (0.004, 0.008, 0.02), 0.06)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    coord, stretch, noise, bump = (nodes.new(t) for t in ("ShaderNodeNewGeometry", "ShaderNodeMapping", "ShaderNodeTexNoise", "ShaderNodeBump"))
    stretch.inputs["Scale"].default_value = (0.55, 1.5, 1)
    noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = 1.5, 3
    bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = 0.22, 0.12
    noise.noise_dimensions = "4D"
    links.new(coord.outputs["Position"], stretch.inputs["Vector"])
    links.new(stretch.outputs[0], noise.inputs["Vector"])
    links.new(noise.outputs[0], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    mesh = bpy.data.meshes.new("Water")
    mesh.from_pydata([(-90, -60, 0), (90, -60, 0), (90, 1, 0), (-90, 1, 0)], [], [(0, 1, 2, 3)])
    add("Water", mesh, mat)
    return stretch, noise


def skimmer(folder, at, scale, turn):
    """The real model of the Skimmer project, not a copy, with trash on its way to the opening."""
    spec = importlib.util.spec_from_file_location("cleaner", os.path.join(folder, "model", "build_cleaner.py"))
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    look = {"shell": model.material("Shell", (0.8, 0.83, 0.82), 0.35), "accent": model.material("Orange", (0.95, 0.22, 0.03), 0.4, glow=0.12),
            "metal": model.material("Metal", (0.55, 0.58, 0.6), 0.3, 1), "dark": model.material("Graphite", (0.035, 0.045, 0.055), 0.4),
            "net": model.material("Net", (0.02, 0.3, 0.25), 0.7), "solar": model.solar_material(), "led": model.material("Status", (0.05, 1, 0.3), glow=8),
            "bottle": model.material("Bottle", (0.15, 0.5, 0.85), 0.15), "can": model.material("Can", (0.75, 0.04, 0.06), 0.3, 0.6)}
    device = model.build_device(look, False, {})
    device.location, device.scale, device.rotation_euler.z = at, [scale] * 3, math.radians(turn)
    trash = [(model.can if i % 2 else model.bottle)(look, i) for i in range(4)]
    for thing in trash:
        thing.scale = [scale] * 3
    x, y, z = at
    paths = [[*bezier((*start, 0.02), (*bend, 0.02), (x - 1.6, y - 2.4, 0.02), (x - 0.2, y - 0.43, 0.02), 40), (x, y, -0.5)]
             for start, bend in (((-10.5, y - 1.2), (-3, y - 0.2)), ((x - 5.4, y - 5), (x - 4.6, y - 1.4)))]
    ring = [(x + 2.14 * scale * math.cos(a), y + 2.14 * scale * math.sin(a), 0.02) for a in (math.pi * i / 36 for i in range(72))]
    mouth = neon("Ring of light", CYAN)
    bar("Ring of light", ring, 0.028, mouth, closed=True)
    bpy.context.view_layer.update()
    return device, trash, paths, mouth, device.matrix_world @ Vector((*model.EYE[:2], model.EYE[2] + 0.5))


def drift(trash, paths, frame):
    """Two bottles from the left and two cans from the front. In one loop each takes the place of the one before it,
    so the last picture runs into the first."""
    for i, thing in enumerate(trash):
        path = paths[i % 2]
        way = (i / 4 + (frame - CATCH) / FRAMES / 2) % 1 * length(path)
        thing.location = along(path, way)
        ahead = Vector(along(path, way + 0.1)) - Vector(along(path, way - 0.1))
        swing = 2 * math.pi * frame / FRAMES + i % 2 * 2
        thing.location.z += 0.03 * math.sin(2 * swing)
        thing.rotation_euler = (math.radians(86 + 5 * math.sin(swing)), 0, math.atan2(ahead.y, ahead.x) + math.radians(90 + 12 * math.sin(swing)))


def message(frame, mast, route, wave, streak):
    """Three radio waves at the mast, then a light that runs along the quay to the racks and up to the sign."""
    made = []
    for age in (frame - SEND, frame - SEND - 4, frame - SEND - 8):
        if 0 <= age < 13:
            r = 0.12 + 0.075 * age
            circle = [(mast[0] + r * math.cos(a), mast[1], mast[2] + r * math.sin(a)) for a in (math.pi * i / 24 for i in range(48))]
            made.append(bar("Radio wave", circle, 0.036 * (1 - age / 13), wave, closed=True))
    if SEND + 3 < frame <= ARRIVE + 3:
        head = length(route) * (frame - SEND - 3) / (ARRIVE - SEND - 3)
        made.append(bar("Message", [along(route, head - 3.6 * (1 - i / 14)) for i in range(15)], 0.085, streak, pointed=True))
    return made


def light(name, at, target, power, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.size, data.color = power, size, color
    obj = add(name, data)
    obj.location = at
    obj.rotation_euler = (Vector(target) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    return obj


def sky(scene):
    scene.world = bpy.data.worlds.new("Night")
    scene.world.use_nodes = True
    nodes, links = scene.world.node_tree.nodes, scene.world.node_tree.links
    background = next(n for n in nodes if n.type == "BACKGROUND")
    coord, split, ramp = (nodes.new(t) for t in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB"))
    links.new(coord.outputs["Generated"], split.inputs[0])
    links.new(split.outputs[2], ramp.inputs[0])
    links.new(ramp.outputs[0], background.inputs[0])
    stops = ramp.color_ramp.elements
    stops[0].position, stops[0].color = 0.0, (0.075, 0.018, 0.13, 1)
    stops[1].position, stops[1].color = 0.42, (0.003, 0.003, 0.011, 1)
    middle = stops.new(0.17)
    middle.color = (0.018, 0.009, 0.06, 1)


def haze(y, color, top):
    """A sheet of mist between two rows of houses, thick near the ground, so the far ones look far."""
    mat = bpy.data.materials.new("Haze")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    place, split, fade, light_, clear, both, out = (nodes.new("ShaderNode" + t) for t in (
        "NewGeometry", "SeparateXYZ", "MapRange", "Emission", "BsdfTransparent", "AddShader", "OutputMaterial"))
    fade.interpolation_type = "SMOOTHSTEP"
    fade.inputs["From Min"].default_value, fade.inputs["From Max"].default_value = 0, top
    fade.inputs["To Min"].default_value, fade.inputs["To Max"].default_value = 1, 0
    light_.inputs["Color"].default_value = (*color, 1)
    links.new(place.outputs["Position"], split.inputs[0])
    links.new(split.outputs[2], fade.inputs["Value"])
    links.new(fade.outputs[0], light_.inputs["Strength"])
    links.new(clear.outputs[0], both.inputs[0])
    links.new(light_.outputs[0], both.inputs[1])
    links.new(both.outputs[0], out.inputs[0])
    mesh = bpy.data.meshes.new("Haze")
    mesh.from_pydata([(-80, y, 0.5), (80, y, 0.5), (80, y, top), (-80, y, top)], [], [(0, 1, 2, 3)])
    add("Haze", mesh, mat)


def glow(path, out, corner, power=1.0):
    """Shrink the picture, add the light that spills around neon in a real lens, and round the corners."""
    import numpy as np
    img = Image.open(path).convert("RGB").reduce(2)
    base = np.asarray(img, dtype=np.float32) / 255
    bright = np.clip(base - 0.35, 0, 1) * (base.max(axis=2, keepdims=True) > 0.5)
    seed, total = Image.fromarray((bright * 255).astype("uint8")), np.zeros_like(base)
    for radius, share in ((0.0025, 0.55), (0.008, 0.5), (0.028, 0.55)):
        total += share * np.asarray(seed.filter(ImageFilter.GaussianBlur(radius * img.width)), dtype=np.float32) / 255
    done = 1 - (1 - base) * (1 - np.clip(total * power, 0, 1))
    result = Image.fromarray((np.clip(done, 0, 1) * 255).round().astype("uint8"))
    if corner:
        mask = Image.new("L", (img.width * 4, img.height * 4), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.width * 4 - 1, img.height * 4 - 1), corner * img.width * 4, fill=255)
        result.putalpha(mask.resize(img.size, Image.LANCZOS))
    result.save(out)


def save_loop(folder, path, quality=62):
    """All the pictures as one moving file."""
    frames = [Image.open(os.path.join(folder, f"{i:04d}.png")).convert("RGBA") for i in range(FRAMES)]
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=round(1000 / SPEED), loop=0, quality=quality, method=6)


def moment(frame):
    """Where on its path the stroke begins, where it ends, where the head is, and the size of the three dots.

    The loop starts with the whole mark, so a still first frame looks right.
    """
    if frame < COME - 2:  # the head flies on through the hook and takes the tail along
        gone = min(max((frame - LEAVE) / (GONE - LEAVE), 0), 1)
        head = JOIN + (OUT - JOIN) * gone ** 1.6
        return OUT * gone ** 1.8, max(HOLD, head), head, [1 - rise(frame, GONE - 7 + 2 * i, GONE - 3 + 2 * i) for i in range(3)]
    pop, last = [0, 0.7, 1.25, 1.1, 1], HOLD * rise(frame, COME, LAND)
    return 0, last, min(last, JOIN), [pop[min(max(frame - LAND + 1 - 2 * i, 0), 4)] for i in range(3)]


def main(output, width, samples, font, folder, frames=None):
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)
    scene, dice = bpy.context.scene, random.Random(7)
    sky(scene)
    stretch, noise = water()
    edges = city(dice)
    haze(27, (0.030, 0.010, 0.060), 11)
    haze(13.5, (0.010, 0.012, 0.040), 7)
    block("Quay", 0, -0.6, 0, 120, 70, 0.5, surface("Quay", (0.012, 0.012, 0.022), 0.4))
    bar("Quay light", [(-60, -0.62, 0.42), (60, -0.62, 0.42)], 0.025, neon("Quay light", CYAN, 1.1))
    answer = neon("Rack with the sign", PINK, 1.6)
    blinking = rack(-14.0, 2.4, 0.5, 2.5, 2, 9, edges, dice)
    blinking += rack(-10.9, 3.0, 0.5, 2.6, 2, 6, [answer, edges[0], edges[2]], dice)
    blinking += rack(11.9, 2.6, 0.5, 2.3, 2, 7, [edges[2], edges[0], edges[1]], dice)
    blinking += rack(14.35, 2.2, 0.5, 2.1, 2, 10, edges, dice)
    sign = neon("Name light", PINK, 1.7)
    outline_sign("Name in Arabic", NAME, (-10.9, 3.2, 3.95), 3.3 / 284, (142, 128), sign)
    lattice_tower(-19.5, 20, 13.5, 6.4, neon("Tower light", (1.0, 0.36, 0.07), 1.5))
    needle_tower(23.5, 24, 14, neon("Needle light", CYAN, 1.2))
    warning = neon("Warning light", (1, 0.02, 0.02), 3)
    blinking += [(ball("Warning light", at, 0.2, warning), 3, phase) for at, phase in (((-19.5, 20, 13.7), 0), ((23.5, 24, 14.2), 0.4))]
    words = name_sign(font, 0.2, 0.52, 2.0, 0)
    lights = star_lights()
    white = neon("Star", (0.75, 0.85, 1), 1.0)
    stars = [(ball("Small star", (dice.uniform(-55, 55), 85, dice.uniform(8, 34)), dice.uniform(0.03, 0.085), white, 8),
              dice.choice((1, 2, 3)), dice.uniform(0, 6.28)) for _ in range(120)]
    flight = star_path()
    dust = [neon("Stardust", color, power) for color, power in (((0.6, 0.92, 1), 2.6), (CYAN, 2), (PINK, 2.2), (AMBER, 2))]
    grains = stardust(dice, flight, [dust[0]] * 3 + dust[1:])

    device, trash, paths, mouth, mast = skimmer(folder, (5.8, -13.6, 0), 0.44, -10)
    rest = device.rotation_euler.x
    light("Work light", (2.6, -18.5, 6), (5.8, -13.6, 0.4), 330, 2.5, (0.85, 0.93, 1))
    light("Pink rim", (10.2, -9.4, 3), (5.8, -13.6, 0.4), 160, 2, (1, 0.15, 0.45)).visible_glossy = False
    # The message stays at the edge of the quay, also where it climbs. Going back to the rack would look like a bend.
    route = [(x, -0.7, z) for x, z in ((mast[0] * 33.3 / (mast[1] + 34), 0.42), (-8.59, 0.42), (-8.59, 3.38), (-9.77, 3.38), (-9.77, 3.87))]
    signal = neon("Radio wave", CYAN, 1.6), neon("Message", (0.6, 0.97, 1), 2.6)
    starlight = light("Starlight", (0, -10, 17), (0, 4, 1), 0, 3, (0.16, 0.3, 1))

    data = bpy.data.cameras.new("Camera")
    data.lens, data.clip_end = 40, 400
    camera = add("Camera", data)
    camera.location, camera.rotation_euler = (0, -34, 3.6), (math.radians(90), 0, 0)
    scene.camera = camera
    # Drawn twice as large and shrunk later, or the edges of the brightest lights look like stairs.
    scene.render.engine, scene.cycles.samples, scene.cycles.use_denoising = "CYCLES", max(samples // 4, 1), True
    scene.cycles.max_bounces, scene.cycles.diffuse_bounces, scene.cycles.glossy_bounces = 4, 1, 3
    scene.cycles.denoising_prefilter = "FAST"  # looks the same here and saves a third of the time
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x, scene.render.resolution_y = width * 2, round(width * 0.46) * 2
    scene.render.use_persistent_data = True
    clocks = [mat.node_tree.nodes["Clock"] for mat in bpy.data.materials if mat.node_tree and "Clock" in mat.node_tree.nodes]

    passing = []
    for frame in [0] if frames is None else frames:
        t = frame / FRAMES
        turn = 2 * math.pi * t
        for obj in passing:
            bpy.data.objects.remove(obj)
        first, last, head, dots = moment(frame)
        passing = shooting_star(lights, flight, first, last, head, dots) + message(frame, mast, route, *signal)
        fall(grains, frame)
        drift(trash, paths, frame)

        # Each light sets off the next one.
        caught = max(flash(frame, CATCH), flash(frame, CATCH + FRAMES // 2))
        shine(mouth, CYAN, 1.5 + 3 * caught, 0.8 * caught)
        reached = flash(frame, ARRIVE, 22)
        shine(sign, PINK, 1.7 + 1.5 * reached, 0.8 * reached)
        shine(answer, PINK, 1.6 + 2 * flash(frame, ARRIVE - 6, 20), 0.6 * flash(frame, ARRIVE - 6, 20))
        for i, (mat, color, power) in enumerate(words):
            on = LAND - 4 + 2 * i
            dark, back = rise(frame, LEAVE + 2, GONE) - rise(frame, on - 2, on), flash(frame, on - 2)
            shine(mat, color, power * (1 - 0.72 * dark + 0.6 * back), 0.65 * back)
        flying = rise(frame, COME, COME + 5) - rise(frame, LAND, LAND + 8)
        starlight.location.x, starlight.data.energy = spot(flight, last)[0] * 0.6, 6000 * flying

        for clock in clocks:
            clock.outputs[0].default_value = t
        for lamp, times, phase in blinking:
            lamp.hide_render = (t * times + phase) % 1 > 0.6
        for small, times, phase in stars:
            small.scale = [1 + 0.7 * math.sin(times * turn + phase)] * 3
        stretch.inputs["Location"].default_value[2] = 0.5 * math.cos(turn)  # a circle, so the water closes the loop too
        noise.inputs["W"].default_value = 0.5 * math.sin(turn)
        device.location.z, device.rotation_euler.x = 0.045 * math.sin(2 * turn), rest + math.radians(1.2) * math.sin(turn)
        camera.location.x = SWAY * math.sin(turn)
        data.shift_x = -camera.location.x * data.lens / data.sensor_width / NAME_DISTANCE  # so the name stays where it is

        path_out = os.path.abspath(output if frames is None else os.path.join(output, f"{frame:04d}.png"))
        raw = os.path.splitext(path_out)[0] + "-raw.png"
        scene.render.filepath = raw
        bpy.ops.render.render(write_still=True)
        glow(raw, path_out, 0.012, 1 + 0.5 * flash(frame, LAND - 2))
        os.remove(raw)


if __name__ == "__main__":
    def option(name, default):
        return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
    which = option("--frames", None)  # "all", or for example "0,50,58,75"
    which = range(FRAMES) if which == "all" else [int(n) for n in which.split(",")] if which else None
    folder = option("--render", "banner.png")
    main(folder, int(option("--width", 1664)), int(option("--samples", 128)),
         option("--font", os.path.join(HERE, "SpaceGrotesk-Bold.ttf")), option("--skimmer", os.path.join(HERE, "..", "..", "skimmer-fleet")), which)
    if "--loop" in sys.argv:
        save_loop(folder, option("--loop", "banner.webp"))
