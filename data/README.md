# Data

The datasets are not redistributed in this repository. Download them from their original sources and place them in this folder.

| Case | Dataset | Source | File to place here |
|---|---|---|---|
| A | E-Commerce Shipping Data ("Customer Analytics"), prachi13 | https://www.kaggle.com/datasets/prachi13/customer-analytics | `Train.csv` |
| B | DataCo Smart Supply Chain for Big Data Analysis, Constante, Silva, & Pereira (2019), Version 5 | https://doi.org/10.17632/8gx2fvg2k6.5 | `DataCoSupplyChainDataset.csv` |

Notes

- Case A uses all 10,999 records of the Kaggle file (v1.3). Versions 1.0 to 1.2 used records with `ID <= 8999`; reproduce them with `--max-id 8999`. Records with ID above 8,999 contain no discount above 10 and have a lower late rate, so the two samples give different results.
- In Case A, `Reached.on.Time_Y.N = 1` means the shipment was **late**.
- The DataCo file is read with `latin-1` encoding.
