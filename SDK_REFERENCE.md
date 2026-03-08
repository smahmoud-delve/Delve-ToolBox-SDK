# SDK Reference

`DelveToolboxClient` exposes grouped operations that map 1:1 to API endpoints.

## Health

- `client.root()`
- `client.health()`

## ECG (`client.ecg`)

- `r_peaks_detector`
- `average_qrs_estimation`
- `p_wave_detect`
- `t_wave_detect`
- `qrs_morphology`
- `st_segment_analysis`
- `qt_interval`
- `pr_interval`
- `sdnn`
- `rmssd`
- `pnn50`
- `heart_rate`

## Gait (`client.gait`)

- `step_detector`
- `stride_length_estimator`
- `walking_stride_length`
- `running_stride_length`
- `walking_cadence`
- `running_cadence`
- `walking_distance`
- `running_distance`
- `walking_speed`
- `running_speed`
- `walking_asymmetry`
- `walking_variability`
- `running_asymmetry`
- `running_variability`

## Activity (`client.activity`)

- `enmo`
- `classify`
- `mvpa`
- `sedentary_minutes`
- `mets`
- `active_energy_burned`
- `basal_energy_burned`
- `m10_l5_ra`
- `iv`
- `bouts`

## Signal (`client.signal`)

- `butterworth_lowpass_filter`
- `butterworth_highpass_filter`
- `butterworth_bandpass_filter`
- `butterworth_bandstop_filter`
- `moving_average_filter`
- `median_filter`
- `savitzky_golay_filter`
- `detect_outliers_iqr`
- `detect_outliers_zscore`
- `detect_outliers_mad`
- `interpolate_missing_values`
- `notch_filter`
- `detrend`
- `normalize`
- `rms`
- `peak_to_peak`
- `zero_crossing_rate`
- `energy`
- `fft_magnitude`
- `psd`
- `spectrogram`
- `change_points_pelt`
- `array_min_max`
- `array_average`
- `array_std`
- `array_cv`

## Glucose (`client.glucose`)

- `time_in_range`
- `glucose_management_indicator`
- `j_index`
- `conga`
- `modd`
- `lbgi`
- `hbgi`
- `grade`
- `m_value`

## Generic call style

You can also call operations by name with:

- `client.ecg.call("r_peaks_detector", payload)`
- `client.signal.call("psd", payload)`

Each operation expects a request `dict` that matches the API request model.
