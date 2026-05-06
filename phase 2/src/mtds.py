import pandas as pd

def rcmndmthds(prfle):
    dsgmthd = pd.read_csv("data/methods.csv")
    rslts = []
    for _, r in dsgmthd.iterrows():
        scre = 0
        rsns = []
        if prfle["onst"] != "no preference" and r["onset"] == prfle["onst"]:
            scre += 3
            rsns.append("matches your onset time preference")
        if prfle["durate"] !=  "no preference" and r["duration"] == prfle["durate"]:
            scre += 3
            rsns.append("You'll feel the effects as long as you wanted!")
        if prfle["mthd"] != "no preference" and r["method"] == prfle["mthd"]:
            scre += 4
            rsns.append("matches your preffered method of indulgence")
        if prfle["goal"] == "sleep" and r["method"] in ["edible", "tincture"]:
            scre += 1
        if prfle["goal"] == "focus" and r["method"] in ["vaping", "tincture"]:
            scre += 1
        rslts.append({
            "mthd": r["method"],
            "scre": scre,
            "dscrptn": r["description"],
            "caution": r["caution"],
            "rsns": rsns 
        })
    rslts.sort(key=lambda x: x["scre"], reverse=True)
    return rslts[:2]