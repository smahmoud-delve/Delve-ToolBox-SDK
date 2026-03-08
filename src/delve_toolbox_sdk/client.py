from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional

import requests


ECG_ENDPOINTS: Dict[str, str] = {
    "r_peaks_detector": "/r-peaks-detector",
    "average_qrs_estimation": "/average-qrs-estimation",
    "p_wave_detect": "/p-wave-detect",
    "t_wave_detect": "/t-wave-detect",
    "qrs_morphology": "/qrs-morphology",
    "st_segment_analysis": "/st-segment-analysis",
    "qt_interval": "/qt-interval",
    "pr_interval": "/pr-interval",
    "sdnn": "/sdnn",
    "rmssd": "/rmssd",
    "pnn50": "/pnn50",
    "heart_rate": "/heart-rate",
}

GAIT_ENDPOINTS: Dict[str, str] = {
    "step_detector": "/step-detector",
    "stride_length_estimator": "/stride-length-estimator",
    "walking_stride_length": "/walking-stride-length",
    "running_stride_length": "/running-stride-length",
    "walking_cadence": "/walking-cadence",
    "running_cadence": "/running-cadence",
    "walking_distance": "/walking-distance",
    "running_distance": "/running-distance",
    "walking_speed": "/walking-speed",
    "running_speed": "/running-speed",
    "walking_asymmetry": "/walking-asymmetry",
    "walking_variability": "/walking-variability",
    "running_asymmetry": "/running-asymmetry",
    "running_variability": "/running-variability",
}

ACTIVITY_ENDPOINTS: Dict[str, str] = {
    "enmo": "/enmo",
    "classify": "/classify",
    "mvpa": "/mvpa",
    "sedentary_minutes": "/sedentary-minutes",
    "mets": "/mets",
    "active_energy_burned": "/active-energy-burned",
    "basal_energy_burned": "/basal-energy-burned",
    "m10_l5_ra": "/m10-l5-ra",
    "iv": "/iv",
    "bouts": "/bouts",
}

SIGNAL_ENDPOINTS: Dict[str, str] = {
    "butterworth_lowpass_filter": "/signal/butterworth-lowpass-filter",
    "butterworth_highpass_filter": "/signal/butterworth-highpass-filter",
    "butterworth_bandpass_filter": "/signal/butterworth-bandpass-filter",
    "butterworth_bandstop_filter": "/signal/butterworth-bandstop-filter",
    "moving_average_filter": "/signal/moving-average-filter",
    "median_filter": "/signal/median-filter",
    "savitzky_golay_filter": "/signal/savitzky-golay-filter",
    "detect_outliers_iqr": "/signal/detect-outliers-iqr",
    "detect_outliers_zscore": "/signal/detect-outliers-zscore",
    "detect_outliers_mad": "/signal/detect-outliers-mad",
    "interpolate_missing_values": "/signal/interpolate-missing-values",
    "notch_filter": "/signal/notch-filter",
    "detrend": "/signal/detrend",
    "normalize": "/signal/normalize",
    "rms": "/signal/rms",
    "peak_to_peak": "/signal/peak-to-peak",
    "zero_crossing_rate": "/signal/zero-crossing-rate",
    "energy": "/signal/energy",
    "fft_magnitude": "/signal/fft-magnitude",
    "psd": "/signal/psd",
    "spectrogram": "/signal/spectrogram",
    "change_points_pelt": "/signal/change-points-pelt",
    "array_min_max": "/signal/array-min-max",
    "array_average": "/signal/array-average",
    "array_std": "/signal/array-std",
    "array_cv": "/signal/array-cv",
}

GLUCOSE_ENDPOINTS: Dict[str, str] = {
    "time_in_range": "/glucose/time-in-range",
    "glucose_management_indicator": "/glucose/glucose-management-indicator",
    "j_index": "/glucose/j-index",
    "conga": "/glucose/conga",
    "modd": "/glucose/modd",
    "lbgi": "/glucose/lbgi",
    "hbgi": "/glucose/hbgi",
    "grade": "/glucose/grade",
    "m_value": "/glucose/m-value",
}


class DelveToolboxError(Exception):
    """Base exception for all SDK errors."""


@dataclass
class DelveToolboxAPIError(DelveToolboxError):
    """Raised when API responds with a non-2xx status code."""

    status_code: int
    detail: str
    response_body: Any = None

    def __str__(self) -> str:
        return f"Delve Toolbox API error {self.status_code}: {self.detail}"


class DelveToolboxConnectionError(DelveToolboxError):
    """Raised when the client cannot connect to the API."""


class _EndpointGroup:
    def __init__(self, client: "DelveToolboxClient", endpoint_map: Dict[str, str]) -> None:
        self._client = client
        self._endpoint_map = endpoint_map

    def call(self, operation: str, payload: Dict[str, Any]) -> Any:
        if operation not in self._endpoint_map:
            allowed = ", ".join(sorted(self._endpoint_map.keys()))
            raise AttributeError(f"Unknown operation '{operation}'. Available: {allowed}")
        return self._client.post(self._endpoint_map[operation], payload)

    def available_operations(self) -> Dict[str, str]:
        return dict(self._endpoint_map)

    def __getattr__(self, operation: str) -> Callable[[Dict[str, Any]], Any]:
        if operation not in self._endpoint_map:
            raise AttributeError(f"Unknown operation '{operation}'")
        endpoint = self._endpoint_map[operation]

        def _runner(payload: Dict[str, Any]) -> Any:
            return self._client.post(endpoint, payload)

        _runner.__name__ = operation
        _runner.__doc__ = f"POST {endpoint}"
        return _runner

    def __dir__(self) -> Any:
        return sorted(set(super().__dir__()) | set(self._endpoint_map.keys()))


class DelveToolboxClient:
    """
    Client for Delve Toolbox API.

    Example:
        client = DelveToolboxClient(base_url="https://api.example.com", api_key="KEY")
        result = client.ecg.r_peaks_detector({
            "data": [0.1, 0.2, 0.15],
            "fs": 250,
            "lowcut": 0.05,
            "highcut": 150
        })
    """

    def __init__(
        self,
        base_url: str,
        api_key: str,
        timeout: float = 30.0,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout
        self._session = session or requests.Session()

        self.ecg = _EndpointGroup(self, ECG_ENDPOINTS)
        self.gait = _EndpointGroup(self, GAIT_ENDPOINTS)
        self.activity = _EndpointGroup(self, ACTIVITY_ENDPOINTS)
        self.signal = _EndpointGroup(self, SIGNAL_ENDPOINTS)
        self.glucose = _EndpointGroup(self, GLUCOSE_ENDPOINTS)

    def close(self) -> None:
        self._session.close()

    def __enter__(self) -> "DelveToolboxClient":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        payload: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        url = f"{self.base_url}{endpoint}"
        headers = {
            "x-api-key": self.api_key,
            "Accept": "application/json",
        }

        request_kwargs: Dict[str, Any] = {
            "headers": headers,
            "params": params,
            "timeout": self.timeout,
        }
        if payload is not None:
            request_kwargs["json"] = payload

        try:
            response = self._session.request(method=method.upper(), url=url, **request_kwargs)
        except requests.RequestException as exc:
            raise DelveToolboxConnectionError(str(exc)) from exc

        body: Any
        try:
            body = response.json()
        except ValueError:
            body = response.text

        if response.status_code >= 400:
            detail = "Request failed"
            if isinstance(body, dict) and "detail" in body:
                detail = str(body["detail"])
            elif isinstance(body, str) and body.strip():
                detail = body.strip()
            raise DelveToolboxAPIError(
                status_code=response.status_code,
                detail=detail,
                response_body=body,
            )

        return body

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Any:
        return self._request("GET", endpoint, params=params)

    def post(self, endpoint: str, payload: Dict[str, Any]) -> Any:
        return self._request("POST", endpoint, payload=payload)

    def root(self) -> Any:
        return self.get("/")

    def health(self) -> Any:
        return self.get("/health")
