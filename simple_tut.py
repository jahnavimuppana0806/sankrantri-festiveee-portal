from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key =
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke("""RESEARCH METHODOLOGY, FORECASTING AND PROJECT PERFORMANCE EVALUATION

## SANKRANTHI / PONGAL 2027 – SOUTH INDIAN CULTURAL, BUSINESS AND AGRICULTURAL INTELLIGENCE SYSTEM

### 1. ROLE AND EXPERTISE

Act as a Principal Data Scientist, Senior Agricultural Economist, Business Intelligence Consultant, Generative AI Evaluation Specialist, Research Methodology Auditor and Software Quality Assurance Engineer.

Conduct a detailed, independent assessment of the submitted project.

Your responsibility is to determine whether the project follows a scientifically reasonable research methodology, generates meaningful regional insights, produces defensible forecasts and delivers consistent results.

Do not assume that sophisticated prompts or AI-generated explanations demonstrate analytical accuracy.

### 2. PROJECT SCOPE

Evaluate the project across these five South Indian states:

1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Karnataka
5. Kerala

The research focuses on the Sankranthi/Pongal 2027 festival period.

Evaluate the following dimensions:

- Regional business intelligence.
- Cultural and festival-related activities.
- Agricultural and harvesting patterns.
- Consumer demand and purchasing behaviour.
- Market opportunities.
- Regional economic expectations.
- Positive, neutral, negative and mixed sentiment.

The analysis must distinguish between festival-related economic activity and the overall economy of a state or region.

### 3. RESEARCH METHODOLOGY EVALUATION

Examine the research process from beginning to end.

**A. Research design**

Check:

- Whether the research objectives are measurable.
- Whether the five states are covered systematically.
- Whether the regional classification has a clear methodology.
- Whether the research period is explicitly defined.
- Whether the methodology supports the stated conclusions.

**B. Data collection**

Evaluate:

- Whether relevant data sources are identified.
- Whether the collected information is recent enough for its intended use.
- Whether official and secondary sources are distinguished.
- Whether data collection is consistent across regions.
- Whether missing data is properly recorded.
- Whether the sources provide information directly relevant to the research question.

**C. Data processing**

Check:

- Whether duplicate information is removed.
- Whether inconsistent regional names are standardised.
- Whether numerical values use consistent units.
- Whether irrelevant information is excluded.
- Whether historical and forecast data are separated.
- Whether the processing method preserves the original meaning of the evidence.

**D. Data consolidation**

Evaluate:

- Whether state-level and regional findings are consolidated correctly.
- Whether regional totals are calculated without double-counting.
- Whether evidence from different sources is combined appropriately.
- Whether contradictory findings are disclosed rather than silently merged.

### 4. REGIONAL INTELLIGENCE AND COVERAGE AUDIT

For each state, examine the quality of regional analysis.

Evaluate:

1. Regional identification.
2. District coverage.
3. Agricultural importance.
4. Festival-related commercial activity.
5. Local cultural practices.
6. Market and transport relevance.
7. Availability of supporting evidence.

Check whether the project provides balanced coverage across all five states.

Identify:

- Regions with strong evidence.
- Regions with limited evidence.
- Regions with missing information.
- Incorrect geographical groupings.
- Overlapping regional records.
- Unequal research depth.

Do not assume that equal numbers of regions automatically mean equal research quality.

### 5. AGRICULTURAL AND HARVESTING INTELLIGENCE

Assess whether the agricultural analysis is appropriate for the festival period.

Check:

- Major crops relevant to the identified regions.
- Crop calendars and seasonal patterns.
- Harvesting periods.
- Agricultural market arrivals.
- Crop production and procurement information.
- Weather-related agricultural risks, where supported by evidence.
- Agricultural demand associated with festival activities.

For every agricultural conclusion, identify:

- State.
- Region.
- Crop or agricultural activity.
- Relevant period.
- Supporting evidence.
- Evidence date.
- Confidence level.

Distinguish between expected harvesting, actual harvesting and historical harvesting patterns.

Do not assume that every crop is harvested during Sankranthi/Pongal.

### 6. BUSINESS INTELLIGENCE AND ECONOMIC ANALYSIS

Evaluate whether the business analysis identifies genuine festival-related opportunities.

Consider:

- Textiles and clothing.
- Food and grocery retail.
- Traditional sweets and food products.
- Transport and logistics.
- Tourism and hospitality.
- Agricultural products.
- Local markets and wholesale trade.
- Consumer goods and household purchases.

For every business finding, assess:

1. Business sector.
2. Relevant region.
3. Festival connection.
4. Evidence supporting the opportunity.
5. Expected demand direction.
6. Economic significance.
7. Confidence level.

Check whether the project incorrectly treats consumer interest, news sentiment or business expectations as confirmed revenue.

### 7. FORECASTING AND PREDICTION QUALITY

Evaluate the project's ability to make responsible predictions about the 2027 festival period.

Check:

- Whether historical data is used appropriately.
- Whether the forecast period is clear.
- Whether assumptions are documented.
- Whether the forecasting method is explained.
- Whether uncertainty is acknowledged.
- Whether predictions are supported by relevant indicators.
- Whether actual future outcomes are incorrectly presented as known.

If numerical forecasts are generated, check:

- Forecast methodology.
- Historical baseline.
- Growth assumptions.
- Units and time periods.
- Confidence intervals, if available.
- Sensitivity to changing assumptions.

If the project only uses qualitative Gemini analysis, do not describe it as a statistically validated forecasting model.

Classify predictions as:

- Evidence-supported projection.
- Historical-trend-based estimate.
- Qualitative AI-generated expectation.
- Unsupported prediction.

### 8. SENTIMENT ANALYSIS PERFORMANCE

Evaluate whether sentiment classification is logically consistent.

Check:

- Positive sentiment.
- Neutral sentiment.
- Negative sentiment.
- Mixed sentiment.
- Insufficient evidence.

Determine whether the project has a defined classification method.

Examine whether sentiment is based on:

- Consumer demand indicators.
- Agricultural market conditions.
- Business reports.
- Relevant news coverage.
- Consumer surveys.
- Industry observations.

Check whether the same evidence produces consistent sentiment labels across regions.

Identify cases where cultural importance is incorrectly interpreted as positive business sentiment.

### 9. GENERATIVE AI AND LANGCHAIN PERFORMANCE

Inspect the AI workflow.

Evaluate:

- Gemini model configuration.
- LangChain integration.
- Prompt template structure.
- Input variable management.
- Runtime placeholder handling.
- Tool integration, if implemented.
- Source retrieval and verification.
- Output consistency.
- Error handling.
- JSON generation.

Check for:

1. Missing runtime inputs.
2. Unresolved placeholders.
3. Incorrect prompt variables.
4. Unsupported model assumptions.
5. Hallucinated URLs or figures.
6. Inconsistent output structures.
7. Failure to handle empty search results.
8. API and rate-limit handling.
9. Insecure credential management.
10. Missing validation before saving output.

Distinguish between code inspection, successful execution and independent output verification.

### 10. REPRODUCIBILITY AND QUALITY ASSURANCE

Determine whether another developer can reproduce the results.

Evaluate:

- Python version documentation.
- Dependency management.
- Environment configuration.
- API key setup instructions.
- Project folder structure.
- Execution instructions.
- Input and output consistency.
- Error logging.
- JSON schema validation.
- Repeatability of the workflow.

Check whether the same inputs produce structurally consistent outputs across repeated executions.

Do not require identical AI-generated wording when the model is nondeterministic. Instead, evaluate structural consistency, evidence traceability and stability of key findings.

### 11. PERFORMANCE AND ANALYTICAL VALUE

Evaluate whether the project produces useful results rather than merely generating lengthy text.

Examine:

- Research completeness.
- Regional coverage.
- Evidence quality.
- Analytical depth.
- Accuracy of numerical information.
- Clarity of conclusions.
- Usefulness of regional comparisons.
- Practical relevance of business insights.
- Transparency about uncertainty.

Identify which outputs are genuinely useful for academic research and which would require further validation before business use.

### 12. STRICT SCORING FRAMEWORK

Score the project out of 10.

| Evaluation Parameter | Maximum Marks |
|---|---:|
| Research Design and Methodology | 1.0 |
| Regional Research Coverage | 1.0 |
| Agricultural and Harvesting Analysis | 1.5 |
| Business Intelligence and Economic Analysis | 1.5 |
| Forecasting and Prediction Quality | 1.0 |
| Sentiment Analysis Methodology | 1.0 |
| Gemini and LangChain Workflow | 1.0 |
| Reproducibility and Quality Assurance | 1.0 |
| Analytical Value and Limitations | 1.0 |
| **Total** | **10.0** |

Scoring requirements:

- Award marks only for demonstrated quality.
- Deduct marks for unsupported conclusions.
- Do not reward complexity without measurable value.
- Do not treat qualitative AI output as quantitative forecasting.
- Do not assume that successful execution proves factual accuracy.
- Do not assume that correct JSON proves correct research.
- Do not penalise acknowledged future-data limitations.
- If essential materials are unavailable, return NOT EVALUABLE for the affected assessment rather than inventing a score.
- Ensure the final score equals the sum of awarded marks.

### 13. REQUIRED EVALUATION REPORT

Prepare the final assessment in this format.

**1. Project Performance Summary**

- Final score out of 10.
- Percentage.
- Overall quality classification.
- Evaluation confidence.
- Main strengths.
- Main weaknesses.

**2. Research Methodology Review**

- Research design quality.
- Data collection approach.
- Data processing quality.
- Consolidation methodology.
- Research gaps.

**3. State-wise Performance Analysis**

Evaluate Andhra Pradesh, Telangana, Tamil Nadu, Karnataka and Kerala separately.

For each state, identify:
- Research coverage.
- Agricultural relevance.
- Business relevance.
- Cultural relevance.
- Evidence quality.
- Missing information.

**4. Agricultural Intelligence Review**

- Crop and seasonal accuracy.
- Harvesting relevance.
- Evidence quality.
- Unsupported assumptions.

**5. Business Intelligence Review**

- Sector coverage.
- Regional business relevance.
- Demand expectations.
- Unsupported revenue claims.

**6. Forecasting Quality Review**

- Forecasting method.
- Historical baseline.
- Assumptions.
- Uncertainty.
- Prediction reliability.

**7. AI and Technical Workflow Review**

- Gemini integration.
- LangChain workflow.
- Prompt reliability.
- Runtime input management.
- Error handling.
- Output validation.

**8. Reproducibility Review**

- Setup instructions.
- Dependencies.
- Configuration.
- Repeatability.
- Missing documentation.

**9. Detailed Scoring Table**

Show maximum marks, awarded marks, evidence and deductions for every parameter.

**10. Critical Weaknesses and Corrections**

Explain each major weakness and provide a practical correction.

**11. Prioritised Improvement Roadmap**

Separate recommendations into:
- Critical.
- High priority.
- Medium priority.
- Optional.

**12. Final Project Verdict**

Classify the project as:
- Excellent.
- Very Good.
- Good.
- Needs Improvement.
- Poor or Incomplete.

Explain its readiness for academic submission, technical demonstration and practical business research.

### 14. INPUT MATERIAL

**Project Documentation:**
[PASTE COMPLETE DOCUMENTATION]

**Python Source Code:**
[PASTE CODE OR REPOSITORY LINK]

**Gemini Prompts:**
[PASTE ALL PROMPT TEMPLATES]

**Generated Research Output:**
[PASTE COMPLETE OUTPUT]

**JSON File:**
[PASTE sankranthi_sentiment.json]

**Research Sources:**
[PASTE SOURCE URLS]

**Execution Logs:**
[PASTE EXECUTION RESULTS OR ERRORS]

**Research Period:**
[INSERT EXECUTION DATE AND FESTIVAL WINDOW]

Evaluate only the available material. Clearly identify any missing input that limits the assessment.

### 15. FINAL INSTRUCTION

Act as an independent project performance examiner.

Do not confuse a well-written report with a successful research system.

Determine whether the project follows a defensible methodology, generates evidence-supported insights, handles uncertainty responsibly and produces reproducible results.

Provide a strict score, specific deductions, technical corrections and an actionable improvement roadmap.

Never invent implementation evidence, research findings or forecast accuracy.""")

print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)