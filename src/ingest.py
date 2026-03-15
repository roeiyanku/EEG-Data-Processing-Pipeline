import mne
from pathlib import Path


def load_sample_dataset():
    sample_data_path = mne.datasets.sample.data_path()
    raw_fname = Path(sample_data_path) / "MEG" / "sample" / "sample_audvis_raw.fif"

    raw = mne.io.read_raw_fif(raw_fname, preload=True)
    return raw