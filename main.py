import os,shutil
os.makedirs('/output',exist_ok=True)
shutil.copy('cat.webp','/output/entry.webp')
