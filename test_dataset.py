import mne
from pathlib import Path

sample_data_path = mne.datasets.sample.data_path()

raw_fname = Path(sample_data_path) / "MEG" / "sample" / "sample_audvis_raw.fif"

raw = mne.io.read_raw_fif(raw_fname, preload=True)

print(raw.info)
print("Channels:", raw.ch_names[:10])
print("Duration:", raw.times[-1])