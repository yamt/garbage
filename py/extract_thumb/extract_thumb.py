import io
import sys

import rawpy
from PIL import Image


def main():
    infilename = sys.argv[1]
    outfilename = sys.argv[2]
    print(f"input: {infilename}")
    print(f"output: {outfilename}")
    with rawpy.imread(infilename) as raw:
        thumb = raw.extract_thumb()
    print(f"tumbnail format: {thumb.format}")
    if thumb.format != rawpy.ThumbFormat.JPEG:
        print("unsupported format")
        exit(1)
    with open(outfilename, "wb") as outfp:
        outfp.write(thumb.data)

main()
