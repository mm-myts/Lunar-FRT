import pyvista as pv

pl = pv.Plotter()
sphere = pv.Sphere()
actor = pl.add_mesh(sphere)

def update(step):
    actor.position = [step / 100.0, step / 100.0, 0]

pl.add_timer_event(max_steps=200, duration=100, callback=update)
pl.show_grid()
pl.show()