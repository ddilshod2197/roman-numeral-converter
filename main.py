def sonni_rim_raqamga(son):
    rim_raqamlari = {
        1: 'I', 4: 'IV', 5: 'V', 9: 'IX', 10: 'X', 40: 'XL', 50: 'L', 90: 'XC', 100: 'C',
        400: 'CD', 500: 'D', 900: 'CM', 1000: 'M'
    }
    son = abs(son)
    result = ''
    for key in sorted(rim_raqamlari.keys(), reverse=True):
        while son >= key:
            son -= key
            result += rim_raqamlari[key]
    return result

print(sonni_rim_raqamga(2023))  # Output: MMXXIII
