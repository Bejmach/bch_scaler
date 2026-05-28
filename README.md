# bch_scaler

## Transision from Krita 5.X to 6.X
Open bch_scaler located in pykrita directory (you can find exact directory [here](https://scripting.krita.org/lessons/plugins-create)), and change line

``` python
from PyQt5 import QtCore
```

to

``` python
from PyQt6 import QtCore
```

I will push that change to main, if krita will stabilize version 6.X
