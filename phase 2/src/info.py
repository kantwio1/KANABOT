def strn_info(rslt):
    if not rslt["rsns"]:
        return "Best strain accoding to information provided."
    sn = set()
    unique = []
    for rsn in rslt["rsns"]:
        if rsn not in sn:
            unique.append(rsn)
            sn.add(rsn)
    return "This strain was recommended because " + ", ".join(unique) + "."