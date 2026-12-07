# Хаялбарын алхмын алдааг засах

**Хэзээ:** `ContourGenerator(...)` үүсгэх үед `InvalidIntervalError` (`INVALID_INTERVAL`) гарвал.

1. Алдааны мессежээс оруулсан утгыг хараарай (`got 0.1`). Хамгийн бага зөвшөөрөгдөх алхам нь 0.5 м.
2. `interval_m`-ийг 0.5 ба түүнээс их, төгсгөлөг тоо болго.
3. Доорх кодоор алдааг барьж, хамгийн бага алхамд буцаж болно:

```python
from geodesk import ContourGenerator, InvalidIntervalError

requested_interval_m = 0.1
try:
    generator = ContourGenerator(interval_m=requested_interval_m)
except InvalidIntervalError as error:
    print(error.error_code, "-", error)
    generator = ContourGenerator(interval_m=ContourGenerator.MIN_INTERVAL_M)

print("Ашиглах алхам:", ContourGenerator.MIN_INTERVAL_M, "м")
```

**Шалгах:** дээрх код дараах гаралт өгөх ёстой, дахиж алдаа гарах ёсгүй.

```text
INVALID_INTERVAL - interval_m must be a finite number >= 0.5 m, got 0.1.
Ашиглах алхам: 0.5 м
```

Бүх параметр, алдааны жагсаалт: {doc}`../reference_symbols`.
