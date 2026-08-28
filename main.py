from skyfield.api import load
import numpy as np
import plotly.graph_objects as go

ts = load.timescale()
t = ts.now()

planets = load('de421.bsp')
earth = planets['earth']
moon = planets['moon']

astrometric = (moon - earth).at(t)
moon_pos = astrometric.xyz.km  

print("Moon relative to Earth (AU):", moon_pos)

def make_sphere(radius, center, res_u=100, res_v=50):
        u = np.linspace(0, 2 * np.pi, res_u)
        v = np.linspace(0, np.pi, res_v)
        x = center[0] + radius * np.outer(np.cos(u), np.sin(v))
        y = center[1] + radius * np.outer(np.sin(u), np.sin(v))
        z = center[2] + radius * np.outer(np.ones(np.size(u)), np.cos(v))
        return x, y, z

earth_radius = 6378 # km
moon_radius = 1737.1 # km

xE, yE, zE = make_sphere(earth_radius, (0, 0, 0))
xM, yM, zM = make_sphere(moon_radius, moon_pos)

xL = [0, moon_pos[0]/2, moon_pos[0]]
yL = [0, moon_pos[1]/2, moon_pos[1]]
zL = [0, moon_pos[2]/2, moon_pos[2]]

fig = go.Figure(data=[
        go.Surface(x=xE, y=yE, z=zE, colorscale='Blues', showscale=False, name='Earth'),
        go.Surface(x=xM, y=yM, z=zM, colorscale='Greys', showscale=False, name='Moon'),
        go.Scatter3d(x=xL, y=yL, z=zL, mode='lines+text', line=dict(width=5, color='green'), text=['', f'{round(astrometric.distance().km, 1)}km', ''], textfont=dict(color="white"))
])


fig.update_layout(
        scene=dict(
                xaxis=dict(title='X Unit (km)', backgroundcolor='#242424', gridcolor="#6B6B6B"),
                yaxis=dict(title='Y Unit (km)', backgroundcolor='#242424', gridcolor="#6B6B6B"),
                zaxis=dict(title='Z Unit (km)', backgroundcolor='#242424', gridcolor="#6B6B6B"),
                bgcolor='#242424'
        )
)

import plotly.graph_objects as go


fig.update_layout(scene_aspectmode='data', title='Earth-Moon system')
fig.show()