PocketSphinx Examples
=====================

This directory contains some examples of basic PocketSphinx library
usage in C and Python.  To compile the C examples, you can build the
target `examples`.  If you want to see how it works manually, either
use the library directly in-place, for example, with `simple.c`:

    cmake -DBUILD_SHARED_LIBS=OFF .. && make
    cc -o simple simple.c -I../include -Iinclude -L. -lpocketsphinx -lm
    
Or if PocketSphinx is installed:

    cc -o simple simple.c $(pkg-config --static --libs --cflags pocketsphinx)

If PocketSphinx has not been installed, you will need to set the
`POCKETSPHINX_PATH` environment variable to run the examples:

    POCKETSPHINX_PATH=../model ./simple

The Python scripts, assuming you have installed the `pocketsphinx`
module (see [the top-leve README](../README.md) for instructions), can
just be run as-is:

    python simple.py spam.wav
    
Simplest possible example
-------------------------

The examples `simple.c` and `simple.py` read an entire audio file
(only WAV files are supported) and recognize it as a single, possibly
long, utterance.

Forced alignment
----------------

Use `align.py` when you already know the words in a recording and want their
start and end times in seconds. From this directory, try the bundled recording:

    python align.py ../test/data/forever/input_2_16k.wav "feels like these days go on forever"

Words are followed by their indented phones, as with `pocketsphinx -phone_align
yes align`. Add `--states` to include the acoustic model states within each
phone (`-state_align yes`). The example uses the bundled English model and
takes a mono, 16-bit PCM WAV at 16 kHz. Supply the transcript as
space-separated words from the model's dictionary.

Segmentation
------------

The example `segment.py` uses voice activity detection to *segment*
the input stream into speech-like regions.

Live recognition
----------------

Finally, the examples `live.c` and `live.py` do online segmentation
and recognition.
