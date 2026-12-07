# Хэт том DEM-ийн хязгаарыг зохицуулах

**Хэзээ:** `generate()` дуудахад `DEMTooLargeError` (`PAYLOAD_TOO_LARGE`) гарвал.

1. `size_mb`-ээр DEM-ийн тооцоолсон хэмжээг хар. Энэ нь нүд бүрийг 4 байт гэж тооцсон хэмжээ.
2. Хэмжээ нь 200 МБ-аас их бол DEM-ээ жижиг хэсэг болгон хуваа. Жижиг DEM-ийн хувьд л `max_size_mb`-г өсгөнө, учир нь том DEM-ийг блокоор унших боломж хараахан нэмэгдээгүй (TODO #2).
3. Доорх код нь алдааг барьж, хязгаарыг өсгөөд дахин оролдоно:

```python
from geodesk import ContourGenerator, DEMTooLargeError
from geodesk.terrain import ElevationGrid

zaisan_dem = ElevationGrid.from_rows(
    "layer_dem_44c1",
    [[1350.0, 1351.0, 1352.0],
     [1351.0, 1352.0, 1353.0],
     [1352.0, 1353.0, 1354.0]],
    cell_size_m=30.0,
    origin=(650000.0, 5310000.0),
)

strict_generator = ContourGenerator(interval_m=1.0, max_size_mb=0.00001)
try:
    strict_generator.generate(zaisan_dem)
except DEMTooLargeError as error:
    print(error.error_code, "-", error)
    print("DEM-ийн хэмжээ (МБ):", zaisan_dem.size_mb)

relaxed_generator = ContourGenerator(interval_m=1.0, max_size_mb=200.0)
print("Шугамын тоо:", len(relaxed_generator.generate(zaisan_dem).lines))
```

**Шалгах:** эхний `generate()` алдаа өгч, `max_size_mb=200.0`-тай хоёр дахь нь 7 шугам буцаах ёстой.

```text
PAYLOAD_TOO_LARGE - DEM layer_dem_44c1 is 0.0 MB; the limit is 0 MB.
DEM-ийн хэмжээ (МБ): 3.6e-05
Шугамын тоо: 7
```

Бүх параметр, алдааны жагсаалт: {doc}`../reference_symbols`.
