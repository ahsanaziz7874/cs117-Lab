# CS-117 Open-Ended Lab: Campus Computer Lab Help Desk

Name: Ahsan    Class: 2K26-CS16

## 1. Design and reasons
- **Web page:** one plain HTML page and one stylesheet. Users only need reporting instructions, so no framework or server code is needed.
- **Data:** a single `devices` table, with `device_id` as primary key so an ID cannot repeat.
- **Program:** one loop adds file sizes, one function rejects invalid input, and `if` statements check whether the backup fits. My own feature is multiple backup copies.

## 2. Browser evidence
**200 (page loaded):**

[INSERT SCREENSHOT: Network panel, localhost, status 200]

**404 (missing resource):**

[INSERT SCREENSHOT: Network panel, missing-logo.png, status 404]

The 404 was caused on purpose by linking to `missing-logo.png`, which does not exist. The server is not down: it received the request and replied "not found". If it were down, the browser could not connect and there would be no HTTP status at all.

## 3. Data cleaning and query results
| Problem | Decision |
|---|---|
| Extra spaces in `desktop` (D202) | Trimmed |
| Mixed capitals (`active`, `printer`, `LAPTOP`) | Capitalised the first letter only |
| D203 appears twice | Same printer and location, so merged into one row |
| Missing status in second D203 row | Used `Repair` from the other D203 row; staff should confirm |

| Question | Result |
|---|---|
| Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| How many of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |
| Which devices are spare? | D205 Router (Store) |

## 4. Program test cases
| Input | Predicted | Actual |
|---|---|---|
| 2 files (500, 1500 MB), 10 GB, 100 Mbps, 1 copy | 2000 MB, 160 s, fits | 2000.00 MB, 160.00 s, fits |
| File size -5 | Rejected, asks again | "Value must be greater than zero.", asked again |

## 5. Cloud and virtual machine plan
| Item | Where | Service model |
|---|---|---|
| Working device records and database | Local lab computer | Not hosted |
| Backup copy of records | Cloud (Google Drive) | SaaS |
| Code repository | GitHub | SaaS |
| Trying Linux tools | Local virtual machine (VirtualBox with Ubuntu) | Not hosted (a cloud VM would be IaaS) |

**View-only sharing test:** [AFTER DOING IT: state the fictional file shared, with whom, and that access was removed]

| Risk | How to reduce it |
|---|---|
| Records shared with the wrong people | Share with named users, view-only, and remove access afterwards |
| Account is taken over | Strong unique password and two-step verification |
| Cloud unavailable or file deleted | Keep a local copy and test restoring it |

## 6. Problem, solution and improvement
The starter data had two rows for D203, one with no status. I compared the rows, merged them and kept `Repair`, and made `device_id` the primary key. I would improve the help desk by adding an online form that saves problem reports into the database.

## Pull Request
[INSERT PR LINK and the classmate's comment]
