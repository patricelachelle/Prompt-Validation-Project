import os
import pandas as pd

FILE_NAME = "FebruaryCaseloadWithUpdatedCases.xlsx"

if not os.path.exists(FILE_NAME):
    print(f"Error: Place '{FILE_NAME}' in your current VS Code folder.")
    exit()

print("Ingesting data matrices from local sheets...")

# Attempt to read the file
try:
    df = pd.read_excel(FILE_NAME, sheet_name=0)
except Exception as e:
    print(f"Error reading Excel file: {e}")
    exit()

# Clean up column spaces and header text
df.columns = df.columns.str.strip()
df.columns = [col.split(']')[-1].strip() if ']' in col else col for col in df.columns]

print(f"Successfully identified columns: {list(df.columns)}")

# ---- AUDIT PATHWAY A: FINANCIAL TAXONOMY VALIDATION ----
if 'Monthly Reported Income' in df.columns and 'Household Size' in df.columns:
    print("\nExecuting Financial Taxonomy Validation Engine...")
    
    def calculate_financial_truth(row):
        program = str(row.get('Benefit Program(s)', ''))
        try:
            income = float(row.get('Monthly Reported Income', 0))
            hh = int(row.get('Household Size', 1))
        except (ValueError, TypeError):
            return 'Unknown'
        
        if 'SNAP' in program or 'Supplemental' in program:
            snap_limits = {1: 1800, 2: 2400, 3: 3000, 4: 3600, 5: 4200, 6: 4800, 7: 5400, 8: 6000}
            limit = snap_limits.get(hh, 1800 if hh < 1 else 6000 + ((hh - 8) * 650))
            return 'Income Eligible' if income <= limit else 'Over Income'
        elif 'TANF' in program or 'Temporary' in program:
            tanf_limits = {1: 700, 2: 900, 3: 1100, 4: 1300, 5: 1500, 6: 1700, 7: 1900, 8: 2100}
            limit = tanf_limits.get(hh, 700 if hh < 1 else 2100 + ((hh - 8) * 200))
            return 'Income Eligible' if income <= limit else 'Over Income'
        return 'Unknown'

    df['Ground_Truth'] = df.apply(calculate_financial_truth, axis=1)
    
    target_col = 'Income Limit Status'
    if target_col in df.columns:
        df[target_col] = df[target_col].astype(str).str.strip()
        failures = df[(df[target_col] == 'Over Income') & (df['Ground_Truth'] == 'Income Eligible')]
        
        print("\n======================================================================")
        print("   ENTERPRISE AI PIPELINE AUDIT: PRODUCTION REGRESSIONS ISOLATED     ")
        print("======================================================================")
        if not failures.empty:
            print(failures[['Client Name', 'Case Number', 'Benefit Program(s)', 'Monthly Reported Income', 'Household Size', target_col, 'Ground_Truth']].to_string(index=False))
        else:
            print("No verification anomalies isolated in this data slice.")
        print("======================================================================")
    else:
        print(f"Financial columns found, but status column '{target_col}' is missing.")

# ---- AUDIT PATHWAY B: OPERATIONAL DOCUMENT WORKFLOW VALIDATION ----
elif 'Documents Received' in df.columns and 'Case Status' in df.columns:
    print("\nExecuting Operational Document Workflow Audit...")
    
    # Define an operational logic bug: Case status is stuck as "Pending" even though all required documents are received.
    df['Documents Received'] = df['Documents Received'].astype(str).str.strip().str.upper()
    df['Case Status'] = df['Case Status'].astype(str).str.strip().str.upper()
    
    # An intelligent agent should flag these as ready to process rather than leaving them idling
    stuck_cases = df[(df['Documents Received'] == 'YES') & (df['Case Status'] == 'PENDING')]
    
    print("\n======================================================================")
    print("   ENTERPRISE AI PIPELINE AUDIT: OPERATIONAL BOTTLENECK DRIFT        ")
    print("======================================================================")
    if not stuck_cases.empty:
        print(stuck_cases[['Client Name', 'Case Number', 'Benefit Program(s)', 'Case Status', 'Documents Received']].to_string(index=False))
    else:
        print("No operational classification drift detected.")
    print("======================================================================")
    print(f"Audit Complete. Flagged {len(stuck_cases)} cases idling in 'Pending' status despite complete documentation.")

else:
    print("\nUnknown data layout structure. Review file columns and sheet targets.")

print(f"\nPipeline Run Complete. Successfully parsed {len(df)} production records.")