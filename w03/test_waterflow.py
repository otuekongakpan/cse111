from waterflow import water_column_height, pressure_gain_from_water_height, pressure_loss_from_pipe, pressure_loss_from_fittings, reynolds_number, pressure_loss_from_pipe_reduction
from pytest import approx
import pytest


def test_water_column_height():
    height = water_column_height(0, 0)
    assert height == 0

    height = water_column_height(0, 10)
    assert height == 7.5

    height = water_column_height(25, 0)
    assert height == 25

    height = water_column_height(48, 12.8)
    assert height == approx (57.6)


def test_pressure_gain_from_water_height():
    pressure_height = pressure_gain_from_water_height(0)
    assert pressure_height == approx (0.000, abs=0.001)

    pressure_height = pressure_gain_from_water_height(30.2)
    assert pressure_height == approx (295.628, abs=0.001)  

    pressure_height = pressure_gain_from_water_height(50)
    assert pressure_height == approx ( 489.450, abs=0.001)

def test_pressure_loss_from_pipe():
    loss = pressure_loss_from_pipe(0.048692, 0.00, 0.018, 1.75)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_pipe(0.048692, 200.00, 0.00, 1.75)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 0.00)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 1.75)
    assert loss == approx (-113.008, abs=0.001)

    loss = pressure_loss_from_pipe(0.048692, 200.00, 0.018, 1.65)
    assert loss == approx (-100.462, abs=0.001)

    loss = pressure_loss_from_pipe(0.286870, 1000.00, 0.013, 1.65)
    assert loss == approx (-61.576, abs=0.001)

    loss = pressure_loss_from_pipe(0.286870, 1800.75, 0.013, 1.65)
    assert loss == approx (-110.884, abs=0.001)

def test_pressure_loss_from_fittings():
    loss = pressure_loss_from_fittings(0.00, 3)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_fittings(1.65, 0)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_fittings(1.65, 2)
    assert loss == approx (-0.109, abs=0.001)

    loss = pressure_loss_from_fittings(1.75, 2)
    assert loss == approx (-0.122, abs=0.001)

    loss = pressure_loss_from_fittings(1.75, 5)
    assert loss == approx (-0.306, abs=0.001)

def test_reynolds_number():
    reynolds = reynolds_number(0.048692, 0.00)
    assert reynolds == approx (0.000, abs=1)

    reynolds = reynolds_number(0.048692, 1.65)
    assert reynolds == approx (80069, abs=1)

    reynolds = reynolds_number(0.048692, 1.75)
    assert reynolds == approx (84922, abs=1)

    reynolds = reynolds_number(0.286870, 1.65)
    assert reynolds == approx (471729, abs=1)

    reynolds = reynolds_number(0.286870, 1.75)
    assert reynolds == approx (500318, abs=1)

def test_pressure_loss_from_pipe_reduction():
    loss = pressure_loss_from_pipe_reduction(0.28687, 0.00, 1, 0.048692)
    assert loss == approx (0.000, abs=0.001)

    loss = pressure_loss_from_pipe_reduction(0.28687, 1.65, 471729, 0.048692)
    assert loss == approx (-163.744, abs=0.001)

    loss = pressure_loss_from_pipe_reduction(0.28687, 1.75, 500318, 0.048692)
    assert loss == approx (-184.182, abs=0.001)

# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
pytest.main(["-v", "--tb=line", "-rN", __file__])