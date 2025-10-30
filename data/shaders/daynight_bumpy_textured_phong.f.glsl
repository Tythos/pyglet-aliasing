/**
 * data/shaders/daynight_bumpy_textured_phong.f.glsl
 */

varying vec3 t, b, l, v, e, n;
uniform int isBumpy;
uniform sampler2D tex[3];

void main() {
	// compute noormal w/ bump, texture coordinates
	vec3 bumpyNorm = normalize(texture2D(tex[1], gl_TexCoord[0].st).rgb - 0.5);
	vec3 N = isBumpy == 0 ? vec3(0.,0.,1.) : bumpyNorm;
	vec3 r = normalize(reflect(-l, N));
	vec4 texture = vec4(texture2D(tex[0], gl_TexCoord[0].st).rgb, 1.0);

	// compute lighting components
	float lambert = max(dot(N, l), 0.0);
	vec4 ambient = gl_LightSource[0].ambient;
	vec4 diffuse = gl_LightSource[0].diffuse * lambert;
	vec4 specular = gl_LightSource[0].specular * pow(max(dot(r, e), 0.0), gl_FrontMaterial.shininess);

	// blend and output
	vec4 daytime = (ambient + diffuse + specular) * texture;
	vec4 nighttime = vec4(texture2D(tex[2], gl_TexCoord[0].st).rgb, 1.0);
	if (lambert < 0.1) {
		gl_FragColor = mix(nighttime, daytime, (diffuse + 0.1) * 5.0);
	} else {
		gl_FragColor = daytime;
	}
}