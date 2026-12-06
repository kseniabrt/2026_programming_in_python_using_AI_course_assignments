"""Short explanations of the preprocessing parameters, shown as tooltips on the page.

Each entry: parameter name -> (what it means, numbers of the stages it is used in).
The stage numbers match the stage list in ``preprocessing.run_pipeline``; the page
looks up their titles in the dataset's manifest.
"""

from __future__ import annotations

PARAM_HELP: dict[str, tuple[str, list[int]]] = {
    "sampling_rate_hz": (
        "Eye-tracker samples per second (1000 Hz = one sample per ms). "
        "Needed to build the low-pass filter for this recording rate.",
        [6],
    ),
    "blink_padding_ms": (
        "Extra time deleted before and after each EyeLink blink, because the "
        "pupil size is distorted while the eyelid closes and reopens.",
        [2],
    ),
    "saccade_padding_ms": (
        "Extra time deleted before and after each EyeLink saccade (a fast eye "
        "movement), which briefly distorts the measured pupil size.",
        [3],
    ),
    "derivative_z_threshold": (
        "A sample is deleted when the change into it (first derivative, "
        "z-scored within the trial) is larger than this. Catches artefacts the "
        "tracker did not flag. Lower = stricter.",
        [4],
    ),
    "derivative_merge_samples": (
        "When two deleted samples are fewer than this many samples apart, "
        "everything between them is deleted too.",
        [4],
    ),
    "lowpass_cutoff_hz": (
        "Frequencies above this are filtered out. Pupil responses are slow, "
        "so faster wiggles are treated as noise.",
        [6],
    ),
    "lowpass_order": (
        "Order of the Butterworth low-pass filter: higher = sharper cut "
        "at the cutoff frequency.",
        [6],
    ),
    "edge_trim_ms": (
        "Time cut from the start and the end of every trial after filtering, "
        "where the filter leaves edge artefacts. Missing-sample shares are "
        "counted in the remaining window.",
        [7, 9],
    ),
    "trials_per_block": (
        "Trials per block, used to group trials for the percent signal change. "
        "Only a fallback: block numbers from 01_trials are used when present.",
        [8],
    ),
    "max_missing_fraction": (
        "Trials whose share of missing or deleted samples is above this "
        "(0.5 = 50%) are excluded from the later stages.",
        [9],
    ),
    "baseline_window_ms": (
        "Time window around the event onset (start included, end excluded) "
        "whose mean pupil size is the trial's baseline.",
        [10, 11, 12],
    ),
    "peak_window_start_ms": (
        "The peak is the maximum pupil size from this time to the end of the "
        "trial. Dilation = peak minus baseline.",
        [10, 12],
    ),
}


def param_rows(params: list[list[str]], stages: list[dict]) -> list[dict]:
    """Parameter table rows with their tooltip text and linked stages.

    Parameters without an entry in ``PARAM_HELP`` get no tooltip.
    """
    titles = {s["number"]: s["title"] for s in stages}
    rows = []
    for name, value in params:
        text, numbers = PARAM_HELP.get(name, ("", []))
        rows.append({
            "name": name,
            "value": value,
            "help": text,
            "stages": [{"number": n, "title": titles[n]} for n in numbers if n in titles],
        })
    return rows
