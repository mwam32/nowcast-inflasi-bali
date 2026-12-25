import pandas as pd

PANEL = "data/processed/panel.csv"


def test_tidak_ada_bulan_ganda():
    p = pd.read_csv(PANEL, index_col=0, parse_dates=True)
    assert p.index.is_unique


def test_inflasi_masuk_akal():
    p = pd.read_csv(PANEL, index_col=0, parse_dates=True)
    assert p["inflasi_mtm"].between(-5, 5).all()


def test_jumlah_bulan():
    p = pd.read_csv(PANEL, index_col=0, parse_dates=True)
    assert len(p) == 107