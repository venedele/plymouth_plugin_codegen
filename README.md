# plymouth_pluginscript_codegen goal

The aim for this repo is the development of a simple python script, that can be used to convert plymouth script plugin themes into plymouth splash C plugins. The algorithm will work by structurally parsing the script, translating mismatched syntax into C code, as well as attempt to detect statically defined variables in the script, so they can be translated to C variables, instead of always utilizing the hash-map approach taken in the script plymouth plugin.

Generated code will be combined with the [`template-plugins`](https://github.com/venedele/template-flares), which will provide the sprite system required to draw the generated code.
