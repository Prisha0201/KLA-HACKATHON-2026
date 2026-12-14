import json
import math

with open("Milestone2_input.json", "r") as file:
    data = json.load(file)

def hex_in_rect(cx, cy, a, x0, y0, w, h, eps=1e-9):
    rect_verts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
    hex_verts = [
        (cx + a * math.cos(i * math.pi / 3), cy + a * math.sin(i * math.pi / 3))
        for i in range(6)
    ]
    axes = [
        (1.0, 0.0),
        (0.0, 1.0),
        (math.sqrt(3) / 2, 0.5),
        (-math.sqrt(3) / 2, 0.5),
    ]
    for ax, ay in axes:
        rect_projs = [vx * ax + vy * ay for vx, vy in rect_verts]
        rect_min, rect_max = min(rect_projs), max(rect_projs)
        hex_projs = [vx * ax + vy * ay for vx, vy in hex_verts]
        hex_min, hex_max = min(hex_projs), max(hex_projs)
        if rect_max < hex_min - eps or hex_max < rect_min - eps:
            return False
    return True

def get_hex_center(x0, y0, w, h, eff_a):
    if w <= 0 or h <= 0 or eff_a <= 0:
        return []
    centers = []
    hex_h = eff_a * math.sqrt(3)
    
    col_start = math.floor((x0 - eff_a) / (1.5 * eff_a))
    col_end = math.ceil((x0 + w + eff_a) / (1.5 * eff_a))
    
    for col in range(col_start, col_end + 1):
        cx = col * (1.5 * eff_a)
        r_shifted = (hex_h / 2) if (col % 2 != 0) else 0.0
        
        row_start = math.floor((y0 - hex_h / 2 - r_shifted) / hex_h)
        row_end = math.ceil((y0 + h + hex_h / 2 - r_shifted) / hex_h)
        
        for row in range(row_start, row_end + 1):
            cy = row * hex_h + r_shifted
            if hex_in_rect(cx, cy, eff_a, x0, y0, w, h):
                centers.append((round(cx, 6), round(cy, 6)))
    return centers

output = []

for k, d in enumerate(data):
    side = d["side"]
    care_areas = d["care_areas"]
    stage_error = d.get("stage_error", 0)
    
    eff_side = side - (stage_error * math.sqrt(2))
    
    unique_centers = set()
    for i in care_areas:
        margin = stage_error
        x0 = i[0] - margin
        y0 = i[1] - margin
        w = i[2] + (2 * margin)
        h = i[3] + (2 * margin)

        centers = get_hex_center(x0, y0, w, h, eff_side)
        unique_centers.update(centers)
        
        
    output_tc = [list(c) for c in sorted(unique_centers)]
    output.append(output_tc)
    print(f"Dataset {k} | Total hexagons: {len(output_tc)}")

with open("output_milestone2.json", "w") as file:
    json.dump(output, file)
