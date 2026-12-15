from pathlib import Path
import re

import pandas as pd

ROOT = Path(__file__).parent.parent.parent  # This file: ROOT/src/polliradar/

RAW_DATA_PATH = ROOT / 'data/raw'


def _parse_filenames(filename: str) -> tuple[str, str, str, str]:
    """Returns: (filename, genus name, subject id, measurement id)"""

    match = re.fullmatch(r'(.+)_(\d+)_(\d+).csv', filename)
    return filename, match.group(1), match.group(2), match.group(3)

def _read_dataframe(filename: str) -> pd.DataFrame:
    df = pd.read_csv(RAW_DATA_PATH / filename)
    df['filename'] = filename
    return df



file_names = [x.name for x in RAW_DATA_PATH.glob('*.csv')]

metadata = map(_parse_filenames, file_names)

metadata_df = pd.DataFrame.from_records(metadata)
metadata_df.columns = ['filename', 'species', 'subject_id', 'measurement_id']

print(metadata_df.head())

raw_data = map(_read_dataframe, file_names)

print(pd.concat(raw_data))



