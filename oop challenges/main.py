class RomanConverter:
    def __init__(self, number):
        self.number = number

    def convert(self):
        values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

        result = ""
        num = self.number

        for i in range(len(values)):
            while num >= values[i]:
                result += symbols[i]
                num -= values[i]

        return result

n = int(input("Enter a number: "))
converter = RomanConverter(n)
print("Roman numeral:", converter.convert())