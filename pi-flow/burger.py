from phi.flow import *
import matplotlib.pyplot as plt

values = math.random_uniform(spatial(x=50, y=10))
bounds = Box['x,y', 0:1, 0:1]
grid = CenteredGrid(values, extrapolation.BOUNDARY, bounds)

vis.plot(grid)
plt.show()