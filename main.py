from datetime import datetime

def hafta_kuni(sana):
    return datetime.strptime(sana, "%Y-%m-%d").strftime("%A")

sana = "2024-04-19"
print(hafta_kuni(sana))
```

```python
from datetime import datetime

def hafta_kuni(sana):
    return datetime.strptime(sana, "%Y-%m-%d").weekday()

def kuni_ismi(kuni):
    kuni_ismi = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return kuni_ismi[kuni]

sana = "2024-04-19"
print(kuni_ismi(hafta_kuni(sana)))
