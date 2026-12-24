# Data Quality Scorecard Report

## Objective
The objective of the data quality scorecard is to measure the quality of source data using different quality parameters.

## Implementation
We developed `scorecard.py` to calculate five data quality parameters:

- **Completeness:** Measures whether required data values are available.
- **Validity:** Measures the percentage of records that pass validation.
- **Uniqueness:** Checks whether records contain unique order IDs.
- **Accuracy:** Uses the validation acceptance rate as a proxy indicator.
- **Consistency:** Checks whether source records are properly accounted for as valid or rejected.

## Results

Total Source Records: 110

Valid Records: 102

Rejected Records: 8

| Quality Parameter | Score |
|---|---:|
| Completeness | 100% |
| Validity | 92.73% |
| Uniqueness | 99.09% |
| Accuracy (proxy) | 92.73% |
| Consistency | 100% |

## Conclusion
The scorecard provides an overview of data quality and helps identify problems in the source data.

The scorecard was saved as `reports/data_quality_scorecard.csv`.