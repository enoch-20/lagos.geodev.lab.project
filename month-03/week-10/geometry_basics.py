"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from shapely.geometry import Point, Polygon
p=Point(3.42,6.45); print(p, p.x, p.y)
print(Polygon([(3.4,6.4),(3.5,6.4),(3.5,6.5),(3.4,6.5)]).area)
