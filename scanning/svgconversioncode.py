# Source - https://stackoverflow.com/a/69314205
# Posted by Gulbu, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-03, License - CC BY-SA 4.0
from pydoc import doc

#import pygame
import math

from svg.path import parse_path, Move
from xml.dom import minidom

from pathlib import Path
UPPER_LIMIT = 400
OUTER_LIMIT = 300
BOARD_WIDTH = 1730
BOARD_HEIGHT = 900 - UPPER_LIMIT


def get_path_of_robot(filename, flip=False):
    path = Path(r"./scanning/svgs") / filename
    string = path.read_text(encoding="utf-8")
    
    doc = minidom.parseString(string)
    strokes = points_from_doc(doc, spacing=100, offset=(0, 0))
    doc.unlink()

    x_range = (strokes[0][0][0], strokes[0][0][0])
    y_range = (strokes[0][0][1], strokes[0][0][1])

    for stroke in strokes:
        for (x, y) in stroke:
            x_range = (min(x_range[0], x), max(x_range[1], x))
            y_range = (min(y_range[0], y), max(y_range[1], y))
    width = x_range[1] - x_range[0]
    height = y_range[1] - y_range[0]
    scale = min((BOARD_WIDTH - 2*OUTER_LIMIT) / width, BOARD_HEIGHT / height)

    x_offset = (BOARD_WIDTH - width*scale)/2
    new_strokes = []

    if flip:
        for i, stroke in enumerate(strokes):
            marker = (i % 5) + 1
            new_stroke = []

            for j, (x, y) in enumerate(stroke):
                next_x = x*scale + x_offset
                next_y = (y - y_range[1])*scale - UPPER_LIMIT
                if j > 0 and (next_x - new_stroke[len(new_stroke)-1][0])**2 + (next_y - new_stroke[len(new_stroke)-1][1])**2 < 500:
                    continue
                if j == 0:
                    new_stroke.append((next_x, next_y, 0))

                else:
                    new_stroke.append((next_x, next_y, marker))

            new_strokes += new_stroke
    else:
        for i, stroke in enumerate(strokes):
                marker = (i % 5) + 1
                new_stroke = []

                for j, (x, y) in enumerate(stroke):
                    next_x = x*scale + x_offset
                    next_y = -(y - y_range[0])*scale - UPPER_LIMIT
                    if j > 0 and (next_x - new_stroke[len(new_stroke)-1][0])**2 + (next_y - new_stroke[len(new_stroke)-1][1])**2 < 500:
                        continue
                    if j == 0:
                        new_stroke.append((next_x, next_y, 0))

                    else:
                        new_stroke.append((next_x, next_y, marker))

                new_strokes += new_stroke
            
    return new_strokes



def get_point_at(path, distance, scale, offset):
    pos = path.point(distance)
    pos += offset
    pos *= scale
    return pos.real, pos.imag


def points_from_path(path, spacing, scale, offset):
    length_mm = path.length()*scale
    step = max(2, math.ceil(length_mm / spacing) + 1)
    last_step = step - 1

    for distance in range(step):
        yield get_point_at(path, distance / last_step, scale, offset)
    
    #step = max(2, int(path.length() * density))
    #int(path.length() * density)
    #last_step = step - 1

   # if last_step == 0:
        #yield get_point_at(path, 0, scale, offset)
        #return

    #for distance in range(step):
        #yield get_point_at(path, distance / last_step, scale, offset)

def get_scale(doc):
    svg = doc.documentElement
    _, _, width, height = map(float, svg.getAttribute("viewBox").split())
    scale = min((BOARD_WIDTH - 2*OUTER_LIMIT) / width, BOARD_HEIGHT / height)
    return scale

def points_from_doc(doc, spacing=100, offset=(0, 0)):
    scale = get_scale(doc)
    offset = offset[0] + offset[1] * 1j
    strokes = []
    for element in doc.getElementsByTagName("path"):
        current_stroke = []
        for segment in parse_path(element.getAttribute("d")):
            if isinstance(segment, Move):
            # save the previous stroke and start a new one
                if current_stroke:
                    strokes.append(current_stroke)
                    current_stroke = []
            else:
                # these points continue the current stroke
                current_stroke.extend(points_from_path(segment, spacing, scale, offset))
        if current_stroke:
            strokes.append(current_stroke)
    return strokes


if __name__ == "__main__":
    print("hi")
    test_strokes = get_path_of_robot("add-circle-svgrepo-com.svg")
    print(test_strokes[0])

#doc = minidom.parseString(string)
#points = points_from_doc(doc, spacing=0.6, offset=(0, 0))
#doc.unlink()

#def order_of_points(points):
    #pass

'''
def main():
    pixels_per_cm = 4
    screen = pygame.display.set_mode([int(BOARD_WIDTH * pixels_per_cm), int(BOARD_HEIGHT * pixels_per_cm)])
    
    screen.fill((255, 255, 255))

    doc = minidom.parseString(string)
    strokes = points_from_doc(doc, spacing=3, offset=(0, 0))
    doc.unlink()

    for i, stroke in enumerate(strokes):
        color = pygame.Color(0, 0, 0)
        color.hsva = (360 * i / len(strokes), 100, 80, 100)
        for point in stroke:
            pygame.draw.circle(screen, color, (point[0] * pixels_per_cm, point[1] * pixels_per_cm), 1)

    pygame.display.flip()

    while 1:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
'''

#pygame.init()
#main()
#pygame.quit()
