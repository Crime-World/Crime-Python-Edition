/home/source/Documents/repos/Crime-Python-Edition/build/python_binaries-3.15.2/python -m compileall src
gcc src/run.c -o build/run
mv src/__pycache__/crime_types.cpython-315.pyc build/src/crime_types.pyc
mv src/__pycache__/main.cpython-315.pyc build/src/main.pyc
mv src/__pycache__/player.cpython-315.pyc build/src/player.pyc