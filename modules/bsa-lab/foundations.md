# BSA data foundations

The Bank Secrecy Act is a US regulatory framework for reporting and recordkeeping. A Suspicious Activity Report (SAR) records a reported suspicion, not an adjudicated crime. A Currency Transaction Report (CTR) records qualifying currency activity, not suspicion by itself. Currency here refers to cash or coin, not all payments or wires. FinCEN describes the general rule for known same-person cash-in or cash-out over $10,000 during one business day; actual filing rules, exceptions and roles require applicable official guidance. Our fixtures simplify the rule and do not make filing decisions.

A SAR combines structured fields with unstructured narrative and may refer to multiple subjects, categories and transactions. Filing date differs from activity date. Reports can overlap; do not sum reported amounts as unique transaction volume. Public statistics describe filing counts rather than unique crimes or people. Actual SARs are confidential and must not be placed in public repositories or unapproved tools.

```mermaid
flowchart TD
 A[Underlying financial records] --> B[Authorized review]
 B --> C[Report]
 C --> D[Structured fields]
 C --> E[Narrative]
 D --> F[Link and corroborate]
 E --> F
 A --> F
 F --> G[Assessment with limitations]
```

## Exercise
Compare grain and keys across the BSA data dictionary. Explain why a wire is not automatically a CTR, why our earlier $5,000 practice rule is not a reporting threshold, why filing counts differ from subject counts, and why a report does not establish guilt.

## References
- Financial Crimes Enforcement Network. (n.d.). [FinCEN year in review](https://www.fincen.gov/about-fincen/fincen-year-review).
- Financial Crimes Enforcement Network. (n.d.). [Frequently asked questions regarding the FinCEN currency transaction report](https://www.fincen.gov/resources/frequently-asked-questions-regarding-fincen-currency-transaction-report-ctr).
- Financial Crimes Enforcement Network. (n.d.). [SAR confidentiality requirements and information sharing](https://www.fincen.gov/resources/sar/sar-confidentiality/).
- Financial Crimes Enforcement Network. (n.d.). [SAR narrative writing best practices](https://www.fincen.gov/resources/sar/sar-narratives-best-practices/).

Educational only; consult authorized compliance personnel and current requirements for actual filings.