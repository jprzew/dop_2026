# Standard library imports
from pathlib import Path
import re

# Third party imports
import pandas as pd


# Paths
ROOT = Path(__file__).parent.parent.parent  # This file: ROOT/src/polliradar/
RAW_DATA_PATH = ROOT / 'data/raw'
OUTPUT_PATH = ROOT / 'data/interim/polliradar.csv'


def _parse_filenames(filename: str) -> tuple[str, str, str, str]:
    """Returns: (filename, genus name, subject id, measurement id)"""

    match = re.fullmatch(r'(.+)_(\d+)_(\d+).csv', filename)
    return filename, match.group(1), match.group(2), match.group(3)

def _read_dataframe(filename: str) -> pd.DataFrame:
    """Reads data from given file. Returns df with columns: sample_number, amplitude, phase"""
    df = (pd.read_csv(RAW_DATA_PATH / filename)
          .reset_index()
          .rename(columns={'index': 'sample_number'}))

    df['filename'] = filename
    return df


def main():

    # List input files
    file_names = [x.name for x in RAW_DATA_PATH.glob('*.csv')]

    # Read and parse metadata
    metadata = map(_parse_filenames, file_names)
    metadata_df = pd.DataFrame.from_records(metadata)
    metadata_df.columns = ['filename', 'species', 'subject_id', 'measurement_id']

    # Read data
    raw_data = map(_read_dataframe, file_names)
    raw_data_df = pd.concat(raw_data)

    # Prepare and save dataset
    df = pd.merge(raw_data_df, metadata_df, on='filename')
    df = (
        df
        .drop(columns='filename')
        .set_index(['species', 'subject_id', 'measurement_id', 'sample_number'])
    )

    df.to_csv(OUTPUT_PATH)


if __name__ == '__main__':
    main()



