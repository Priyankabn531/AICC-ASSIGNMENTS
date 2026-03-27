# ML Idea Generator

ml_ideas = {
    "College": {
        "Problem": "Predict student exam performance",
        "Input": "Study hours, attendance, previous marks",
        "Output": "Predicted final exam score"
    },

    "Healthcare": {
        "Problem": "Disease prediction",
        "Input": "Patient symptoms, age, medical history",
        "Output": "Possible disease prediction"
    },

    "Shopping": {
        "Problem": "Product recommendation system",
        "Input": "User browsing history, past purchases",
        "Output": "Recommended products"
    }
}

print("----- ML Idea Generator -----\n")

for domain, details in ml_ideas.items():
    print("Domain:", domain)
    print("Problem:", details["Problem"])
    print("Input:", details["Input"])
    print("Output:", details["Output"])
    print()
