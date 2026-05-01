"""Calculate birth year"""

import datetime

birth_year = int(input("Enter your birth year? "))
current_year = datetime.datetime.now().year
print(f"Age: {current_year - birth_year}")
