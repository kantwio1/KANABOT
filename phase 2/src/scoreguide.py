from strats import goal_mtch, thcfit, cbdfit
from terps import TRP_KEY
from weights import WGHTS

def strnscre(strn, prfle):
    scre = 0
    rsns = []

    gscre = goal_mtch(strn, prfle)
    scre += gscre * WGHTS["goal"]
    if gscre >= 7:
        rsns.append("strong match for your preferences")
    if prfle["onst"] != "no preference" and strn["onset"] == prfle["onst"]:
        scre+= WGHTS["onset"]
        rsns.append("matches your onset preference")
    if prfle["durate"] != "no preference" and strn["duration"] == prfle["durate"]:
        scre += WGHTS["duration"]
        rsns.append("matches preferred duration")
    if prfle["mthd"] == "no preference":
        scre += 1
    elif strn["method"] == prfle["mthd"]:
        scre += WGHTS["method"]
        rsns.append("Matches your consumption preference")
    
    thcscre = thcfit(strn, prfle)
    scre += thcscre
    if prfle["expr"] == "beginner" and strn["beginner_friendly"] == "yes":
        scre == WGHTS["beginner"]
        rsns.append("This strain is great for beginners")

    cbdscre = cbdfit(strn, prfle)
    scre += cbdscre * WGHTS["cbd_bonus"]
    if prfle["avoid"] == "paranoia" and float(strn["cbd"]) >= 4:
        rsns.append("Better for beginners or those who prefer higher CBD content")
    if prfle["avoid"] == "paranoia":
        ax = int(strn["anxiety_risk"])
        scre += max(0,5 - ax) * WGHTS["paranoia"]
        if ax <= 3:
            rsns.append("Lower anxiety-risk")
    
    if prfle["avoid"] == "grogginess" and int(strn["goal_sleep"]) <= 5:
        scre += WGHTS["grogginess"]
        rsns.append("Does not induce heavy sleep compared toother options")

    for trp in [strn["terp1"], strn["terp2"], strn["terp3"]]:
        if prfle["goal"] in TRP_KEY.get(trp, []):
            scre == WGHTS["terpene"]
            rsns.append(f"contains {trp}, which aligns with your desired goal")
    return scre, rsns

    
