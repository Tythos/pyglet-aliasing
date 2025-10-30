varying vec3 t, b, l, v, e, n;

void main() {
	n = normalize(gl_NormalMatrix * gl_Normal);
	v = vec3(gl_ModelViewMatrix * gl_Vertex);
	t = normalize(gl_NormalMatrix * (gl_Color.rgb - 0.5));
	b = normalize(cross(n, t));
	mat3 tbn = mat3(t, b, n);
	l = normalize(vec3(gl_LightSource[0].position.xyz - v)) * tbn;
	e = normalize(-v) * tbn;
	gl_Position = ftransform();
	gl_TexCoord[0] = gl_TextureMatrix[0] * gl_MultiTexCoord0;
}
