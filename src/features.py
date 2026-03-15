import numpy as np
import pandas as pd


def extract_basic_features(raw):
    data = raw.get_data()  # shape: channels X time
    sfreq = raw.info["sfreq"]

    window_size = int(sfreq * 2) # 2 -second windows
    n_windows = data.shape[1]//window_size

    rows = []

    for i in range(n_windows):
        start = i*window_size
        end = start + window_size

        segment = data[:,start:end]

        mean_val = np.mean(segment)
        std_val = np.std(segment)

        # temporary fake label just so the ML pipeline works
        label = i % 2

        rows.append(
            {
                "window":i,
                "mean_signal":mean_val,
                "std_signal" : std_val,
                "label": label
            }

        )
    df = pd.DataFrame(rows)
    return df

