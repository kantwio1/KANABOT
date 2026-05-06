from inputs import usrprfle
from guardrails import grdrls
from recommendations import rcmnd
from info import strn_info
from tools import prntlst, prntsctn

def main():
    print("I'm KANNABOT (> <)...Let's find you a strain!\n")

    prfle = usrprfle()
    cautions = grdrls(prfle)
    mthds, rslts = rcmnd(prfle)

    prntsctn("For Your Safety")
    prntlst(cautions)

    prntsctn("Best Methods for You")
    for i, m in enumerate(mthds, 1):
        print(f"\n{i}. {m['mthd']} (score: {m['scre']})")
        print(m["dscrptn"])
        print("Caution:", m["caution"])
    prntsctn("Top Strain Matches")
    if not rslts:
        print("No strains matched preferences you chose.")
    for i, r in enumerate(rslts, 1):
        print(f"\n{i}. {r['name']} ({r['type']})")
        print(f"THC: {r['thc']} | CBD: {r['cbd']} ")
        print(f"Method: {r['mthd']}")
        print(f"Score: {r['scre']}")
        print(strn_info(r))
if __name__ == "__main__":
    main()
