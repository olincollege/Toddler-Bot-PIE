# Source - https://stackoverflow.com/a/69314205
# Posted by Gulbu, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-03, License - CC BY-SA 4.0
import pygame
import math

from svg.path import parse_path, Move
from xml.dom import minidom

from pathlib import Path
BOARD_WIDTH = 179.8
BOARD_HEIGHT = 114.5

def get_point_at(path, distance, scale, offset):
    pos = path.point(distance)
    pos += offset
    pos *= scale
    return pos.real, pos.imag


def points_from_path(path, spacing, scale, offset):
    length_cm = path.length()*scale
    step = max(2, math.ceil(length_cm / spacing) + 1)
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
    x, y, width, height = map(float, svg.getAttribute("viewBox").split())
    return min(BOARD_WIDTH / width, BOARD_HEIGHT / height)

def points_from_doc(doc, spacing=0.6, offset=(0, 0)):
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


string = Path(r"C:/Users/maria/Downloads/add-circle-svgrepo-com.svg").read_text(encoding="utf-8")

doc = minidom.parseString(string)
points = points_from_doc(doc, spacing=0.6, offset=(0, 0))
doc.unlink()

#def order_of_points(points):
    #pass


def main():
    pixels_per_cm = 4
    screen = pygame.display.set_mode([int(BOARD_WIDTH * pixels_per_cm),int(BOARD_HEIGHT * pixels_per_cm)])
    
    screen.fill((255, 255, 255))

    doc = minidom.parseString(string)
    strokes = points_from_doc(doc, spacing=0.6, offset=(0, 0))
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


pygame.init()
main()
pygame.quit()
