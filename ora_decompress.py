import os
import glob
from multiprocessing import Pool
def decompress(ora_file):
    os.system(f"orad --threads 8 {ora_file}")
ora_files = glob.glob("*.ora")
with Pool(10) as pool:
    pool.map(decompress, ora_files)
