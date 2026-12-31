"""CC0 material import for both the portable campus and the OpenGL game.

All images live inside the Blender file. Do not store an absolute filename,
even temporarily, in the packed-file records.
"""
from pathlib import Path
import hashlib
import json

import bpy
import numpy as np

TILES = ('asphalt_07', 'concrete_floor_worn_001', 'granite_tile_03',
         'granite_tile_04', 'grass_ground')
SCALE = (3.4, 3.8, 2.4, 4.5, 3.15)
LAYER = {5: 0, 4: 1, 27: 1, 23: 1, 11: 1, 9: 1, 7: 1,
         28: 2, 8: 3, 3: 4, 30: 0, 31: 4, 35: 1, 36: 1, 38: 1}
FIR = 'fir_tree_01_twig_'
FIR_UV = (.294, .213, .643, .599)


def filenames():
    for tile in TILES:
        for key in ('diff', 'nor_gl', 'rough'):
            yield f'{tile}_{key}_1k.jpg'
    for key in ('diff', 'alpha'):
        yield f'{FIR}{key}_1k.png'


def load_surfaces(source):
    hashes = json.loads((source/'sha256.json').read_text(encoding='utf-8'))
    assert set(hashes) == set(filenames())
    for name in filenames():
        payload = (source/name).read_bytes()
        if hashlib.sha256(payload).hexdigest() != hashes[name]:
            raise ValueError('Check material source: ' + name)
        image = bpy.data.images.new(name, 1, 1, alpha=False)
        image.source = 'FILE'
        image.filepath = '//surfaces/' + name
        image.pack(data=payload, data_len=len(payload))
        image.colorspace_settings.name = 'sRGB' if '_diff_' in name else 'Non-Color'
        assert tuple(image.size) == (1024, 1024)


def surface_nodes(material, bs, kind, rgb):
    nodes, links = material.node_tree.nodes, material.node_tree.links

    def texture(name, y, coords=None):
        node = nodes.new('ShaderNodeTexImage')
        node.image = bpy.data.images[name]
        node.location = (-1660, y)
        if coords is not None:
            node.projection = 'BOX'
            node.projection_blend = .09
            links.new(coords, node.inputs['Vector'])
        return node.outputs['Color']

    if kind == 26:
        links.new(texture(FIR+'diff_1k.png', 240), bs.inputs['Base Color'])
        links.new(texture(FIR+'alpha_1k.png', -80), bs.inputs['Alpha'])
        bs.inputs['Roughness'].default_value = .69
        return
    if kind not in LAYER:
        return
    layer = LAYER[kind]
    tile = TILES[layer]
    texco = nodes.new('ShaderNodeTexCoord')
    texco.location = (-2240, 630)
    scale = nodes.new('ShaderNodeVectorMath')
    scale.operation = 'SCALE'
    scale.inputs['Scale'].default_value = 1./SCALE[layer]
    scale.location = (-1980, 630)
    links.new(texco.outputs['Object'], scale.inputs[0])
    coords = scale.outputs[0]
    albedo = texture(tile+'_diff_1k.jpg', 920, coords)
    normal = texture(tile+'_nor_gl_1k.jpg', 580, coords)
    rough = texture(tile+'_rough_1k.jpg', 240, coords)
    # Retain the masonry joints and the local colour of the stone. Normalise
    # out the source aggregate's average exposure before applying the relief.
    gray = nodes.new('ShaderNodeRGBToBW')
    gray.location = (-1290, 920)
    links.new(albedo, gray.inputs[0])
    gain = nodes.new('ShaderNodeMath')
    gain.operation = 'MULTIPLY'
    gain.location = (-1040, 920)
    gain.inputs[1].default_value = (14.2, 10.9, 9.25, 7.67, 9.6)[layer]
    links.new(gray.outputs[0], gain.inputs[0])
    combine = nodes.new('ShaderNodeMixRGB')
    combine.location = (-660, 920)
    combine.blend_type = 'MULTIPLY'
    combine.inputs[0].default_value = .31 if kind not in (9, 11, 7) else .17
    base = bs.inputs['Base Color']
    if base.is_linked:
        links.new(base.links[0].from_socket, combine.inputs[1])
    else:
        combine.inputs[1].default_value = rgb + (1.,)
    links.new(gain.outputs[0], combine.inputs[2])
    links.new(combine.outputs[0], base)
    # Box mapping has no common UV tangent. Use the height component of the
    # albedo plus signed normal-map variation as a small world-space bump.
    relief = nodes.new('ShaderNodeMixRGB')
    relief.location = (-1020, 580)
    relief.inputs[0].default_value = .29
    links.new(gray.outputs[0], relief.inputs[1])
    links.new(normal, relief.inputs[2])
    bump = nodes.new('ShaderNodeBump')
    bump.location = (-650, 580)
    bump.inputs['Distance'].default_value = .022 if kind == 3 else .006
    bump.inputs['Strength'].default_value = .43
    links.new(relief.outputs[0], bump.inputs['Height'])
    links.new(bump.outputs[0], bs.inputs['Normal'])
    links.new(rough, bs.inputs['Roughness'])


def export_surfaces(destination):
    def sample(name):
        im = bpy.data.images[name]
        if not im.packed_file or tuple(im.size) != (1024, 1024):
            raise ValueError('Expected an embedded 1K texture: ' + name)
        data = np.empty(1024*1024*4, np.float32)
        im.pixels.foreach_get(data)
        rgb = data.reshape(-1, 4)[:, :3]
        # Byte-backed images already expose the encoded bytes divided by 255.
        # Only the float-backed colour images contain linear RGB here.
        if im.is_float and im.colorspace_settings.name == 'sRGB':
            rgb = np.where(rgb <= .0031308, rgb*12.92, 1.055*rgb**(1/2.4)-.055)
        return rgb

    def write(data):
        assert np.isfinite(data).all()
        stream.write(np.clip(np.rint(data*255.), 0, 255).astype(np.uint8).tobytes())

    # Store normalized albedo, tangent normal XY and roughness in RGBA.
    with destination.open('wb') as stream:
        for tile in TILES:
            diffuse = sample(tile+'_diff_1k.jpg')
            gray = diffuse @ np.array([.2126, .7152, .0722], dtype=np.float32)
            normal = sample(tile+'_nor_gl_1k.jpg')
            rough = sample(tile+'_rough_1k.jpg')
            write(np.column_stack((gray/(2.*gray.mean()), normal[:, :2], rough[:, 0])))
        write(np.column_stack((sample(FIR+'diff_1k.png'), sample(FIR+'alpha_1k.png')[:, 0])))
    print('Surface atlas:', len(TILES)+1, 'layers', destination.stat().st_size, 'bytes')
