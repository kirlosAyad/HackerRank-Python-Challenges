# Find Angle MBC
import math

AB = int(input().strip())
BC = int(input().strip())

angle = math.degrees(math.atan(AB / BC))
print(str(round(angle)) + chr(176))
