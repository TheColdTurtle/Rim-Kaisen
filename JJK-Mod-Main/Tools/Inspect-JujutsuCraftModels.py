"""Extract bound item references and cube faces for art inspection; never run jar code."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / 'QA' / 'ModelAccuracy20261128'
NAMES = ['dragon_bone', 'inverted_spear_of_heaven', 'supreme_martial_solution',
         'mei_mei_axe', 'knife', 'hammer', 'split_soul_katana', 'fester_life_blade',
         'sword_black', 'sword_of_extermination', 'hiten', 'playful_cloud',
         'wepon_nanami', 'weapon_kashimo', 'g_staff', 'gavel_big', 'sword_option_']
FACES = {'north': [1, 0, 2, 3], 'south': [4, 5, 7, 6],
         'west': [0, 4, 6, 2], 'east': [5, 1, 3, 7],
         'up': [2, 6, 7, 3], 'down': [0, 1, 5, 4]}


def rotate(p, rotation):
    if not rotation:
        return p
    origin = rotation.get('origin', [0, 0, 0])
    p = [p[i] - origin[i] for i in range(3)]
    a = math.radians(rotation.get('angle', 0))
    c, s = math.cos(a), math.sin(a)
    u, v = {'x': (1, 2), 'y': (2, 0), 'z': (0, 1)}[rotation['axis']]
    p[u], p[v] = p[u] * c - p[v] * s, p[u] * s + p[v] * c
    return [p[i] + origin[i] for i in range(3)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('jar', type=Path)
    args = parser.parse_args()
    out = QA / 'models-v51'
    out.mkdir(parents=True, exist_ok=True)
    records = []
    with zipfile.ZipFile(args.jar) as z:
        all_items = [n for n in z.namelist() if '/models/item/' in n and n.endswith('.json')]
        (QA / 'jar-item-inventory.txt').write_text('\n'.join(all_items), encoding='utf-8')
        for name in NAMES:
            item_path = f'assets/jujutsucraft/models/item/{name}.json'
            if item_path not in z.namelist():
                # Some tools have a differently named item definition.
                candidates = []
                for candidate in all_items:
                    try:
                        d = json.loads(z.read(candidate))
                        if d.get('parent') == f'jujutsucraft:custom/{name}':
                            candidates.append(candidate)
                    except (ValueError, KeyError):
                        pass
                if not candidates:
                    continue
                item_path = candidates[0]
            item = json.loads(z.read(item_path))
            parent = item.get('parent', '')
            if not parent.startswith('jujutsucraft:'):
                continue
            model_path = 'assets/' + parent.replace(':', '/models/') + '.json'
            if model_path not in z.namelist():
                continue
            model = json.loads(z.read(model_path))
            (out / (name + '.json')).write_bytes(z.read(model_path))
            (out / (name + '-item.json')).write_bytes(z.read(item_path))
            textures = {}
            for key, value in item.get('textures', {}).items():
                path = 'assets/' + value.replace(':', '/textures/') + '.png'
                if path in z.namelist():
                    destination = out / (value.replace(':', '_').replace('/', '_') + '.png')
                    destination.write_bytes(z.read(path))
                    textures[key] = str(destination)
            faces = []
            for element in model.get('elements', []):
                a, b = element['from'], element['to']
                points = [[a[0], a[1], a[2]], [b[0], a[1], a[2]],
                          [a[0], b[1], a[2]], [b[0], b[1], a[2]],
                          [a[0], a[1], b[2]], [b[0], a[1], b[2]],
                          [a[0], b[1], b[2]], [b[0], b[1], b[2]]]
                points = [rotate(p, element.get('rotation')) for p in points]
                for side, face in element.get('faces', {}).items():
                    key = face.get('texture', '').lstrip('#')
                    if key in textures:
                        faces.append({'points': [points[i] for i in FACES[side]],
                                      'texture': textures[key], 'uv': face.get('uv', [0, 0, 16, 16])})
            records.append({'name': name, 'item': item_path, 'model': model_path,
                            'elements': len(model.get('elements', [])), 'textures': textures,
                            'display': model.get('display', {}), 'faces': faces})
            print(name, len(model.get('elements', [])), 'elements')
    (QA / 'model-index-v51.json').write_text(json.dumps(records), encoding='utf-8')
    (QA / 'jar-source.json').write_text(json.dumps({
        'path': str(args.jar), 'size': args.jar.stat().st_size,
        'sha256': hashlib.sha256(args.jar.read_bytes()).hexdigest()}, indent=2), encoding='utf-8')
    print('Extracted', len(records), 'bound reference models; no jar code executed.')


if __name__ == '__main__':
    main()
