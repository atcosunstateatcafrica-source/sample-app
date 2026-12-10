# Vendor and processor register

Sample register for the GAD sample app. Every vendor that handles personal data has a **data processing agreement (DPA)** on file.

| Vendor | What they do | Personal data | DPA status | Signed on | Data location |
|--------|--------------|---------------|------------|-----------|---------------|
| Paystack | Card payments | Card tokens, names, emails | Signed and in effect | 2026-01-15 | Nigeria |
| Example KYC Ltd | BVN and NIN checks | BVN, NIN, names | Signed and in effect | 2026-02-03 | Nigeria |
| Example Cloud | Hosting and backups | All customer data | Signed and in effect | 2025-11-20 | EU (Ireland) |
| Example Mail | Transactional email | Emails, names | Signed and in effect | 2026-03-08 | EU |

## Rules
- No vendor gets personal data until its DPA is executed (countersigned by both sides).
- Subprocessors are listed in each vendor's DPA and reviewed once a year.
- Vendors outside Nigeria also need a lawful transfer basis (NDPA ss.41-43), recorded in the DPA.
