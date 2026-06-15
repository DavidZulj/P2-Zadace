import re

pattern_email = r"^[a-z]+\.[a-z]+@fpmoz\.sum\.ba$"

s = input("Unesi e-mail: ")
print("Validan" if re.match(pattern_email, s) else "Nevalidan")

import re

pattern_eduid = r"^[a-z]+\.[a-z]+[0-9]*@sum\.ba$"

s = input("Unesi eduId: ")
print("Validan" if re.match(pattern_eduid, s) else "Nevalidan")
