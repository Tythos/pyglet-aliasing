"""
Pyglet/GLSL aliasing demo, evolved from pythonstuff.org
"""

from math import pi, sin, cos, sqrt
from linal import Vec3, raw
from pyglet import gl, window, image, resource, clock, text, event, app
from os import path
from shader import Shader
from shapes import Sphere
from scene import Thing, Camera, Light
import stellar

class App(window.Window):
	"""
	Application class; extends pyglet window, and defines events & update methods
	"""

	def __init__(self):
		config = gl.Config(sample_buffers=1, samples=4, depth_size=16, double_buffer=True)
		try:
			super(App, self).__init__(resizable=True, config=config, vsync=False, width=800, height=600)
		except window.NoSuchConfigException:
			super(App, self).__init__(resizable=True)
		self.isBumpy = True
		self.scene = Thing()
		self.camera = Camera()
		self.cat = stellar.Star.getCatalog('sao_vm7')
		clock.schedule(self.update)
		gl.glClearColor(0., 0., 0., 1.)
		#gl.glColor4f(1.0, 0.0, 0.0, 0.5)
		gl.glEnable(gl.GL_DEPTH_TEST)
		gl.glEnable(gl.GL_CULL_FACE)
		gl.glEnable(gl.GL_BLEND)
		gl.glBlendFunc(gl.GL_SRC_ALPHA, gl.GL_ONE_MINUS_SRC_ALPHA)
		gl.glPolygonMode(gl.GL_FRONT, gl.GL_FILL)

	def on_resize(self, width, height):
		"""
		Handle window resize events
		"""
		if height == 0:
			height = 1
		gl.glViewport(0, 0, width, height)
		gl.glMatrixMode(gl.GL_PROJECTION)
		gl.glLoadIdentity()
		gl.gluPerspective(45., width / float(height), 0.1, 1000.)
		gl.glMatrixMode(gl.GL_MODELVIEW)
		return event.EVENT_HANDLED

	def update(self, dt):
		"""
		Update the scene
		"""
		self.scene.update(dt)

	def on_draw(self):
		"""
		Draw the scene
		"""
		gl.glClear(gl.GL_COLOR_BUFFER_BIT | gl.GL_DEPTH_BUFFER_BIT)
		gl.glLoadIdentity()
		self.camera.tgt = -1 * self.camera.eye
		self.camera.eye = Vec3(0.,0.,0)
		self.camera.apply()
		stellar.Star.renderCatalog(self.cat, self.camera.zFar)
		gl.glLoadIdentity()
		self.camera.eye = -1 * self.camera.tgt
		self.camera.tgt = Vec3(0.,0.,0.)
		self.camera.apply()
		self.scene.chain()

	def on_key_press(self, symbol, modifiers):
		"""
		Handle key press events
		"""
		k = window.key
		if symbol == k.R:
			rot = Vec3(0, 0, 0)
		elif symbol == k.B:
			self.isBumpy = not self.isBumpy
			self.scene.children[0].material.parameters['isBumpy'] = int(self.isBumpy)
		elif symbol == k.ESCAPE or symbol == k.Q:
			app.exit()
			return event.EVENT_HANDLED
		elif symbol == k.A:
			self.camera.sphericalRotation(-0.1, 0.)
		elif symbol == k.S:
			self.camera.sphericalRotation(0., -0.1)
		elif symbol == k.W:
			self.camera.sphericalRotation(0., 0.1)
		elif symbol == k.D:
			self.camera.sphericalRotation(0.1, 0.)
		elif symbol == k.EQUAL:
			self.camera.zoom(0.9)
		elif symbol == k.MINUS:
			self.camera.zoom(1.1)

if __name__ == "__main__":
	a = App()
	a.camera.eye = Vec3(6., -2., 2.)
	l = Light()
	l.position = Vec3(0.,-10.,0.)
	l.material.diffuse_rgb = Vec3(0.996,1.,0.831)
	l.material.specular_rgb = Vec3(0.996,1.,0.831)
	a.scene.children.append(l)
	s = Sphere(0.5, 10)
	s.angVel = 0.5 * Vec3(0.,0.,1.)
	s.material.shininess = 8.
	s.material.addShader("data/shaders/daynight_bumpy_textured_phong.v.glsl", "data/shaders/daynight_bumpy_textured_phong.f.glsl")
	s.material.parameters['isBumpy'] = int(a.isBumpy)
	s.material.addTexture("data/textures/earth-4096x2048-bluemarble.png")
	s.material.addTexture("data/textures/earth-4096x2048-normal.png")
	s.material.addTexture("data/textures/earth-4096x2048-night.png")
	a.scene.children.append(s)
	app.run()
