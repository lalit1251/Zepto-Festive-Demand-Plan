# AI-Assisted Workflow Log

## 1. Exact Prompt

### Task
Draft the Context, Insight and Recommendation sections of a decision memo for the Zepto Festive Demand Plan.

### Context
The analysis uses verified SQL, Python and spreadsheet results from a simulated 20-SKU dataset. The focus list contains eight SKUs.

Verified results:
- Total planned weekly units: 33,656
- Total committed weekly units: 33,170
- Overall shortfall: 486 units
- Festive stock-out incidence: 22.50%
- Regular stock-out incidence: 6.01%
- Five focus SKUs need top-ups: 17, 13, 11, 19 and 1
- Total focus-SKU top-up: 2,117 units
- Covered SKUs: 20, 6 and 10
- Hold-back category gaps: Dry Fruits & Gifting -3.37%, Pooja & Decor -2.77%, Snacks & Beverages -1.15%, Sweets & Mithai +2.12%
- No focus SKU has a Review shape flag.
- SKU 19 has the largest mean–median gap: 52.67, approximately 0.43 times its standard deviation.

### Constraints
Use only the supplied figures. Do not recalculate values, invent causes, exaggerate findings or claim certainty about future demand. Clearly identify the benchmark for every comparison. Keep the first four memo sections within 250 words combined. Recommendations must start with action verbs and include an owner role and due date. State "cause unknown" where the data does not establish a cause.

### Format
Write concise sections titled Headline, Context, Insight and Recommendation, followed by a separate Limitations section with at least three specific limitations.

## 2. First-Draft Problems and Prompt Improvements

### Problem 1: Unclear comparison benchmarks
The first draft did not consistently identify whether quantities were compared with planned units or committed units.

**Prompt improvement:** Added the instruction: "Clearly identify the benchmark for every comparison, such as committed weekly units versus planned weekly units."

### Problem 2: Unsupported explanation of differences
The first draft risked presenting historical category differences as proof of forecasting accuracy or assigning causes not established by the dataset.

**Prompt improvement:** Added: "Do not invent causes or claim that historical hold-back differences prove future accuracy. State 'cause unknown' wherever the data does not establish a cause."

### Problem 3: Recommendations lacked accountability
The initial recommendations did not consistently specify responsible roles and deadlines.

**Prompt improvement:** Added: "Every recommendation must start with an action verb and identify an owner role and a due date."

## 3. Validation Note

- **Title:** Zepto Festive Demand Plan — SQL, Python & Spreadsheet Stocking-Risk Review.
- **Sources:** Project brief, SQL query outputs, `python_check_output.txt`, `sku_plan.csv`, `focus_weeks.csv` and the completed Excel workbook.
- **AI usage:** AI assisted with drafting and improving the decision memo and documenting the workflow.
- **Manual checks performed:** Checked SQL and Python agreement, verified the eight focus SKUs, reviewed all eight reconciliation results, checked cover probabilities and statuses, and confirmed the total top-up requirement of 2,117 units.
- **Changes made:** Clarified comparison benchmarks, removed unsupported causal explanations, added owner roles and deadlines, and included specific analysis limitations.
- **Analysis limits:** The data is simulated; historical patterns may not predict future demand; normal-distribution assumptions may not fully describe demand; supplier capacity and live inventory are not included; causes of category-level differences are unknown.