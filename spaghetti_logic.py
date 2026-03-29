from typing import Iterable, List, Sequence


def calculate_totals(values: Iterable[float], multiplier: float = 1.15) -> List[float]:
    """
    Saf fonksiyon: verilen sayılara multiplier uygulayıp sonuç listesini döner.
    Yan etki yok.
    """
    return [float(v) * multiplier for v in values]


def format_total(value: float) -> str:
    """Tek bir toplamı kullanıcıya gösterime uygun string'e çevirir."""
    return f"Total: {value:.2f}"


def log_results(results: Sequence[float], path: str = "log.txt") -> None:
    """Sonuç listesini dosyaya ekler (append)."""
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{list(results)}\n")


def process_data(
    data: Iterable[float],
    multiplier: float = 1.15,
    *,
    printer: callable = print,
    logger_path: str = "log.txt"
) -> List[float]:
    """
    Ana fonksiyon: hesaplama, çıktı gösterme ve loglama işlerini koordine eder.
    - Hesaplamalar saf fonksiyonlarla yapılır.
    - Yan etkiler (print, file write) bağımlılık olarak izole edilmiştir.
    """
    totals = calculate_totals(data, multiplier)
    for t in totals:
        printer(format_total(t))
    log_results(totals, path=logger_path)
    return totals


__all__ = ["calculate_totals", "format_total", "log_results", "process_data"]
