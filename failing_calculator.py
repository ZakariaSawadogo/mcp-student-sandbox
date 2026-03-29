def average_ratios(numbers):
    # Sıfırlardan kaçın: sadece sıfır olmayan değerlerle çalış
    non_zero = [n for n in numbers if n != 0]
    if not non_zero:
        return 0.0  # veya tercih ediyorsanız None / raise ValueError
    total = sum(100.0 / n for n in non_zero)
    return total / len(non_zero)

print(average_ratios([10, 5, 0]))
