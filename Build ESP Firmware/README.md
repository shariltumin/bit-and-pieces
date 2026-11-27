
This is how I do my MicroPython stuff on my Linux PC. Let say my base directory is `/disk/esp` and `/disk/MP`

## Instal ESP-IDF

```
$ cd /disk/esp
$ git clone -b v5.5.5 --recursive https://github.com/espressif/esp-idf.git esp-idf-555
$ cd esp-idf-555
$ ./install.sh
```

## Download latest MicroPython using a bash script `mp_dwn.sh`

```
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
```

The workflow as below:

```
$ cd /disk/MP
$ ./mp_dwn.sh
```

Your micropython source will be under 20261127/micropython. Now I want to build a firmware for an ESP32 board, say micropython/ports/esp32/boards/ESP32_GENERIC

```
$ cd 20261127/micropython/ports/esp32
$ ./mpb_esp32_generic.sh
```

The `mpb_esp32_generic.sh` bash script is below:

```
#!/bin/bash

export PATH="$HOME/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"

echo "=========================================================="
echo "Setting up for esp32 build"
echo "Using esp-idf-555"
export IDF_PATH="/disk/esp/esp-idf-555"
echo "MCU type esp32"
export IDF_TARGET="esp32"
source $IDF_PATH/export.sh

# clean-up last build
rm -rf build-ESP32_GENERIC

# ESP32 
make V=1 BOARD=ESP32_GENERIC

echo "=========================================================="
```

All bash scripts were made executable by `chmod u+rx <script>` (change the <script> to the actual script name.


