import pandas as pandas
from mtds import rcmndmthds
from fltrs import fltr
from scoreguide import strnscre

def rcmnd(prfle):
    strndta = pandas.read_csv("data/strains.csv")
    bstmthds = rcmndmthds(prfle)
    fltrd = fltr(strndta, prfle, bstmthds)
    if fltrd.empty:
        fltrd = strndta.copy()

        if prfle["expr"] == "beginner":
            fltrd = fltrd[fltrd["thc"] <= 20]
    rslts = []

    for _, strn in fltrd.iterrows():
        scre, rsns = strnscre(strn, prfle)
        rslts.append({
            "name": strn["name"],
            "type": strn["type"],
            "thc": strn["thc"],
            "cbd": strn["cbd"],
            "mthd": strn["method"],
            "scre": scre,
            "rsns": rsns 
        })
    rslts.sort(key=lambda x: x["scre"], reverse=True)
    return bstmthds, rslts[:5]