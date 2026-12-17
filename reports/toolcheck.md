# Toolcheck report - 2026-12-17 10:45 UTC

Run: https://github.com/richid-stack/forge-showcase/actions/runs/50034185475

## Runner
```
4
               total        used        free      shared  buff/cache   available
Mem:              15           0          14           0           0          14
/dev/root       145G   58G   87G  40% /
Python 3.12.16
```

## Results
| Check | Outcome |
|---|---|
| Private repo read with PRIVATE_REPO_ACCESS | success |
| FFmpeg install | success |
| Python engineering tools install | success |
| Import smoke test | success |
| Blender bpy Cycles render | failure |
| FDS fire simulation | success |
| EnergyPlus simulation | success |
| apt package lookup | success |

## Log tails
### logs/apt.log
```
freecad:
  Candidate: (none)
openfoam:
  Candidate: (none)
blender:
  Candidate: 5.0.1+dfsg-1ubuntu1
```
### logs/blender.log
```
Error: Render error (No such file or directory) cannot save: 'cube.png'
Traceback (most recent call last):
RuntimeError: Error: Render error (No such file or directory) cannot save: 'cube.png'
```
### logs/energyplus.log
```
asset/run info:
EnergyPlus Completed Successfully-- 3 Warning; 0 Severe Errors; Elapsed Time=00hr 00min  0.81sec
```
### logs/fds.log
```
STOP: FDS completed successfully (CHID: room)
```
### logs/ffmpeg.log
```
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
```
### logs/pip_core.log
```
Building wheels for collected packages: odfpy
  Building wheel for odfpy (pyproject.toml): started
  Building wheel for odfpy (pyproject.toml): finished with status 'done'
  Created wheel for odfpy: filename=odfpy-1.4.1-py2.py3-none-any.whl size=160717 sha256=43441abf1c42e85c35b4f776ffaa068b1ea27bb1d73cfb3fd8495bfaef07a97b
  Stored in directory: /home/runner/.cache/pip/wheels/36/5d/63/8243a7ee78fff0f944d638fd0e66d7278888f5e2285d7346b6
Successfully built odfpy
Installing collected packages: trianglesolver, svgelements, pytz, pure-eval, ptyprocess, mpmath, lib3mf, ladybug-geometry, honeybee-standards, flatbuffers, bottle, xsdata, wrapt, webcolors, wcwidth, urllib3, tzdata, typing-extensions, traitlets, tqdm, sympy, svgwrite, smmap, six, shiboken6, shellingham, setuptools, scooby, pyyaml, pystache, pyparsing, pygments, psutil, protobuf, platformdirs, pillow, pexpect, pathvalidate, parso, packaging, orderly-set, openstudio, numpy, networkx, narwhals, mypy-extensions, mdurl, markupsafe, llvmlite, lark, ladybug-geometry-polyskel, kiwisolver, itsdangerous, isodate, idna, hf-xet, h11, geojson, genson, fsspec, fonttools, filelock, executing, elementpath, docstring-parser, defusedxml, cycler, colorcet, colorama, click, charset_normalizer, certifi, cadquery-ocp-proxy, blinker, av, attrs, asttokens, anytree, annotated-types, annotated-doc, xmlschema, werkzeug, vcs-versioning, typing-inspection, typing_inspect, typeguard, trimesh, stack_data, shapely, scipy, requests, pyvista-validation, python-dateutil, PySide6_Essentials, pyradiance, pydantic-core, prompt_toolkit, prettytable, plotly, onnxruntime, odfpy, ocpsvg, numba, matplotlib-inline, marshmallow, markdown-it-py, ladybug-core, jinja2, jedi, ipython-pygments-lexers, httpcore, gitdb, ezdxf, deprecated, deepdiff, cytriangle, ctranslate2, contourpy, cadquery-ocp-novtk, anyio, svgpathtools, setuptools-scm, rich, PySide6_Pdf, PySide6_Addons, pyroomacoustics, pydantic, pooch, piper-tts, pandas, ocp_gordon, matplotlib, ipython, ifcopenshell, httpx, GitPython, flask, dataclasses-json, wntr, vtk, typer, rich-rst, PySide6_WebEngine, PyNiteFEA, pygltflib, pydantic-openapi-helper, pandera, meshio, ifcpatch, ifcclash, bcf-client, amoeba_build, threejs-materials, pyside6, pandapower, ifctester, huggingface-hub, honeybee-schema, cyclopts, tokenizers, pyvista, jupedsim, honeybee-core, bd_materials, honeybee-energy, faster-whisper, build123d, xara, openbim, xcsi, xcae, veux, xsection, shps, opensees

Successfully installed GitPython-3.2.1 PyNiteFEA-3.3.0 PySide6_Addons-6.12.1 PySide6_Essentials-6.12.1 PySide6_Pdf-6.12.1.140 PySide6_WebEngine-6.12.1.140 amoeba_build-0.0.12 annotated-doc-0.0.7 annotated-types-0.8.0 anyio-4.16.0 anytree-2.13.0 asttokens-3.0.2 attrs-26.1.0 av-19.1.0 bcf-client-0.9.0 bd_materials-0.2.6 blinker-1.9.0 bottle-0.13.5 build123d-0.14.0 cadquery-ocp-novtk-8.0.1.1.0 cadquery-ocp-proxy-8.0.1.1.0 certifi-2026.11.20 charset_normalizer-3.5.3 click-8.3.3 colorama-0.4.6 colorcet-3.2.1 contourpy-1.4.0 ctranslate2-4.9.3 cycler-0.12.1 cyclopts-5.7.6 cytriangle-3.0.2 dataclasses-json-0.6.7 deepdiff-9.3.0 defusedxml-0.7.1 deprecated-1.2.18 docstring-parser-0.18.0 elementpath-5.1.4 executing-2.3.0 ezdxf-1.4.5 faster-whisper-1.2.1 filelock-4.6.1 flask-3.1.3 flatbuffers-26.12.11 fonttools-4.69.1 fsspec-2026.9.0 genson-1.4.0 geojson-3.3.0 gitdb-4.0.12 h11-0.16.0 hf-xet-1.8.2 honeybee-core-1.64.93 honeybee-energy-1.128.16 honeybee-schema-2.4.1 honeybee-standards-2.0.7 httpcore-1.0.9 httpx-0.29.0 huggingface-hub-1.16.1 idna-3.22 ifcclash-0.9.0 ifcopenshell-0.9.0.post1 ifcpatch-0.9.0 ifctester-0.9.0 ipython-9.19.1 ipython-pygments-lexers-1.2.0 isodate-0.7.2 itsdangerous-2.2.0 jedi-0.20.2 jinja2-3.1.6 jupedsim-1.4.3 kiwisolver-1.5.1 ladybug-core-0.45.8 ladybug-geometry-1.35.14 ladybug-geometry-polyskel-1.7.61 lark-1.3.1 lib3mf-2.5.0 llvmlite-0.50.0 markdown-it-py-4.4.0 markupsafe-3.0.4 marshmallow-3.26.2 matplotlib-3.11.2 matplotlib-inline-0.2.2 mdurl-0.1.2 meshio-5.3.5 mpmath-1.3.0 mypy-extensions-1.2.0 narwhals-2.31.0 networkx-3.7 numba-0.68.1 numpy-2.4.6 ocp_gordon-0.3.1 ocpsvg-0.7.0 odfpy-1.4.1 onnxruntime-1.32.0 openbim-0.0.8 opensees-0.1.35 openstudio-3.11.0 orderly-set-5.5.0 packaging-26.4 pandapower-3.5.6 pandas-2.3.3 pandera-0.37.0 parso-0.8.8 pathvalidate-3.3.1 pexpect-4.9.0 pillow-13.0.0 piper-tts-1.9.2 platformdirs-4.15.1 plotly-7.2.0 pooch-1.9.0 prettytable-3.19.0 prompt_toolkit-3.0.53 protobuf-7.37.0 psutil-7.2.2 ptyprocess-0.7.0 pure-eval-0.2.4 pydantic-2.14.4 pydantic-core-2.50.5 pydantic-openapi-helper-1.0.5 pygltflib-1.16.5 pygments-2.21.0 pyparsing-3.3.4 pyradiance-1.3.1 pyroomacoustics-0.11.0 pyside6-6.12.1 pystache-0.6.8 python-dateutil-4.0.0 pytz-2026.6 pyvista-0.49.3 pyvista-validation-0.2.2 pyyaml-6.0.5 requests-2.34.2 rich-15.0.0 rich-rst-2.2.0 scipy-1.18.1 scooby-0.12.1 setuptools-84.2.1 setuptools-scm-10.3.4 shapely-2.2.0 shellingham-1.5.4 shiboken6-6.12.1 shps-0.0.35 six-1.17.0 smmap-5.0.3 stack_data-0.6.3 svgelements-1.9.6 svgpathtools-1.8.0 svgwrite-1.4.3 sympy-1.14.0 threejs-materials-1.2.5 tokenizers-0.23.3 tqdm-4.70.2 traitlets-5.16.1 trianglesolver-1.2 trimesh-5.2.5 typeguard-4.7.0 typer-0.29.4 typing-extensions-4.16.0 typing-inspection-0.4.5 typing_inspect-0.9.0 tzdata-2026.6 urllib3-2.8.1 vcs-versioning-2.6.0 veux-0.0.47 vtk-9.7.2 wcwidth-0.9.6 webcolors-24.8.0 werkzeug-3.1.9 wntr-1.5.0 wrapt-1.17.3 xara-0.0.49 xcae-0.0.2 xcsi-0.0.7 xmlschema-4.3.2 xsdata-26.12 xsection-0.0.41

[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
```
### logs/runner.log
```
4
               total        used        free      shared  buff/cache   available
Mem:              15           0          14           0           0          14
/dev/root       145G   58G   87G  40% /
Python 3.12.16
```
### logs/smoke.log
```
OK   openstudio
OK   ladybug
OK   honeybee_energy
OK   pyradiance
OK   jupedsim
OK   pyroomacoustics
OK   pyvista
OK   trimesh
OK   build123d
OK   ezdxf
OK   piper
OK   faster_whisper
```
