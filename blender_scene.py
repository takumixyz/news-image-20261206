#!/usr/bin/env python3
"""Blender 5.3 headless Cycles scenes for the news-image v3 entry.

Usage (from the work dir):
  blender -b --python blender_scene.py -- --scene hero --out hero_raw.png
  blender -b --python blender_scene.py -- --scene gaza --out gaza_raw.png
  blender -b --python blender_scene.py -- --scene tunnel --out tunnel_raw.png

Each scene is real 3D geometry with Principled materials, a sun/spot/
point light rig and a world background, rendered with Cycles on CPU.
No flat 2D shapes, no imported images.
"""
import argparse
import math
import random
import sys

import bpy
import mathutils

random.seed(42)


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:]
    p = argparse.ArgumentParser()
    p.add_argument("--scene", required=True, choices=["hero", "gaza", "tunnel"])
    p.add_argument("--out", required=True)
    p.add_argument("--samples", type=int, default=48)
    return p.parse_args(argv)


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.materials,
                 bpy.data.lights, bpy.data.cameras):
        pass
    # remove orphan data blocks
    for block in list(bpy.data.meshes):
        if block.users == 0:
            bpy.data.meshes.remove(block)


def setup_render(width, height, samples, out):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.cycles.use_denoising = False
    s.render.resolution_x = width
    s.render.resolution_y = height
    s.render.resolution_percentage = 100
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = out
    s.render.threads_mode = "AUTO"
    # Standard (not filmic/AgX) so the dusk orange and fire glow stay saturated
    try:
        s.view_settings.view_transform = "Standard"
    except Exception:
        pass


def set_world(color, strength=1.0):
    w = bpy.data.worlds["World"]
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (*color, 1.0)
    bg.inputs["Strength"].default_value = strength


def mat_principled(name, color, roughness=0.9, metallic=0.0, emission=None,
                   emission_strength=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission is not None:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "DITHERED"
    return m


def box(name, loc, scale, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        o.data.materials.append(material)
    return o


def cone(name, loc, radius, depth, material, vertices=7):
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius,
                                    radius2=0.0, depth=depth, location=loc)
    o = bpy.context.active_object
    o.name = name
    if material:
        o.data.materials.append(material)
    return o


def sphere(name, loc, radius, material, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    if material:
        o.data.materials.append(material)
    return o


def plane(name, loc, scale, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    if material:
        o.data.materials.append(material)
    return o


def sun(name, loc, rot, energy, color):
    d = bpy.data.lights.new(name, type="SUN")
    d.energy = energy
    d.color = color
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    return o


def point_light(name, loc, energy, color, radius=1.0):
    d = bpy.data.lights.new(name, type="POINT")
    d.energy = energy
    d.color = color
    d.shadow_soft_size = radius
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o


def spot_light(name, loc, rot, energy, color, angle=0.5):
    d = bpy.data.lights.new(name, type="SPOT")
    d.energy = energy
    d.color = color
    d.spot_size = angle
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    return o


def camera(name, loc, target, lens=40):
    d = bpy.data.cameras.new(name)
    d.lens = lens
    o = bpy.data.objects.new(name, d)
    bpy.context.collection.objects.link(o)
    o.location = loc
    direction = mathutils.Vector(target) - mathutils.Vector(loc)
    o.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = o
    return o


# ---------------------------------------------------------------- hero
def build_hero():
    # v2 of the hero: camera pulled back so the headframe is a feature,
    # not the whole frame; mountains flatter and rounder (9-gon cones),
    # sun smaller and orange, no wash-out haze spheres.
    set_world((0.55, 0.32, 0.16), 0.55)
    ground = mat_principled("ground", (0.38, 0.24, 0.13), 1.0)
    rock1 = mat_principled("rock1", (0.40, 0.25, 0.14), 1.0)
    rock2 = mat_principled("rock2", (0.52, 0.33, 0.19), 1.0)
    rock3 = mat_principled("rock3", (0.62, 0.42, 0.26), 1.0)
    steel = mat_principled("steel", (0.07, 0.07, 0.08), 0.45, 0.8)
    glow = mat_principled("glow", (1.0, 0.75, 0.3), 0.5,
                          emission=(1.0, 0.6, 0.2), emission_strength=4.0)
    sun_disc = mat_principled("sundisc", (0.9, 0.3, 0.05), 0.5,
                              emission=(1.0, 0.32, 0.04), emission_strength=3.5)

    plane("ground", (0, 0, 0), (40, 35, 1), ground)
    # dirt road from the foreground to the mine
    plane("road", (2, 4, 0.02), (2.0, 12, 1),
          mat_principled("road", (0.28, 0.19, 0.11), 1.0))
    # layered mountain ridges, far to near: very wide and low so they
    # read as a continuous ridge, not isolated pyramids
    for i, (x, y, r, h, m) in enumerate([
            (-26, -34, 22, 8, rock3), (-6, -36, 24, 10, rock3),
            (16, -34, 21, 8, rock3), (34, -31, 18, 7, rock3),
            (-20, -23, 14, 5, rock2), (0, -24, 15, 6, rock2),
            (20, -22, 13, 5, rock2), (-30, -17, 10, 4, rock1),
            (32, -16, 9, 4, rock1)]):
        c = cone(f"mount{i}", (x, y, h / 2 - 0.5), r, h, m, vertices=9)
        c.rotation_euler = (0, 0, random.uniform(0, 0.6))
    # low orange sun disc (screen-right, since -X is screen-right here)
    sphere("sun", (-17, -30, 6), 2.4, sun_disc)
    # mine headframe tower, smaller and off-centre right (5, -4)
    hx, hy = 5.0, -4.0
    for dx in (-0.8, 0.8):
        box(f"leg{dx}", (hx + dx, hy, 2.5), (0.22, 0.22, 2.5), steel)
    for dy in (-0.8, 0.8):
        box(f"legy{dy}", (hx, hy + dy, 2.5), (0.22, 0.22, 2.5), steel)
    box("head_top", (hx, hy, 5.1), (1.2, 1.2, 0.4), steel)
    box("head_house", (hx, hy, 5.6), (0.7, 0.7, 0.5), steel)
    for ang in (0.6, -0.6):
        box(f"brace{ang}", (hx, hy, 2.5), (0.1, 0.1, 3.2), steel,
            rot=(ang, 0, 0))
        box(f"brace2{ang}", (hx, hy, 2.5), (0.1, 0.1, 3.2), steel,
            rot=(0, ang, 0))
    # mine building with lit windows, left of the tower
    # (windows are thin boxes, not planes: planes lie flat by default)
    box("building", (0.5, -6, 1.1), (1.8, 1.3, 1.1),
        mat_principled("bldg", (0.22, 0.18, 0.14), 0.9))
    for wx in (-0.3, 0.5, 1.3):
        box(f"win{wx}", (wx, -4.62, 1.3), (0.32, 0.05, 0.38), glow)
    # haul truck, screen-left mid-ground, fully in frame
    # (screen-right is -X from this camera, so +X is screen-left)
    box("truck_body", (8.5, -2, 0.7), (1.1, 0.55, 0.65),
        mat_principled("truck", (0.5, 0.32, 0.1), 0.6, 0.3))
    box("truck_cab", (7.2, -2, 0.6), (0.45, 0.5, 0.6),
        mat_principled("cab", (0.65, 0.45, 0.14), 0.6, 0.3))
    sphere("hl1", (6.6, -2.35, 0.45), 0.12, glow)
    sphere("hl2", (6.6, -1.65, 0.45), 0.12, glow)
    # scattered rocks for ground texture
    rock_mat = mat_principled("rock", (0.32, 0.2, 0.11), 1.0)
    for i, (rx, ry, rs) in enumerate([(-12, 8, 0.7), (-3, 9, 0.5),
                                      (9, 7, 0.6), (13, 2, 0.45),
                                      (-14, -2, 0.55), (3, 10, 0.4)]):
        sphere(f"rock{i}", (rx, ry, rs * 0.4), rs, rock_mat,
               scale=(1.0, 0.8, 0.55))
    sun("sunlight", (10, 20, 18), (math.radians(55), 0, math.radians(-30)),
        3.5, (1.0, 0.68, 0.4))
    point_light("lamp", (0.5, -4.5, 3.0), 50, (1.0, 0.7, 0.35), radius=2.0)
    camera("cam", (0, 23, 6.5), (0, -9, 2.5), lens=45)


# ---------------------------------------------------------------- gaza
def build_gaza():
    set_world((0.015, 0.025, 0.06), 1.0)
    ground = mat_principled("gnd", (0.05, 0.05, 0.07), 1.0)
    tower_mat = mat_principled("tower", (0.10, 0.11, 0.15), 0.85)
    tower_mat2 = mat_principled("tower2", (0.14, 0.13, 0.16), 0.85)
    win = mat_principled("win", (1.0, 0.8, 0.4), 0.5,
                         emission=(1.0, 0.75, 0.35), emission_strength=5.0)
    smoke = mat_principled("smoke", (0.35, 0.35, 0.38), 1.0, alpha=0.28)
    moon = mat_principled("moon", (0.9, 0.9, 0.8), 0.5,
                          emission=(0.85, 0.85, 0.75), emission_strength=3.0)

    plane("ground", (0, 0, 0), (40, 35, 1), ground)
    # v2: camera pulled back, towers closer together so the frame reads
    # as a skyline, not three slabs; windows on most floors, two columns
    towers = [(-15, -5, 2.4, 7), (-11.5, -7, 2.8, 10), (-8, -4.5, 2.2, 5),
              (-4.5, -7.5, 3.0, 12), (-1, -5, 2.6, 8), (2.5, -7, 2.4, 6),
              (6, -4.5, 2.8, 9), (9.5, -7.5, 2.6, 11), (13, -5, 2.4, 7),
              (16.5, -6, 2.2, 5)]
    for i, (x, y, w, h) in enumerate(towers):
        m = tower_mat if i % 2 == 0 else tower_mat2
        box(f"tower{i}", (x, y, h / 2), (w / 2, w / 2, h / 2), m)
        # warm windows on the camera-facing side (thin boxes, not planes)
        for wy in range(1, int(h) - 1):
            for wx in (x - w / 4, x + w / 4):
                if random.random() < 0.7:
                    box(f"w{i}_{wy}_{wx:.1f}", (wx, y + w / 2 + 0.03, wy + 0.5),
                        (0.16, 0.03, 0.2), win)
    # damaged tower at x=2.5 (the 6th tower): tilted broken top + debris
    box("damaged_top", (3.2, -7, 6.8), (1.1, 1.1, 0.9), tower_mat,
        rot=(0, 0, math.radians(28)))
    for i, (dx, dy) in enumerate([(-1.5, 1.0), (0.5, 1.6), (2.0, 0.8)]):
        box(f"debris{i}", (2.5 + dx, -7 + dy, 0.4), (0.5, 0.4, 0.4), tower_mat,
            rot=(0, 0, random.uniform(0, 1.2)))
    # smoke column over the damaged tower
    sphere("smoke1", (3.0, -7, 9.5), 2.2, smoke, scale=(1.0, 1.0, 1.6))
    sphere("smoke2", (4.0, -7.5, 12.0), 2.8, smoke, scale=(1.2, 1.0, 1.4))
    sphere("smoke3", (2.0, -6.5, 14.5), 2.0, smoke, scale=(1.0, 1.0, 1.2))
    sphere("moon", (-17, -28, 14), 1.6, moon)
    # searchlight beam: spot + translucent cone
    spot_light("search", (-8, 2, 0.5), (math.radians(35), 0, math.radians(20)),
               800, (0.9, 0.95, 1.0), angle=0.18)
    beam = mat_principled("beam", (0.8, 0.85, 1.0), 1.0, alpha=0.07)
    cone("beamcone", (-6.5, -2, 8), 3.5, 16, beam, vertices=16)
    bpy.context.active_object.rotation_euler = (math.radians(145), 0,
                                                math.radians(15))
    point_light("cityglow", (0, -4, 6), 40, (1.0, 0.8, 0.5), radius=3.0)
    camera("cam", (0, 20, 4.5), (0, -7, 5.0), lens=36)


# ---------------------------------------------------------------- tunnel
def build_tunnel():
    set_world((0.005, 0.005, 0.005), 1.0)
    wall = mat_principled("wall", (0.16, 0.15, 0.14), 0.95)
    road_mat = mat_principled("road", (0.05, 0.05, 0.05), 0.95)
    line_mat = mat_principled("line", (0.8, 0.8, 0.75), 0.8)
    fire = mat_principled("fire", (0.9, 0.3, 0.03), 0.5,
                          emission=(1.0, 0.32, 0.04), emission_strength=4.0)
    lamp = mat_principled("lamp", (1.0, 0.9, 0.6), 0.5,
                          emission=(1.0, 0.9, 0.6), emission_strength=4.0)
    smoke = mat_principled("smoke", (0.25, 0.22, 0.2), 1.0, alpha=0.35)
    bus_mat = mat_principled("bus", (0.12, 0.18, 0.28), 0.5, 0.4)
    head = mat_principled("head", (1.0, 0.95, 0.7), 0.5,
                          emission=(1.0, 0.95, 0.7), emission_strength=6.0)

    # tunnel tube: open cylinder along Y, radius 6, length 34
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=6.0, depth=34,
                                        location=(0, -6, 6),
                                        rotation=(math.radians(90), 0, 0),
                                        end_fill_type="NOTHING")
    tube = bpy.context.active_object
    tube.name = "tube"
    tube.data.materials.append(wall)
    # rib rings along the tunnel give depth cues
    rib_mat = mat_principled("rib", (0.22, 0.21, 0.2), 0.9)
    for i, y in enumerate((-2, -6, -10, -14)):
        bpy.ops.mesh.primitive_torus_add(major_radius=5.9, minor_radius=0.18,
                                         major_segments=24, minor_segments=8,
                                         location=(0, y, 6),
                                         rotation=(math.radians(90), 0, 0))
        rib = bpy.context.active_object
        rib.name = f"rib{i}"
        rib.data.materials.append(rib_mat)
    # road
    plane("road", (0, -6, 0.02), (4.0, 17, 1), road_mat)
    # dashed centre line
    for i, y in enumerate(range(-18, 10, 4)):
        box(f"dash{i}", (0, y, 0.05), (0.08, 0.8, 0.01), line_mat)
    # ceiling lights, bigger and brighter
    for i, y in enumerate(range(-16, 8, 6)):
        box(f"ceil{i}", (0, y, 11.0), (0.8, 0.3, 0.1), lamp)
    # fire at the far end, behind the bus lane (x=2): flattened low
    # flames at road level, so the bus partly occludes them and only
    # glow + a low flame sliver show, not a disc in the sky
    fb = sphere("fireball", (2.0, -15, 0.7), 1.1, fire)
    fb.scale = (1.5, 1.0, 0.45)
    fb2 = sphere("fire2", (2.9, -14, 0.6), 0.7, fire)
    fb2.scale = (1.4, 1.0, 0.4)
    fb3 = sphere("fire3", (1.2, -16, 0.9), 0.6, fire)
    fb3.scale = (1.3, 1.0, 0.4)
    point_light("firelight", (0, -13, 2.5), 600, (1.0, 0.45, 0.1), radius=2.0)
    point_light("firelight2", (0, -9, 3.0), 150, (1.0, 0.55, 0.15), radius=2.0)
    # smoke above the fire, drifting toward camera
    sphere("smoke1", (0, -12, 5.5), 2.2, smoke, scale=(1.4, 1.0, 0.7))
    sphere("smoke2", (1.0, -9, 6.5), 2.8, smoke, scale=(1.5, 1.0, 0.7))
    sphere("smoke3", (-1.0, -6, 7.0), 2.2, smoke, scale=(1.3, 1.0, 0.6))
    # bus silhouette in the right lane, smaller and further away so the
    # fire stays visible past it; windows face the camera (+X side)
    box("bus", (2.5, -9, 1.1), (0.9, 2.0, 1.0), bus_mat)
    box("bus_top", (2.5, -9, 2.1), (0.85, 1.9, 0.1), bus_mat)
    for wx in (-1.0, -0.35, 0.35, 1.0):
        box(f"buswin{wx}", (3.42, -9 + wx, 1.45), (0.03, 0.3, 0.25), lamp)
    # rear windows on the camera-facing end of the bus
    for wx in (2.1, 2.9):
        box(f"busrear{wx}", (wx, -6.97, 1.5), (0.35, 0.03, 0.3), lamp)
    # headlights on the camera-facing end of the bus + beam
    sphere("hl1", (2.0, -6.9, 0.6), 0.14, head)
    sphere("hl2", (3.0, -6.9, 0.6), 0.14, head)
    spot_light("headbeam", (2.5, -6.7, 0.9), (math.radians(85), 0, 0),
               300, (1.0, 0.95, 0.75), angle=0.35)
    point_light("ambient", (0, 5, 5), 90, (0.6, 0.6, 0.65), radius=3.0)
    camera("cam", (0, 10, 3.0), (0, -14, 1.5), lens=40)


def main():
    args = parse_args()
    clear_scene()
    sizes = {"hero": (832, 600), "gaza": (952, 128), "tunnel": (952, 128)}
    builders = {"hero": build_hero, "gaza": build_gaza, "tunnel": build_tunnel}
    w, h = sizes[args.scene]
    builders[args.scene]()
    setup_render(w, h, args.samples, args.out)
    bpy.ops.render.render(write_still=True)
    print(f"RENDERED {args.scene} -> {args.out} {w}x{h} samples={args.samples}")


if __name__ == "__main__":
    main()
