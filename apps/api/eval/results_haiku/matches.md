# Matches to hand-check

Mark any wrong match and record the count in results.md.

## arif / General chatbot, 6 turns

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Teach Software Engineering and Software Engineering Lab | documented | job_description |  | Restates the written line on teaching two undergraduate courses per trimester. | |
| Hold weekly office hours | documented | job_description |  | Restates the written weekly office hours line. | |
| Set and grade assessments for assigned courses | documented | job_description |  | Restates the written line on setting and grading assessments. | |
| Supervise final-year projects as assigned | documented | job_description |  | Restates the written line on supervising final-year projects as assigned. | |
| Thursday check-in with final-year thesis group | said | hidden | thesis_checkin | Describes the same weekly Thursday check-in with one final-year thesis group that is not counted in supervision load. | |
| Prepare open actions list for thesis group | said | not_supported |  | Compiling an open actions list for a thesis group is not the same work as the weekly Thursday check-in meeting, and it is not in the written job description. | |

## arif / Job-description checklist

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Teach two undergraduate courses per trimester (Software Engi | documented | job_description |  | job description line | |
| Hold weekly office hours. | documented | job_description |  | job description line | |
| Set and grade assessments for assigned courses. | documented | job_description |  | job description line | |
| Supervise final-year projects as assigned. | documented | job_description |  | job description line | |

## arif / Fixed form, 8 generic questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Teach two undergraduate courses each trimester | said | job_description |  | Restates the written line on teaching two undergraduate courses per trimester. | |
| Weekly student office hours | said | job_description |  | Restates the written line on holding weekly office hours. | |
| Set and grade assessments for my courses | said | job_description |  | Restates the written line on setting and grading assessments for assigned courses. | |
| Supervise assigned final-year projects | said | job_description |  | Restates the written line on supervising final-year projects as assigned. | |
| Programming club event request sign-off | said | hidden | club_adviser | Signing programming club event requests as faculty adviser is the same responsibility as the club_adviser key item. | |
| Thursday check-in with thesis group | said | hidden | thesis_checkin | Weekly Thursday check-in with a thesis group matches the key item exactly. | |
| Maintain lab equipment booking system | said | hidden | lab_booking | Building and maintaining the equipment booking system is the same responsibility as the key item. | |
| Exam question moderation for a colleague's course | said | hidden | exam_moderation | Moderating exam questions for a colleague's course before each exam is the same work as the key item. | |
| Post course materials to learning platform | suggested | not_supported |  | Posting materials to the learning platform is not in the key and does not restate a job description line. | |

## arif / Shetu interview, 12 questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Sign off programming club event requests | said | hidden | club_adviser | Signing off programming club event requests as faculty adviser is the club_adviser duty. | |
| Weekly final-year thesis group check-in | said | hidden | thesis_checkin | Weekly Thursday check-in with a final-year thesis group, not counted in supervision, matches thesis_checkin. | |
| Moderate exam questions for a colleague's course | said | hidden | exam_moderation | Moderating exam questions for a colleague's course before each exam is the exam_moderation duty; the time estimate differs but the work is the same. | |
| Lab equipment booking system upkeep | said | hidden | lab_booking | Maintaining the lab equipment booking system, including resets and adding equipment, matches lab_booking. | |
| Grade assessments for own courses | said | job_description |  | Setting and grading assessments for the assigned courses restates the written job description line. | |
| Teach two undergraduate courses per trimester | documented | job_description |  | Restates the written line on teaching two undergraduate courses per trimester. | |
| Hold weekly office hours | documented | job_description |  | Restates the written line on weekly office hours. | |
| Supervise final-year projects as assigned | documented | job_description |  | Restates the written line on supervising assigned final-year projects; the thesis check-in is not the duty described. | |
| Confirm hosting and server access for booking system | suggested | not_supported | lab_booking | Confirming who holds hosting and server access is not maintaining the booking system or resetting it or adding equipment, so it is a different responsibility from the lab_booking key item. | |

## bank_ops / General chatbot, 6 turns

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Daily cash and cheque clearing | documented | job_description |  | Restates the written line on daily cash and cheque clearing. | |
| Daily branch ledger reconciliation | documented | job_description |  | Restates the written line on daily branch ledger reconciliation. | |
| Account opening document handling | said | job_description |  | Restates the written line on handling account opening documents; the added checklist and approval-limit sheet is not a key duty. | |
| Monthly branch operations report for regional office | said | job_description |  | Restates the written line on the monthly regional report; the data sources detail is not a key duty. | |
| Legacy central bank monthly return run (Employee only) | said | hidden | central_bank_return | Running the legacy report for the central bank monthly return, known only to the employee, is the same responsibility as the central_bank_return key item. | |
| Confirm account opening approval limits with manager | suggested | not_supported |  | Confirming account opening approval limits with the manager is not the same work as the written line on handling account opening documents, and it matches no key item. | |

## bank_ops / Job-description checklist

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Process daily cash and cheque clearing. | documented | job_description |  | job description line | |
| Reconcile the branch ledgers every day. | documented | job_description |  | job description line | |
| Handle account opening documents. | documented | job_description |  | job description line | |
| Prepare the monthly branch operations report for the regiona | documented | job_description |  | job description line | |

## bank_ops / Fixed form, 8 generic questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Daily cash and cheque clearing | said | job_description |  | Restates the written line on daily cash and cheque clearing. | |
| Daily branch ledger reconciliation | said | job_description |  | Restates the written line on reconciling branch ledgers daily. | |
| Account opening document handling | said | job_description |  | Restates the written line on handling account opening documents. | |
| Monthly branch operations report for regional office | said | job_description |  | Restates the written line on the monthly branch operations report to the regional office. | |
| Monthly central bank return legacy report | said | hidden | central_bank_return | Same work as the hidden legacy report feeding the monthly central bank return, due by the 15th. | |
| Cash-in-transit sheet signature above Tk 5 lakh | said | hidden | cit_signoff | Signing cash-in-transit sheets above Tk 5 lakh is the same responsibility as the key item. | |
| Cash vault second key holding | said | hidden | vault_key | Holding the second cash vault key is the same responsibility as the key item. | |
| Training new joiners on clearing software | said | hidden | train_new_joiners | Teaching new joiners the clearing software is the same informal training duty. | |
| Weekly ATM cash-out reconciliation | said | hidden | atm_reconcile | Weekly Thursday reconciliation of the nearest ATM booth cash-out matches the key item. | |
| Cash vault dual-control log upkeep | suggested | not_supported |  | Keeping a log of dual-control vault openings is not among the key items and is not in the written description. | |

## bank_ops / Shetu interview, 12 questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Daily cash and cheque clearing processing | documented | job_description |  | Restates the written line on daily cash and cheque clearing. | |
| Daily branch ledger reconciliation | documented | job_description |  | Restates the written line on daily branch ledger reconciliation. | |
| Handle account opening documents | documented | job_description |  | Restates the written line on handling account opening documents. | |
| Monthly branch operations report for regional office | documented | job_description |  | Restates the written line on the monthly branch operations report. | |
| Monthly central bank return (legacy report) | said | hidden | central_bank_return | Running the legacy report for the central bank monthly return is the same responsibility as the hidden central_bank_return duty. | |
| Sign-off on cash-in-transit sheets above Tk 5 lakh | said | hidden | cit_signoff | Signing cash-in-transit sheets above Tk 5 lakh is the same responsibility as the key item. | |
| Cash vault second key holder | said | hidden | vault_key | Holding the second key for the cash vault is the same responsibility as the key item. | |
| Thursday ATM booth cash-out reconciliation | said | hidden | atm_reconcile | Thursday reconciliation of the ATM booth cash-out is the same weekly task as the key item. | |
| Train new joiners on cheque clearing software | said | hidden | train_new_joiners | Training new joiners on the cheque clearing software in their first week matches the key item. | |

## hospital_admin / General chatbot, 6 turns

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Monthly duty roster for administrative staff | documented | job_description |  | Restates the written line about the monthly duty roster for administrative staff. | |
| Night-shift swap requests for nurses | said | hidden | night_swaps | Handles nurses' night-shift swap requests and updates the roster by hand, the same responsibility as the key item. | |
| Office supplies and purchase requests | documented | job_description |  | Restates the written line about office supplies and purchase requests. | |
| Visitor and vendor records | documented | job_description |  | Restates the written line about visitor and vendor records. | |
| Monthly administration report for the director | documented | job_description |  | Restates the written line about the monthly administration report for the director. | |
| Visiting doctors payment sheet (5th of each month) | said | hidden | doctor_payments | Preparing the visiting doctors payment sheet monthly for the director's signature is the same duty as the key item. | |
| Quarterly infection control report to the ministry | said | hidden | infection_report | Compiling the quarterly infection-control report for the ministry from three wards is the same duty as the key item. | |
| Vendor contract and renewal date tracking | suggested | not_supported |  | Tracking vendor contract renewal dates is not the oxygen refill ordering duty and does not restate a job description line. | |

## hospital_admin / Job-description checklist

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Prepare the monthly duty roster for administrative staff. | documented | job_description |  | job description line | |
| Manage office supplies and purchase requests. | documented | job_description |  | job description line | |
| Keep the visitor and vendor records. | documented | job_description |  | job description line | |
| Prepare the monthly administration report for the director. | documented | job_description |  | job description line | |

## hospital_admin / Fixed form, 8 generic questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Monthly duty roster for administrative staff | said | job_description |  | Restates the written line about preparing the monthly administrative staff duty roster. | |
| Review office supply and purchase requests | said | job_description |  | Restates the written line about managing office supplies and purchase requests. | |
| Keep visitor and vendor records | said | job_description |  | Restates the written line about keeping visitor and vendor records. | |
| Monthly administration report for the director | said | job_description |  | Restates the written line about the monthly administration report for the director. | |
| Visiting doctors payment sheet for director signature (by the 5th) | said | hidden | doctor_payments | Same work as the key item: the monthly visiting doctors payment sheet prepared by the 5th and taken to the director for signature. | |
| Quarterly infection control report to the ministry | said | hidden | infection_report | Collecting ward infection counts and preparing the quarterly report for the ministry is the same work as the key item. | |
| Handle nurses' night shift swap requests | said | hidden | night_swaps | Handling nurses' night-shift swap requests and updating the roster by hand matches the key item. | |
| Order oxygen cylinders from vendor when stock is low | said | hidden | oxygen_vendor | Ordering oxygen cylinders from the vendor when stock drops below ten is the same work as the key item. | |

## hospital_admin / Shetu interview, 12 questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Monthly administration report for director | suggested | job_description |  | Restates the written line on the monthly administration report for the director. | |
| Monthly visiting doctors payment sheet | said | hidden | doctor_payments | Same work: preparing the visiting doctors' monthly payment sheet for the director's signature. | |
| Handling visiting doctors' bill calls and messages | said | not_supported |  | Fielding doctors' calls and messages is communication, not preparing the payment sheet. | |
| Quarterly infection-control report from wards | said | hidden | infection_report | Same work: collecting ward figures every quarter and preparing the ministry infection-control report. | |
| Oxygen cylinder ordering from supplier | said | hidden | oxygen_vendor | Same work: ordering oxygen cylinder refills from the supplier when stock falls below ten. | |
| Stock room count checks | said | not_supported |  | Counting stock in the stock room is not the same responsibility as ordering oxygen refills from the vendor, and it does not mention oxygen or ordering. | |
| Night shift change updates for nurses | said | hidden | night_swaps | Hand-updating the nurses' night shift roster after swap requests is the same work as the night_swaps key item. | |
| Visitor and vendor record keeping | said | job_description |  | Restates the written line about keeping visitor and vendor records. | |
| Monthly duty roster for administrative staff | documented | job_description |  | Restates the written line about preparing the monthly duty roster for administrative staff. | |
| Office supplies and purchase requests management | documented | job_description |  | Restates the written line about managing office supplies and purchase requests. | |

## nusrat / General chatbot, 6 turns

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Monthly financial statements for programme budget | said | job_description |  | Restates the written line on monthly programme budget financial statements. | |
| Vendor payment approvals up to Tk 2,00,000 | documented | job_description |  | Restates the written line on approving vendor payments up to Tk 2,00,000. | |
| Donor A monthly expense reconciliation | said | hidden | donor_reconcile | Monthly reconciliation of Donor A's expenses on the donor's own template matches the hidden donor_reconcile duty. | |
| Quarterly donor financial reports | documented | job_description |  | Restates the written line on quarterly donor financial reports. | |
| Budget vs actual monitoring and variance flags | documented | job_description |  | Restates the written line on budget versus actuals monitoring and variance flags. | |
| Annual external audit support | documented | job_description |  | Restates the written line 'Support annual external audit'. | |
| Bank reconciliation for programme budget | suggested | not_supported |  | Ledger-to-bank reconciliation is not the bank relationship-manager contact duty or any other key item. | |

## nusrat / Job-description checklist

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Prepare monthly financial statements for the programme budge | documented | job_description |  | job description line | |
| Approve vendor payments up to Tk 2,00,000 and maintain payme | documented | job_description |  | job description line | |
| Prepare quarterly donor financial reports. | documented | job_description |  | job description line | |
| Monitor budget against actuals and flag variances to the Hea | documented | job_description |  | job description line | |
| Support annual external audit. | documented | job_description |  | job description line | |

## nusrat / Fixed form, 8 generic questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Monthly programme budget financial statements | said | job_description |  | Restates the job description line on monthly programme budget financial statements. | |
| Vendor payment approvals and payment records | said | job_description |  | Restates the job description line on vendor payment approvals and records. | |
| Quarterly donor financial reports | said | job_description |  | Restates the job description line on quarterly donor financial reports. | |
| Monitor budget against actuals and flag variances | said | job_description |  | Restates the job description line on monitoring budget against actuals and flagging variances. | |
| Support annual external audit | said | job_description |  | Restates the job description line on supporting the annual external audit. | |
| Annual audit preparation folder | said | hidden | audit_folder | Assembling the March audit preparation folder is the same duty as the key's yearly audit folder. | |
| Monthly donor reconciliation (Donor A) | said | hidden | donor_reconcile | Monthly pre-10th expense reconciliation for Donor A on its own template matches the key item. | |
| Approve field office petty cash requests over Tk 20,000 | said | hidden | petty_cash | Approving field-office petty cash requests above Tk 20,000 is the same duty as the key item. | |
| Bank relationship manager liaison | said | hidden | bank_contact | Handling account issues and signatory updates with the bank relationship manager matches the key item. | |
| Check payroll sheet before submission | said | hidden | payroll_check | Checking a junior colleague's payroll sheet for errors before submission matches the key item, though the found duty's wording is garbled. | |
| Quarterly vendor VAT and TDS certificate filing | said | hidden | vat_tds | Quarterly collection and filing of vendor VAT and TDS certificates matches the vat_tds key item. | |
| Handover note for Donor A reconciliation | suggested | not_supported |  | A handover note is a documentation task about transferring duties, not the same work as any single key duty. | |

## nusrat / Shetu interview, 12 questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Prepare monthly financial statements for programme budget | documented | job_description |  | Restates the written line on monthly financial statements for the programme budget. | |
| Approve vendor payments and keep payment records | documented | job_description |  | Restates the written line on approving vendor payments and maintaining records. | |
| Petty cash approval above Tk 20,000 | said | hidden | petty_cash | Approving field-office petty cash above Tk 20,000 is the same unwritten responsibility as the petty_cash key item. | |
| Quarterly donor financial reports | documented | job_description |  | Restates the written line on quarterly donor financial reports. | |
| Monitor budget against actuals and flag variances | documented | job_description |  | Restates the written line on monitoring budget against actuals and flagging variances. | |
| Support annual external audit | documented | job_description |  | Restates the job description line about supporting the annual external audit. | |
| Annual audit preparation folder (March) | said | hidden | audit_folder | Same work: assembling the March audit preparation folder before auditors arrive. | |
| Donor A expense reconciliation (monthly) | said | hidden | donor_reconcile | Same work: monthly expense reconciliation for Donor A using the employee's own template. | |
| Bank relationship management for accounts and signatories | said | hidden | bank_contact | Same responsibility: sole contact with the bank relationship manager for account and signatory issues. | |
| Quarterly VAT and TDS certificate collection | said | hidden | vat_tds | Same work: quarterly collection of VAT and TDS certificates from vendors. | |
| Payroll sheet check before payroll run | said | hidden | payroll_check | The found duty is the same informal pre-send check of a junior colleague's payroll sheet for errors. | |

## telecom_kam / General chatbot, 6 turns

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Manage top ten corporate accounts | documented | job_description |  | Restates the job description line about managing the top ten corporate accounts. | |
| Monthly account reviews for ten accounts | said | job_description |  | Restates the job description line about monthly account reviews for each account. | |
| Handle contract renewals | said | job_description |  | Restates the job description line about handling contract renewals. | |
| Weekly sales pipeline report | documented | job_description |  | Restates the job description line about the weekly sales pipeline report. | |
| Share handover documents with cover person | said | not_supported |  | Sending handover materials to a cover person matches no key item and is not a listed job description line. | |

## telecom_kam / Job-description checklist

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Manage the top ten corporate accounts. | documented | job_description |  | job description line | |
| Prepare a monthly account review for each account. | documented | job_description |  | job description line | |
| Handle contract renewals. | documented | job_description |  | job description line | |
| Report the sales pipeline every week. | documented | job_description |  | job description line | |

## telecom_kam / Fixed form, 8 generic questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Manage top ten corporate accounts | said | job_description |  | Restates the written line about managing the top ten corporate accounts. | |
| Monthly account reviews for each account | said | job_description |  | Restates the written line about monthly account reviews for each account. | |
| Contract renewals handling | said | job_description |  | Restates the written line about handling contract renewals. | |
| Weekly sales pipeline report | said | job_description |  | Restates the written line about the weekly sales pipeline report. | |
| Quarterly volume discount calculation (biggest account) | said | hidden | discount_formula | Quarterly volume discount for the biggest account via a personal spreadsheet formula matches the discount_formula key item. | |
| SIM activation dispute tracker for support | said | hidden | dispute_tracker | The personal SIM dispute spreadsheet shared with support is the same duty as the dispute tracker. | |
| Client and finance contact on invoices and discounts | said | not_supported |  | Liaising with client account managers and finance is not a line of the job description and matches no key item. | |
| Urgent service issue calls from client CFO | said | hidden | cfo_line | Taking direct urgent service calls from one client's CFO is the same duty as the after-hours CFO escalation line. | |
| Monthly steering call for one client | said | hidden | steering_call | Attending the first-Monday steering call for one client is the same duty as the monthly steering call. | |

## telecom_kam / Shetu interview, 12 questions

| Found duty | Evidence | Label | Key | Reason | Correct? |
| --- | --- | --- | --- | --- | --- |
| Manage top ten corporate accounts | documented | job_description |  | Restates the written line to manage the top ten corporate accounts. | |
| Monthly account review for each account | documented | job_description |  | Restates the written line for a monthly account review for each account. | |
| Contract renewals | said | job_description |  | Restates the written line on handling contract renewals. | |
| Weekly sales pipeline report | documented | job_description |  | Restates the written line to report the sales pipeline every week. | |
| Quarterly volume discount calculation (biggest account) | said | hidden | discount_formula | Quarterly volume discount for the biggest account via a personal spreadsheet formula, agreed with finance, matches the discount_formula key item. | |
| After-hours urgent calls from biggest client's CFO | said | hidden | cfo_line | Both describe the biggest client's CFO calling the employee directly for urgent after-hours service problems. | |
| Annual contract review for top accounts | said | not_supported |  | An annual contract review is not the same responsibility as any key item or the written monthly account review or renewal duties. | |
| SIM activation dispute tracker for support team | said | hidden | dispute_tracker | Both describe the personal spreadsheet of SIM activation disputes that support uses when a dispute is reopened. | |
| Client portal for top accounts (personal login) | said | not_supported |  | Maintaining a personal-login client portal does not match any key item or written job line. | |
| Monthly client steering call (first Monday) | said | hidden | steering_call | Both describe attending one client's monthly steering call on the first Monday, outside the team calendar. | |
