# NoData ихтэй DEM-ийн алдааг засах

**Хэзээ:** `generate()` дуудахад `NoDataCoverageError` (`INVALID_DEM`) гарч, "has 25% NoData cells; the limit is 20%" гэж мэдэгдвэл.

1. `nodata_ratio()`-оор DEM-ийн дутуу нүдний хувийг шалга.
2. Боломжтой бол эх DEM-ийн цоорхойг GIS програмд дүүргээд дахин ачаал. Энэ нь хамгийн найдвартай арга.
3. Цоорхой тань зөвшөөрөгдөхөөр бол `max_nodata_ratio`-г өсгө. NoData-д шүргэсэн нүдийг алгасдаг тул шугам цоорхой дээр тасарна гэдгийг анхаар.

```python
from geodesk import ContourGenerator, NoDataCoverageError
from geodesk.terrain import ElevationGrid

gap_dem = ElevationGrid.from_rows(
    "layer_dem_nodata",
    [[-9999.0, -9999.0, 1352.0, 1353.0],
     [-9999.0, -9999.0, 1353.0, 1354.0],
     [1352.0, 1353.0, 1354.0, 1355.0],
     [1353.0, 1354.0, 1355.0, 1356.0]],
    cell_size_m=30.0,
    origin=(650000.0, 5310000.0),
    nodata=-9999.0,
)

print("NoData хувь:", gap_dem.nodata_ratio())
try:
    ContourGenerator(interval_m=1.0).generate(gap_dem)
except NoDataCoverageError as error:
    print(error.error_code, "-", error)

relaxed_generator = ContourGenerator(interval_m=1.0, max_nodata_ratio=0.3)
contour_layer = relaxed_generator.generate(gap_dem)
print("Шугамын тоо:", len(contour_layer.lines))
print("Түвшнүүд:", contour_layer.elevations())
```

**Шалгах:** эхний `generate()` алдаа өгч, `max_nodata_ratio=0.3`-тай хоёр дахь нь шугам (тоо 0-ээс их) буцаах ёстой.

```text
NoData хувь: 0.25
INVALID_DEM - DEM layer_dem_nodata has 25% NoData cells; the limit is 20%.
Шугамын тоо: 9
Түвшнүүд: [1353.0, 1354.0, 1355.0]
```

Бүх параметр, алдааны жагсаалт: {doc}`../reference_symbols`.
