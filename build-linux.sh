python3 -m compileall src
g++ src/run.cpp -std=c++26 -o build/run
mv src/__pycache__/crime_types.cpython-313.pyc build/src/crime_types.pyc
mv src/__pycache__/main.cpython-313.pyc build/src/main.pyc
mv src/__pycache__/player.cpython-313.pyc build/src/player.pyc