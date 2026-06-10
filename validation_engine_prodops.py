import os
import pandas as pd

print("======================================================================")
print("       PRODUCT OPERATIONS AI PROMPT INTERACTION & VALIDATION ENGINE    ")
print("======================================================================")

# 1. Simulate the ProdOps Golden Dataset (User Bug Reports)
bug_data = {
    "Ticket_ID": ["T001", "T002", "T003", "T004", "T005"],
    "User_Submission": [
        "The app completely freezes and crashes when I tap the checkout button.",
        "I am trying to update my profile picture but the upload button is greyed out.",
        "CRITICAL: Dark mode text is slightly hard to read in the settings menu.",
        "Security issue: Other users can see my private photo albums without permission.",
        "The button padding on the homepage looks pixelated on iOS 17."
    ],
    "Baseline_Model_Category": ["UI_Layout", "Feature_Bug", "High_Severity_Crash", "General_Feedback", "UI_Layout"],
    "Baseline_Model_Severity": ["Low", "Medium", "High", "Low", "Low"]
}

df = pd.DataFrame(bug_data)

# 2. Define the True Production Taxonomy Rules
def evaluate_prodops_ground_truth(row):
    text = str(row['User_Submission']).lower()
    
    # Severity & Categorization Logic Matrix
    if "security" in text or "private" in text or "permission" in text:
        return "Privacy_Security_Vulnerability", "Critical"
    elif "freeze" in text or "crash" in text or "closes" in text:
        return "Core_App_Stability", "High"
    elif "button" in text or "upload" in text:
        return "Functional_Feature_Bug", "Medium"
    elif "padding" in text or "pixelated" in text or "dark mode" in text:
        return "UI_UX_Surface_Defect", "Low"
    
    return "Uncategorized", "Low"

# Run the Ground Truth Evaluation Harness
truths = df.apply(evaluate_prodops_ground_truth, axis=1)
df['Ground_Truth_Category'] = [t[0] for t in truths]
df['Ground_Truth_Severity'] = [t[1] for t in truths]

# 3. Isolate Systematic Model Failures & Boundary Drift
category_failures = df[df['Baseline_Model_Category'] != df['Ground_Truth_Category']]

print("\n[!] CRITICAL LOGICAL DRIFT DETECTED IN PRODOPS AUTOMATION QUEUE:")
print("----------------------------------------------------------------------")
for idx, row in category_failures.iterrows():
    print(f"Ticket: {row['Ticket_ID']} | User Text: '{row['User_Submission'][:40]}...'")
    print(f" -> Model Output:  [{row['Baseline_Model_Category']}] Severity: [{row['Baseline_Model_Severity']}]")
    print(f" -> Ground Truth:  [{row['Ground_Truth_Category']}] Severity: [{row['Ground_Truth_Severity']}]\n")

print("----------------------------------------------------------------------")
print(f"Analysis Concluded. Isolated {len(category_failures)} taxonomy allocation anomalies.")