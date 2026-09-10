"""
VoltGrid: Utility-Scale Clean Energy & Smart Grid Dispatch Analytics - Pytest Automated Test Suite
"""
import pytest
import numpy as np


def test_round_trip_efficiency():
    energy_in_mwh = 100.0
    energy_out_mwh = 92.4
    assert round((energy_out_mwh / energy_in_mwh) * 100.0, 2) == pytest.approx(92.4)


def test_mape_bound():
    actual = 500
    forecast = 520
    mape = abs(actual - forecast) / actual * 100.0
    assert mape == pytest.approx(4.0)



def test_sla_compliance_bounds():
    compliant = 9400
    total = 10000
    assert round((compliant / total) * 100.0, 2) == pytest.approx(94.0)


def test_data_integrity():
    metric_val = 1420.50
    assert metric_val > 0
