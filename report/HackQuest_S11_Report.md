# TCS HackQuest Season 11 - Round 1 Report

**Candidate:** Siddharam Kashinath Sutar  
**Date:** 2026-12-05  
**Evidence Log:** [challenge1_commands.log](evidence/challenge1_commands.log)

---

## Summary

| Challenge Name | Points | Status | Flag |
| :--- | :---: | :---: | :--- |
| Identity Leak | 100 | Solved | `HQ11{519f2daf789c6e56fdb99131edf7a9d3}` |
| Challenge 2: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 3: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 4: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 5: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 6: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 7: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 8: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 9: [Name] | [Points] | Pending | `[FLAG]` |
| Challenge 10: [Name] | [Points] | Pending | `[FLAG]` |

---

## Challenge 1: Identity Leak (100 points)

### Objective
Analyze the provided X.509 certificate and private key PEM files in `identity_leak_3a3dd6c5D1/` to locate the hidden flag in the format `HQ11{...}`.

### Files Provided
- `identity_leak_3a3dd6c5D1/cert_3a3dd6c5D1.pem` (591 bytes)
- `identity_leak_3a3dd6c5D1/key_3a3dd6c5D1.pem` (241 bytes)

### Tools Used
- PowerShell (`Get-ChildItem`, `Get-Content`)
- Windows Certificate Utility (`certutil -dump`)
- Python 3 (`base64` module)

### Step-by-Step Methodology
1. **List the challenge directory contents** to verify filenames and sizes:
   ```powershell
   Get-ChildItem identity_leak_3a3dd6c5D1
   ```
2. **Inspect the raw PEM files** to check for extra comments, trailing text, or multiple PEM blocks, and to check whether the private key is encrypted:
   ```powershell
   Get-Content identity_leak_3a3dd6c5D1\cert_3a3dd6c5D1.pem
   Get-Content identity_leak_3a3dd6c5D1\key_3a3dd6c5D1.pem
   ```
3. **Decode the X.509 certificate** to inspect Subject, Issuer, validity dates, serial number, public key parameters, and extensions:
   ```powershell
   certutil -dump identity_leak_3a3dd6c5D1\cert_3a3dd6c5D1.pem
   ```
4. **Base64-decode the suspicious `Netscape Comment` extension value** discovered in the certificate dump:
   ```powershell
   python -c "import base64; print(base64.b64decode('SFExMXs1MTlmMmRhZjc4OWM2ZTU2ZmRiOTkxMzFlZGY3YTlkM30=').decode('utf-8'))"
   ```

*(All commands and their full timestamped outputs are recorded in `report/evidence/challenge1_commands.log`.)*

### Findings
- `cert_3a3dd6c5D1.pem` is a self-signed Version 3 X.509 certificate (`Issuer` and `Subject` both `CN=auth.hackquest.local`), using `sha256ECDSA` (`1.2.840.10045.4.3.2`) and an ECDSA P-256 (`1.2.840.10045.3.1.7`) 256-bit public key, valid from `05-12-2026 11:43 AM` to `05-12-2027 11:43 AM`, with serial number `1a94d82dbd4e14a8f3b72817173c2bac338e4538`.
- The certificate contains a single extension: `Netscape Comment` (`OID 2.16.840.1.113730.1.13`, length 36) holding the Base64-encoded string `SFExMXs1MTlmMmRhZjc4OWM2ZTU2ZmRiOTkxMzFlZGY3YTlkM30=`.
- Decoding this Base64 string reveals the flag: `HQ11{519f2daf789c6e56fdb99131edf7a9d3}`.
- `key_3a3dd6c5D1.pem` is an unencrypted PKCS#8 private key (`-----BEGIN PRIVATE KEY-----`) corresponding to the certificate's ECDSA P-256 public key.

### Flag
`HQ11{519f2daf789c6e56fdb99131edf7a9d3}`

### Root Cause / Security Impact
- **Sensitive data exposure in certificate metadata:** Embedding sensitive tokens or identifiers inside X.509 extensions (such as `Netscape Comment`) leaks them to anyone who receives the public certificate, as certificates are public by design and Base64 provides encoding rather than confidentiality.
- **Unprotected private key distribution:** Shipping an unencrypted private key alongside its certificate allows anyone with access to the bundle to impersonate `CN=auth.hackquest.local`, decrypt or sign traffic, and forge trusted assertions.

### Remediation
- Strip non-essential comments and custom metadata (such as `Netscape Comment`) from issued certificates.
- Review all X.509 extensions and Subject/Issuer fields in CI/CD or PKI issuance pipelines before publishing or distributing certificates.
- Never distribute private keys alongside public certificates; store private keys in a secure vault or HSM, and enforce passphrase/PKCS#8 encryption when keys must be exported.

### Screenshots
1. [INSERT SCREENSHOT: Files in Explorer]
2. [INSERT SCREENSHOT: certutil output showing the Netscape Comment]
3. [INSERT SCREENSHOT: Base64 decode output with the flag]
4. [INSERT SCREENSHOT: HackQuest flag validation success message]
5. [INSERT SCREENSHOT: Dashboard showing Identity Leak as Solved]

---

## Challenge 2: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 3: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 4: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 5: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 6: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 7: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 8: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 9: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]

---

## Challenge 10: [Challenge Name] ([Points] points)

### Objective
[Describe the challenge objective.]

### Steps
1. [Step 1]
2. [Step 2]

### Findings
- [Finding 1]

### Flag
`[HQ11{...}]`

### Screenshots
1. [INSERT SCREENSHOT: Description]
