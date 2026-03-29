# Mystery Module

## Özet
`mystery_module.py` basit bir ikinci derece denklem kök çözümleyicisidir. Ana fonksiyon: [`fn_x`](mystery_module.py).

## Tanım
- Fonksiyon: [`fn_x`](mystery_module.py)
- Dosya: [mystery_module.py](mystery_module.py)

### Matematiksel arka plan
- Discriminant: $d = b^2 - 4ac$  
- Kökler (gerçek kök varsa): $$x = \frac{-b \pm \sqrt{d}}{2a}$$

## API

### fn_x(a, b, c)
- Parametreler:
  - `a` (float): ikinci derece katsayısı
  - `b` (float): birinci derece katsayısı
  - `c` (float): sabit terim
- Dönen:
  - Eğer $d < 0$: `None`
  - Eğer $d \ge 0$: `(root1, root2)` şeklinde tuple (float, float)
- Yan etkiler: yok

## Kullanım örnekleri
```py
from mystery_module import fn_x

# İki gerçek kök
print(fn_x(1, -3, 2))   # (2.0, 1.0)

# Tekrarlı kök (d == 0)
print(fn_x(1, 2, 1))    # (-1.0, -1.0)

# Karmaşık kök -> None döner
print(fn_x(1, 0, 1))    # None
```

## Sınır durumları ve önerilen geliştirmeler
- a == 0 kontrolü eklenmeli; lineer denklem için ayrı davranış veya `ValueError` raise edilmeli.
- Karmaşık kökler için `cmath` kullanılarak kompleks kökler döndürülebilir yerine `None`.
- Tip ipuçları (type hints) ve birim testleri eklenmeli.
- Önerilen değişiklik örneği (kısa):
```py
def fn_x(a: float, b: float, c: float):
    if a == 0:
        raise ValueError("a must be non-zero for a quadratic equation")
    # use cmath if complex roots should be supported
```

## İlgili dosyalar
- [failing_calculator.py](failing_calculator.py)
- [secret_leak.py](secret_leak.py)
- [spaghetti_logic.py](spaghetti_logic.py)

## Lisans
Projeye uygun lisans ekleyin.