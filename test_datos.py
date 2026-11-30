import os
import pandas as pd


def test_csv():
    assert os.path.exists("productos_branchos_todas_las_paginas.csv"), "No existe el CSV"
    df = pd.read_csv("productos_branchos_todas_las_paginas.csv", sep=";", encoding="utf-8-sig")
    assert len(df) > 0, "El CSV está vacío"
    assert len(df.columns) >= 3, "Faltan columnas en el CSV"


if __name__ == "__main__":
    test_csv()
    print("Prueba OK")
