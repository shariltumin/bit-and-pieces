#!/bin/bash
today=$(date +'%Y%m%d')
echo "Make source directory $today"
mkdir $today
echo "Change current directory to $today"
cd $today
echo "Clone micropython in $today"
git clone https://github.com/micropython/micropython.git
mpy_dir=$(pwd)/"micropython"
echo "Change current directory to $mpy_dir"
cd $mpy_dir
echo "Clone submodule in $mpy_dir"
git submodule update --init --recursive
echo "All download done!!"
echo "Build mpy-cross"
make -C mpy-cross
echo "Build mpy-cross done"
