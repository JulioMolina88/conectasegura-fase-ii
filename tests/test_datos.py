import numpy as np

from train_model import FEATURES, generar_datos


def test_dimensiones_de_los_datos():
    X, y = generar_datos()

    assert X.shape == (6000, len(FEATURES))
    assert y.shape == (6000,)


def test_datos_sin_valores_no_finitos():
    X, y = generar_datos()

    assert np.isfinite(X).all()
    assert np.isfinite(y).all()


def test_etiquetas_binarias():
    X, y = generar_datos()

    assert set(np.unique(y)) == {0, 1}


def test_generacion_reproducible():
    X1, y1 = generar_datos()
    X2, y2 = generar_datos()

    assert np.array_equal(X1, X2)
    assert np.array_equal(y1, y2)