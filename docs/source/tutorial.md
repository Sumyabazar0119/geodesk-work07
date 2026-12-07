# Тутор: Зайсангийн DEM-ээс хаялбарын давхарга гаргах

Энэ тутор 10 алхамтай. Төгсгөлд нь `zaisan_contours.geojson` файл (7 шугамтай) гарна. Бүх алхам 2026-12-07-нд цэвэр орчинд ажиллаж шалгагдсан.

## Өмнөх шаардлага

Эхлэхээсээ өмнө дараах зүйл бэлэн байх ёстой:

- Python 3.10 ба түүнээс дээш хувилбар. Шалгах: `python --version`
- Git. Байхгүй бол репогийн ZIP-ийг GitHub-аас татаж задалж болно.
- Терминал (PowerShell эсвэл bash).
- Гадны сан суулгах шаардлагагүй. GeoDesk-ийн `geodesk.terrain` модуль зөвхөн Python-ы стандарт сан ашигладаг.

## Алхамууд

### 1. Репог татах

```powershell
git clone https://github.com/Sumyabazar0119/geodesk-work07.git
cd geodesk-work07
```

### 2. Python-ы хувилбарыг шалгах

```powershell
python --version
```

`Python 3.10` ба түүнээс дээш хувилбар гарах ёстой.

### 3. `src` хавтсыг Python-д танилцуулах

PowerShell дээр:

```powershell
$env:PYTHONPATH = "src"
```

bash дээр: `export PYTHONPATH=src`

Дараагийн алхмуудыг бүгдийг энэ репогийн үндсэн хавтсанд (`src` хавтас байгаа газар) ажиллуулна.

### 4. Импортыг шалгах

```powershell
python -c "import geodesk; print(geodesk.__version__)"
```

`0.6.0` гарна.

### 5. Скрипт файл үүсгэх

Репогийн үндсэн хавтсанд `tutorial_zaisan.py` нэртэй файл үүсгээд доорх кодыг бүгдийг нь хуулж хий. Энэ нь Зайсангийн толгойн 3 × 3 DEM-ээс 1 м алхамтай хаялбар гаргаж, GeoJSON болгон хадгална.

```python
import json

from geodesk import ContourGenerator
from geodesk.terrain import ElevationGrid

zaisan_dem = ElevationGrid.from_rows(
    "layer_dem_44c1",
    [[1350.0, 1351.0, 1352.0],
     [1351.0, 1352.0, 1353.0],
     [1352.0, 1353.0, 1354.0]],
    cell_size_m=30.0,
    origin=(650000.0, 5310000.0),
)

contour_interval_m = 1.0
contour_layer = ContourGenerator(interval_m=contour_interval_m).generate(zaisan_dem)
print("Түвшнүүд:", contour_layer.elevations())
print("Шугамын тоо:", len(contour_layer.lines))

zaisan_geojson = contour_layer.to_geojson()
with open("zaisan_contours.geojson", "w", encoding="utf-8") as output_file:
    json.dump(zaisan_geojson, output_file, indent=2)
print(len(zaisan_geojson["features"]), "feature бичигдлээ")
```

### 6. Скриптийг ажиллуулах

```powershell
python tutorial_zaisan.py
```

Дараах гаралт гарах ёстой:

```text
Түвшнүүд: [1351.0, 1352.0, 1353.0]
Шугамын тоо: 7
7 feature бичигдлээ
```

### 7. Гаралтыг ойлгох

DEM-ийн өндөр 1350–1354 м тул 1 м алхамд 1351, 1352, 1353 гэсэн 3 түвшин гарна. Шугам бүр нэг нүдний сегмент тул 7 шугам байна.

### 8. Үүссэн файлыг нээх

Үүссэн `zaisan_contours.geojson` файлыг текст засварлагчаар нээ. Эхэнд нь дараах бичлэг байна:

```json
{
  "type": "FeatureCollection",
  "name": "layer_contour_9a21",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "elevation_m": 1351.0
      },
```

### 9. Алхмыг 2 м болгож үзэх

`tutorial_zaisan.py` дахь `contour_interval_m = 1.0` мөрийг `contour_interval_m = 2.0` болгож, 6-р алхмыг дахин ажиллуул. Одоо гарах гаралт:

```text
Түвшнүүд: [1352.0]
Шугамын тоо: 3
3 feature бичигдлээ
```

### 10. Алдааг зориуд гаргаж үзэх

`contour_interval_m = 0.1` болгож дахин ажиллуул. Скрипт зогсож, хамгийн сүүлийн мөрөнд дараах алдаа гарна:

```text
geodesk.errors.InvalidIntervalError: interval_m must be a finite number >= 0.5 m, got 0.1.
```

Энэ нь хаялбарын хамгийн бага алхам 0.5 м гэсэн дүрэм (FR-09) ажиллаж байгаа хэрэг. `contour_interval_m`-ийг `1.0` болгож буцаа.

## Дараа нь

Бодит алдаа гарвал холбогдох заавартай танилц: {doc}`howto/interval`, {doc}`howto/nodata`, {doc}`howto/size`.
