import json
import math

with open("Milestone1_input.json", "r") as file:
    data = json.load(file)

output = []


def get_hex_center(x0,y0,w,h,a):
    if w <= 0 or h <= 0:
        return []

    centers = []
    hex_h = a*math.sqrt(3)
    c = math.floor((x0-a)/(1.5*a))
    r_unshifted = math.ceil((x0+w+a)/(1.5*a))

    for col in range(c, r_unshifted+1):
        cx = col*(1.5*a)
        if cx+a<=x0 or cx-a>=x0 + w:
            continue

        if (col % 2 != 0):
            r_shifted = (hex_h/2) 
        else:
            r_shifted = 0.0

        row_start = math.floor((y0-hex_h/2-r_shifted)/hex_h)
        row_end = math.ceil((y0+h+hex_h/2-r_shifted)/hex_h)

        for row in range(row_start,row_end+1):
            cy = row*hex_h+r_shifted
            if cy+hex_h/2 <= y0 or cy-hex_h/2 >= y0 + h:
                continue
            centers.append([cx, cy])

    return centers


k = 0
for d in data:
    print("Dataset", k)
    output_tc = []
    side = d["side"]
    care_areas = d["care_areas"]

    for i in care_areas:
        x,y,w,h = i[0],i[1],i[2],i[3]
        centers = get_hex_center(x,y,w,h,side)
        for c in centers:
            if c not in output_tc:
                output_tc.append(c)

    output_tc.sort()
    output.append(output_tc)
    print(output_tc)
    print("Total hexagons:", len(output_tc))
    k += 1


print(output)
with open("output.json", "w") as file:
    json.dump(output, file)
