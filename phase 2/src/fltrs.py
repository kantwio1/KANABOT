def fltr(strndta, prfle, mthds):
    grnlt = [m["mthd"] for m in mthds]
    fltrd= strndta[strndta["method"].isin(grnlt)]
    if prfle["expr"] == "beginner":
        fltrd = fltrd[fltrd["thc"] <= 20]
    if prfle["avoid"] == "lung irritation":
        fltrd = fltrd[~fltrd["method"].isin(["smoking", "vaping"])]
    if prfle["mthd"] != "no preference":
        spcfc = fltrd[fltrd["method"] == prfle["mthd"]]
        if not spcfc.empty:
            fltrd = spcfc
    return fltrd

    