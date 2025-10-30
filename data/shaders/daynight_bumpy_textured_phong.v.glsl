/**
 * data/shaders/daynight_bumpy_textured_phong.v.glsl
 */

varying vec3 t, b, l, v, e, n;

void main() {
	// compute normal, view space position
	n = normalize(gl_NormalMatrix * gl_Normal);
	v = vec3(gl_ModelViewMatrix * gl_Vertex);
	t = normalize(gl_NormalMatrix * (gl_Color.rgb - 0.5));
	b = normalize(cross(n, t));

	// compute tangent space vectors
	mat3 tbn = mat3(t, b, n);
	l = normalize(vec3(gl_LightSource[0].position.xyz - v)) * tbn;
	e = normalize(-v) * tbn;

	// set position and texture coordinates
	gl_Position = ftransform();
	gl_TexCoord[0] = gl_TextureMatrix[0] * gl_MultiTexCoord0;
}
