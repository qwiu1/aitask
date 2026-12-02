def count_vowels(text: str) -> int:
    """Повертає кількість голосних літер (українських і англійських) у рядку."""
    vowels = set("аеєиіїоуюяaeiou")
    return sum(1 for char in text.lower() if char in vowels)


if __name__ == "__main__":
    samples = [
        "Привітики",
        "Перевірочка",
        "Програмування",
        "абвгд",
    ]
    for sample in samples:
        print(f"'{sample}' -> голосних: {count_vowels(sample)}, ")