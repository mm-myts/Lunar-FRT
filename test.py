from skyfield.api import load
import numpy as np
import pyvista as pv
from pyvista import examples

ts = load.timescale()

earth_radius = 6378 # km
moon_radius = 1737.1 # km

planets = load('de421.bsp')
earth = planets['earth']
moon = planets['moon']

moon_pos =[]

for i in range(1,32):
        t = ts.utc(2026, 8, i, 0, 0)
        astrometric = (moon - earth).at(t)
        moon_pos = moon_pos + [list(astrometric.xyz.km)]

        t = ts.utc(2026, 8, i, 6, 0)
        astrometric = (moon - earth).at(t)
        moon_pos = moon_pos + [list(astrometric.xyz.km)]

        t = ts.utc(2026, 8, i, 12, 0)
        astrometric = (moon - earth).at(t)
        moon_pos = moon_pos + [list(astrometric.xyz.km)]

        t = ts.utc(2026, 8, i, 18, 0)
        astrometric = (moon - earth).at(t)
        moon_pos = moon_pos + [list(astrometric.xyz.km)]


pl = pv.Plotter()

image_path = examples.planets.download_stars_sky_background(load=False)
pl.add_background_image(image_path)

moon_texture = examples.planets.download_moon_surface(texture=True)
earth_texture = examples.load_globe_texture()

earth = pv.Sphere(radius=earth_radius)
moon = pv.Sphere(radius=moon_radius)

Earth = pl.add_mesh(earth, color='blue')
Moon = pl.add_mesh(moon, color='red')

Earth.position = [0, 0, 0]


# MOON ANIMATION

def update(step):
        Moon.position = moon_pos[step%62]

print(len(moon_pos))
pl.add_timer_event(max_steps=2000, duration=300, callback=update)

pl.show_grid(color='white')
pl.show()   