import ROOT
import sys

if len(sys.argv) != 3:
    print(f"USAGE: {sys.argv[0]} <input file> <output file>")
    sys.exit(1)
inFileName = sys.argv[1]
outFileName = sys.argv[2]

print("reading from", inFileName, "and writing to", outFileName)

