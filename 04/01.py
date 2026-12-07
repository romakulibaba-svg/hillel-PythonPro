import re

phone_numbers = (
    "0964567654",
    "38 0976787654",
    "+380506780098",
    "096-456-76-54",
    "096 456 76 54",
    "(+38)0506780098",
    "44555",
    "196 4567654",
    "9964567654",
    "0864567654",
    "480976787654",
    "361976787654",
    "09645676544",
    "380976787654456",
    "+0964567654",
    "(+38)020-373-12-21",
    "(+37)0506780098",
)


country_code = r"(?:\+?38|\(\+?38\))?"  
sep = r"[ -]?"                         
operator = r"0[569]\d"                  
part_1 = r"\d{3}"                      
part_2 = r"\d{2}"                      
part_3 = r"\d{2}"                       

pattern = rf"^{country_code}{sep}{operator}{sep}{part_1}{sep}{part_2}{sep}{part_3}$"

for number in phone_numbers:
    if re.fullmatch(pattern, number):
        print(f'Number "{number}" is correct')
    else:
        print(f'Number "{number}" is not correct')