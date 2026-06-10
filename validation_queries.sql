-- Enterprise AI Validation Framework: Cross-Queue Accuracy Analysis
WITH EvaluationMatrix AS (
    SELECT 
        Queue_Type,
        Case_Number,
        Benefit_Program,
        Monthly_Income,
        Household_Size,
        Current_Model_Output,
        CASE 
            WHEN Benefit_Program = 'SNAP' AND Monthly_Income <= 3600 AND Household_Size = 4 THEN 'Income Eligible'
            WHEN Benefit_Program = 'SNAP' AND Monthly_Income <= 4800 AND Household_Size = 6 THEN 'Income Eligible'
            WHEN Benefit_Program = 'TANF' AND Monthly_Income <= 1100 AND Household_Size = 3 THEN 'Income Eligible'
            ELSE 'Over Income'
        END AS Ground_Truth
    FROM automated_caseload_logs
)
SELECT 
    Queue_Type,
    COUNT(Case_Number) AS Total_Cases_Evaluated,
    SUM(CASE WHEN Current_Model_Output <> Ground_Truth THEN 1 ELSE 0 END) AS Systematic_Failures,
    ROUND(100.0 * SUM(CASE WHEN Current_Model_Output = Ground_Truth THEN 1 ELSE 0 END) / COUNT(Case_Number), 2) || '%' AS Model_Accuracy_Rate
FROM EvaluationMatrix
GROUP BY Queue_Type
ORDER BY Systematic_Failures DESC;

-- ProdOps AI Triage Model: Systematic Error Distribution & Classification Accuracy Analysis
WITH EvaluationSummary AS (
    SELECT 
        Ticket_ID,
        Baseline_Model_Category,
        Ground_Truth_Category,
        CASE WHEN Baseline_Model_Category = Ground_Truth_Category THEN 1 ELSE 0 END AS Is_Correct,
        -- Track severe safety/security drops specifically (Downstream Regression)
        CASE WHEN Ground_Truth_Category = 'Privacy_Security_Vulnerability' AND Baseline_Model_Category <> 'Privacy_Security_Vulnerability' THEN 1 ELSE 0 END AS Critical_Security_Miss
    FROM prodops_triage_logs
)
SELECT 
    Ground_Truth_Category AS Expected_Taxonomy_Target,
    COUNT(Ticket_ID) AS Total_Tickets_Reviewed,
    SUM(Critical_Security_Miss) AS Critical_Escalation_Failures,
    ROUND(100.0 * SUM(Is_Correct) / COUNT(Ticket_ID), 2) || '%' AS Model_Accuracy_Threshold
FROM EvaluationSummary
GROUP BY Ground_Truth_Category
ORDER BY Total_Tickets_Reviewed DESC;