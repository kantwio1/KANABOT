def goal_mtch(strn, prfle):
        key = f"goal_{prfle['goal'].replace(' ', '_')}"
        return int(strn[key])
def thcfit(strn,prfle):
        thc = float(strn["thc"])
        
        if prfle["expr"] == "beginner":
            if thc <= 10:
                    return 5
            if thc <= 15:
                    return 3
            if thc <= 20:
                    return 1
            return -3
        if prfle["expr"] == "intermediate":
            if thc <= 10:
                    return 2
            if thc <= 20:
                    return 4
            return 1
        return 3
def cbdfit(strn,prfle):
        cbd = float(strn["cbd"])
        
        if prfle["avoid"] == "paranoia":
            if cbd >= 8:
                    return 4
            if cbd >= 4:
                    return 3
            return 0
        
        return 0
       