import math
import random
from datetime import datetime
import os
import sys

son = 25
ildiz = math.sqrt(son)
print("1. Kvadrat ildiz (25):", ildiz)

mevalar = ["olma", "banan", "uzum", "anor"]
tasodifiy_meva = random.choice(mevalar)
print("\n2. Tasodifiy meva:", tasodifiy_meva)

tugilgan_sana_str = input("\n3. Tug'ilgan sanangizni kiriting (YYYY-MM-DD): ")
tugilgan_sana = datetime.strptime(tugilgan_sana_str, "%Y-%m-%d")
bugun = datetime.today()
yosh = bugun.year - tugilgan_sana.year - ((bugun.month, bugun.day) < (tugilgan_sana.month, tugilgan_sana.day))
print("Sizning yoshingiz:", yosh)

papka_nomi = "yangi_papka"
if not os.path.exists(papka_nomi):
    os.mkdir(papka_nomi)
    print("\n4. Papka yaratildi:", papka_nomi)
else:
    print("\n4. Papka mavjud:", papka_nomi)

print("\n5. Python versiyasi:", sys.version)