import sys
from pathlib import Path

import matplotlib
matplotlib.use("Qt5Agg")
import matplotlib.pyplot as plt; plt.ion()

import numpy as np
import soundfile as sf

# run with `python load_flac.py /path/to/file.flac`
if __name__ == "__main__":
    flac_path = Path(sys.argv[1])
    data, samplerate = sf.read(flac_path)

    # show first second of file
    fig, axs = plt.subplots(2,1, sharex=True)
    axs[0].plot(data[:samplerate, 0])
    axs[1].plot(data[:samplerate, 1])
    plt.show()
    pass