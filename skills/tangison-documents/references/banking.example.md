# Banking Private Template (Example Only)

Copy this template to `.tangison-private/banking.private.md` (which is excluded by `.gitignore`) and fill in verified figures from the current official bank confirmation letter before rendering payment documents.

Never commit live account numbers, branch codes, or SWIFT/eWallet credentials into Git.

```markdown
# Tangison Private Banking Details

- **Bank:** <BANK_NAME>
- **Account Name:** TANGISON TECHNOLOGIES CC
- **Account Type:** <ACCOUNT_TYPE>
- **Account Number:** <ACCOUNT_NUMBER>
- **Branch Name:** <BRANCH_NAME>
- **Branch Code:** <BRANCH_CODE>
- **SWIFT / BIC:** <SWIFT_BIC>
- **Payment Reference Rule:** <DOC_NUMBER> + <CLIENT_NAME>
```
