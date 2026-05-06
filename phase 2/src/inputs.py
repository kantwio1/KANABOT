from tools import usrchce

def usrprfle():
    avoid = usrchce("Select your dislikes: ", ["paranoia", "dry mouth", "grogginess", "dry eye"])
    durate = usrchce("Select duration: ", ["short", "medium", "long", "no preference"])
    cntxt = usrchce("Select context: ", ["educational", "medical", "recreational"])
    expr = usrchce("Select your experience level: ", ["beginner", "intermediate", "advanced"])
    goal = usrchce("Select goals: ", ["focus", "mood support", "pain relief", "relaxation", "sleep"])
    mthd = usrchce("What's your preferred method?", ["edible", "smoking", "vaping", "topical", "tincture", "no preference"])
    onst = usrchce("How fast do you want to feel the effects?", ["fast", "medium", "slow", "no preference"])
    return{
        "avoid": avoid,
        "durate": durate,
        "cntxt": cntxt,
        "expr": expr,
        "goal": goal,
        "mthd":mthd,
        "onst": onst
    }


