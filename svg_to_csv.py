from scanning.svgconversioncode import get_path_of_robot
from os import listdir

flipped = ["snowman_1.svg"]

files = listdir('./scanning/svgs/')
for file in files:
    points = get_path_of_robot(file, flip=(file in flipped))
    with open(f'./scanning/csvs/{file[:-4]}.csv', 'w') as f:
        f.write('x,y,marker\n')
        for point in points:
            f.write(f'{point[0]},{point[1]},{point[2]}\n')