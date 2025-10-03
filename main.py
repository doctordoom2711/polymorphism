class RomanNumerals:
    def __init__(self):
        self.romam_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'),
            (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'),
            (4, 'IV'), (1, 'I')

        ]

    def to_roman(self, num):
        res = ''
        for value, symbol in self.romam_map:
            while num >= value:
                res += symbol
                num -= value
        return res

number = int(input("Enter the number to convert to roman: "))
conveter = RomanNumerals()
print("Roman numeral: ", conveter.to_roman(number))
