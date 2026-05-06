def grdrls(prfle):
    cautions = []
    cautions.append("KANABOT is strictly for educational purposes and is unable to diagnose or dose users. Contact your local dispensary, cannabis experts, or a doctor for explicit and sound health advice.")

    if prfle["expr"] == "beginner":
        cautions.append("Try to avoid products with high-THC content.")
    
    if prfle["avoid"] == ["dry mouth", "dry eye"]:
        cautions.append("Please be aware that some products might still cause these sypmtoms to occur")
    
    if prfle["avoid"] == ["lung irritation"]:
        cautions.append("Avoid methods such as smoking or vaping.")

    if prfle["avoid"] == "paranoia":
        cautions.append("Look into strains that have lower THC and higher CBD content")
    return cautions