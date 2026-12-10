from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent.parent.parent  # ROOT/src/polliradar/

RAW_DATA_PATH = ROOT / 'data/raw'

# for file in RAW_DATA_PATH.glob('*.csv'):
#     print(file.name)

file_names = map(lambda x: x.name, RAW_DATA_PATH.glob('*.csv'))

print(list(file_names))

# iterable z nazwami
# regex rozbija nam krotki -> iterable
# pandas dataframe (from_iterable)

# regex -> lista ...
# [('apis_..', 10, 1), ('apis_..', 10, 2), ..]



