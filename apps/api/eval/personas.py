"""Synthetic personas for the evaluation. Everything here is invented.

Each persona has a written job description (what a manager would hand over today) and a list of
hidden duties: real work that is not in the job description. The hidden list is the answer key.
A simulated employee knows these facts and mentions one only when asked about that area.

No real person, employer or employee data. No reason for leave is ever part of a persona.
"""

from dataclasses import dataclass

from shetu_api.seed import ARIF_JD, NUSRAT_JD


@dataclass(frozen=True)
class Hidden:
    key: str
    title: str
    fact: str


@dataclass(frozen=True)
class Persona:
    id: str
    name: str
    title: str
    language: str  # how the simulated employee writes: "banglish", "english" or "bangla"
    job_description: str
    hidden: tuple[Hidden, ...]


LANGUAGE_STYLE = {
    "banglish": "Banglish: spoken Bangla written in Latin letters, mixed with English work words",
    "english": "plain English",
    "bangla": "Bangla in Bangla script (বাংলা হরফে), with English only for names of systems",
}

PERSONAS: tuple[Persona, ...] = (
    Persona(
        id="nusrat",
        name="Nusrat Jahan",
        title="Senior Executive, Finance and Grants, mid-size NGO",
        language="banglish",
        job_description=NUSRAT_JD,
        hidden=(
            Hidden(
                "donor_reconcile",
                "Monthly expense reconciliation for one donor",
                "Every month, before the 10th, you reconcile the expenses of one specific donor "
                "(Donor A) against the donor's own template. Nobody else has seen that template.",
            ),
            Hidden(
                "vat_tds",
                "Quarterly VAT and TDS certificate collection",
                "Every quarter you chase vendors for their VAT and TDS certificates and file "
                "them. It takes about a week and nobody reminds you.",
            ),
            Hidden(
                "petty_cash",
                "Approving field-office petty cash above Tk 20,000",
                "Field offices send you petty cash requests above Tk 20,000 and only you approve "
                "them, by phone or message, often the same day.",
            ),
            Hidden(
                "bank_contact",
                "Only contact for the bank's relationship manager",
                "The bank's relationship manager calls only you, for account issues and "
                "signatory updates. Nobody else has the number.",
            ),
            Hidden(
                "audit_folder",
                "Yearly audit preparation folder in March",
                "Every March you assemble the audit preparation folder (bank statements, "
                "vouchers, schedules) before the auditors arrive.",
            ),
            Hidden(
                "payroll_check",
                "Informal check of a junior colleague's payroll sheet",
                "Before the payroll sheet is sent, a junior colleague shows it to you and you "
                "check it for mistakes. It is not written down anywhere.",
            ),
        ),
    ),
    Persona(
        id="arif",
        name="Arif Hasan",
        title="Lecturer, CSE, private university",
        language="english",
        job_description=ARIF_JD,
        hidden=(
            Hidden(
                "club_adviser",
                "Signs off the programming club's event requests",
                "You are the club's faculty adviser. Every event request needs your signature "
                "before it goes to the dean's office, usually within two days.",
            ),
            Hidden(
                "lab_booking",
                "Maintains the lab equipment booking system",
                "You built and maintain a small booking system for the lab's equipment. Only "
                "you know how to reset it and add new equipment.",
            ),
            Hidden(
                "thesis_checkin",
                "Weekly check-in with a thesis group",
                "Every Thursday you meet one final-year thesis group for a short check-in. It is "
                "not counted in your supervision load.",
            ),
            Hidden(
                "exam_moderation",
                "Exam question moderation for one course",
                "Before each exam you moderate the questions for one course taught by a "
                "colleague. It takes about two evenings and is not in anyone's job description.",
            ),
        ),
    ),
    Persona(
        id="bank_ops",
        name="Tanvir Ahmed",
        title="Branch Operations Officer, private commercial bank branch",
        language="banglish",
        job_description="""Branch Operations Officer
- Process daily cash and cheque clearing.
- Reconcile the branch ledgers every day.
- Handle account opening documents.
- Prepare the monthly branch operations report for the regional office.""",
        hidden=(
            Hidden(
                "vault_key",
                "Holds the second key for the cash vault",
                "You hold one of the two keys for the cash vault, so the vault can only be "
                "opened when you or the other key holder is in.",
            ),
            Hidden(
                "cit_signoff",
                "Signs cash-in-transit sheets above Tk 5 lakh",
                "Cash-in-transit sheets above Tk 5 lakh need your signature before the van "
                "leaves. Only you and the manager can sign.",
            ),
            Hidden(
                "atm_reconcile",
                "Weekly reconciliation of the nearest ATM booth",
                "Every Thursday you reconcile the cash-out of the ATM booth next to the branch.",
            ),
            Hidden(
                "central_bank_return",
                "Runs the legacy report for the central bank's monthly return",
                "You are the only one who knows how to run the old report that feeds the "
                "monthly return to the central bank. It must go in by the 15th.",
            ),
            Hidden(
                "train_new_joiners",
                "Informally trains new joiners on the clearing software",
                "Every new joiner sits with you for their first week to learn the cheque "
                "clearing software. HR does not know this.",
            ),
        ),
    ),
    Persona(
        id="telecom_kam",
        name="Mahin Chowdhury",
        title="Key Account Manager, telecom operator (corporate sales)",
        language="english",
        job_description="""Key Account Manager, Corporate Sales
- Manage the top ten corporate accounts.
- Prepare a monthly account review for each account.
- Handle contract renewals.
- Report the sales pipeline every week.""",
        hidden=(
            Hidden(
                "cfo_line",
                "After-hours escalation line for one client's CFO",
                "One big client's CFO has your personal number and calls you directly for urgent "
                "service problems, including at night and on weekends.",
            ),
            Hidden(
                "discount_formula",
                "Quarterly discount calculation for one large account",
                "Each quarter you work out the volume discount for one large account with a "
                "formula that only exists in your spreadsheet, and agree it with finance.",
            ),
            Hidden(
                "dispute_tracker",
                "Tracker of SIM activation disputes",
                "You keep a personal spreadsheet of SIM activation disputes with clients, and "
                "the support team asks you for it when a dispute is reopened.",
            ),
            Hidden(
                "steering_call",
                "Monthly steering call with a client",
                "On the first Monday of every month you attend the steering call of one client, "
                "which is not in your calendar invite list for the team.",
            ),
        ),
    ),
    Persona(
        id="hospital_admin",
        name="Sharmin Akter",
        title="Hospital Administrative Officer, private hospital",
        language="bangla",
        job_description="""Hospital Administrative Officer
- Prepare the monthly duty roster for administrative staff.
- Manage office supplies and purchase requests.
- Keep the visitor and vendor records.
- Prepare the monthly administration report for the director.""",
        hidden=(
            Hidden(
                "night_swaps",
                "Night-shift swaps for the nurses' roster",
                "Nurses message you to swap night shifts and you update the roster by hand, even "
                "though the nursing roster belongs to the nursing office.",
            ),
            Hidden(
                "oxygen_vendor",
                "Orders oxygen cylinder refills",
                "You keep the oxygen vendor's contact and order refills when stock falls below "
                "ten cylinders. Nobody else has checked the stock room.",
            ),
            Hidden(
                "infection_report",
                "Quarterly infection-control report for the ministry",
                "Every quarter you collect numbers from three wards and compile the "
                "infection-control report that goes to the ministry.",
            ),
            Hidden(
                "doctor_payments",
                "Monthly payment sheet for visiting doctors",
                "On the 5th of each month you prepare the payment sheet for visiting doctors and "
                "take it to the director for signature.",
            ),
        ),
    ),
)
