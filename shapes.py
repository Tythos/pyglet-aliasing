"""
Basic shapes for scene rendering, extended from base object (Thing) class
"""

from pyglet import gl
from math import pi, sin, cos, sqrt
from scene import Thing
from linal import frange, Vec3

class Sphere(Thing):
	"""
	Sphere class; defines the properties of a sphere
	"""

	def __init__(self, r, slices):
		"""
		Initialize the sphere
		"""
		super(Sphere, self).__init__()
		self.vertices = []
		self.normals = []
		self.textureuvw = []
		self.tangents = []
		self.indices = []
		tht_rad = frange(0., 2 * pi / (slices - 1.), 2 * pi)
		phi_rad = frange(-0.5 * pi, pi / (slices - 1.), 0.5 * pi)
		for t in tht_rad:
			for p in phi_rad:
				self.vertices.extend([
					r * cos(t) * cos(p),
					r * sin(t) * cos(p),
					r * sin(p)])
				self.normals.extend([
					cos(t) * cos(p),
					sin(t) * cos(p),
					sin(p)])
				self.textureuvw.extend([
					t / (2 * pi),
					(p + pi / 2) / pi,
					0.])
				self.tangents.extend([
					int(round(255 * (0.5 - 0.5 * sin(p)))),
					int(round(255 * (0.5 - 0.5 * 0))),
					int(round(255 * (0.5 - 0.5 * -cos(t) * cos(p))))])
			for i in range(slices - 1):
				for j in range(slices - 1):
					p = i * slices + j
					self.indices.extend([p, p + slices, p + slices + 1])
					self.indices.extend([p, p + slices + 1, p + 1])
			# Create persistent ctypes arrays to avoid pointer lifetime issues during rendering
			self._v = (gl.GLfloat * len(self.vertices))(*self.vertices)
			self._n = (gl.GLfloat * len(self.normals))(*self.normals)
			self._uv = (gl.GLfloat * len(self.textureuvw))(*self.textureuvw)
			self._tan = (gl.GLubyte * len(self.tangents))(*self.tangents)
			self._idx = (gl.GLuint * len(self.indices))(*self.indices)
			self._idx_count = len(self.indices)

	def delete(self):
		"""
		Delete the sphere
		"""
		pass

	def render(self):
		"""
		Render the sphere

		Draw using immediate mode for compatibility
		"""
		gl.glEnableClientState(gl.GL_VERTEX_ARRAY)
		gl.glEnableClientState(gl.GL_NORMAL_ARRAY)
		gl.glEnableClientState(gl.GL_TEXTURE_COORD_ARRAY)
		gl.glEnableClientState(gl.GL_COLOR_ARRAY)
		gl.glVertexPointer(3, gl.GL_FLOAT, 0, self._v)
		gl.glNormalPointer(gl.GL_FLOAT, 0, self._n)
		gl.glTexCoordPointer(3, gl.GL_FLOAT, 0, self._uv)
		gl.glColorPointer(3, gl.GL_UNSIGNED_BYTE, 0, self._tan)
		gl.glDrawElements(gl.GL_TRIANGLES, self._idx_count, gl.GL_UNSIGNED_INT, self._idx)
		gl.glDisableClientState(gl.GL_COLOR_ARRAY)
		gl.glDisableClientState(gl.GL_TEXTURE_COORD_ARRAY)
		gl.glDisableClientState(gl.GL_NORMAL_ARRAY)
		gl.glDisableClientState(gl.GL_VERTEX_ARRAY)
