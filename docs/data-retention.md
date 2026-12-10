# Data retention schedule

Sample policy for the GAD sample app. Replace the periods with the ones your legal team sets.

Each category of data has a **retention period**. When it ends, the data is **deleted** (or irreversibly anonymised) by a scheduled purge job.

| Data category | Retention period | At the end |
|---------------|------------------|-----------|
| Customer KYC records (BVN, NIN, ID documents) | 5 years after the account closes | Deleted |
| Transaction records | 7 years | Deleted |
| Card tokens | 13 months after last use | Deleted |
| Application logs | 90 days | Purged |
| Support tickets | 2 years | Anonymised |
| Marketing consent records | 3 years after consent is withdrawn | Deleted |

## How deletion works
- A nightly job finds records past their retention period and erases them, including from backups when those backups expire (30 days).
- Erasure requests from customers are handled within one month, unless a law requires us to keep the record.
- Every purge run is recorded in the audit log.
