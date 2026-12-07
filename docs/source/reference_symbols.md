# Нийтийн symbol-ын лавлах

`geodesk.__all__`-д бүртгэгдсэн 8 нийтийн symbol. Сигнатур бүр кодоос шууд авсан бөгөөд `tests/test_docs_diataxis.py` нь тэдгээрийг кодтой тулгаж шалгадаг. Дэлгэрэнгүй docstring: {doc}`api`. `ContourGenerator`-ийн тусгай хуудас: {doc}`contour_api`.

## Классууд ба функцүүд

| Symbol | Сигнатур | Үүрэг | Алдаа | Ашигласан заавар |
|---|---|---|---|---|
| `ElevationGrid.from_rows` | `(layer_id, rows, *, cell_size_m, origin, crs="EPSG:32648", nodata=None)` | Жагсаалтаас DEM grid үүсгэнэ | `ValueError` | {doc}`tutorial` |
| `ElevationGrid.nodata_ratio` | `()` | NoData нүдний хувь (0–1) | – | {doc}`howto/nodata` |
| `ElevationGrid.valid_range` | `()` | `(min, max)` өндөр | `NoDataCoverageError` | – |
| `ElevationGrid.size_mb` | property | Тооцоолсон хэмжээ (нүд бүр 4 байт) | – | {doc}`howto/size` |
| `ElevationGrid.shape` | property | `(мөр, багана)` | – | – |
| `ContourGenerator` | `(interval_m, *, max_size_mb=200.0, max_nodata_ratio=0.2)` | Хаялбар үүсгэгч | `InvalidIntervalError` | {doc}`tutorial`, {doc}`howto/interval` |
| `ContourGenerator.generate` | `(grid, *, output_layer_id="layer_contour_9a21")` | `ContourLayer` буцаана | `DEMTooLargeError`, `NoDataCoverageError` | {doc}`tutorial`, {doc}`howto/nodata`, {doc}`howto/size` |
| `ContourGenerator.levels` | `(grid)` | Хаялбарын өндрүүд | `NoDataCoverageError` | – |
| `ContourLayer.elevations` | `()` | Давхарга дахь өндрүүд | – | {doc}`tutorial` |
| `ContourLayer.to_geojson` | `()` | GeoJSON `FeatureCollection` | – | {doc}`tutorial` |
| `ContourLine.length_m` | property | Сегментийн урт (м) | – | – |

## Алдаанууд

| Алдаа | `error_code` | Хэзээ үүсэх | Заавар |
|---|---|---|---|
| `TerrainError` | `TERRAIN_ERROR` | Бүх terrain алдааны эх класс | – |
| `InvalidIntervalError` | `INVALID_INTERVAL` | `interval_m` < 0.5, хязгааргүй эсвэл NaN | {doc}`howto/interval` |
| `DEMTooLargeError` | `PAYLOAD_TOO_LARGE` | `grid.size_mb` > `max_size_mb` | {doc}`howto/size` |
| `NoDataCoverageError` | `INVALID_DEM` | NoData-ийн хувь > `max_nodata_ratio` | {doc}`howto/nodata` |
