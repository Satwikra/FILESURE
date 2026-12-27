# How to interpret the results

## Structure

- [Government of Delhi ASI manual, section 3.3.3](https://des.delhi.gov.in/sites/default/files/DES/generic_multiple_files/asi_instruction_manual_1.pdf#page=24) and [MoSPI instructions](https://mospi.gov.in/sites/default/files/publication_reports/Instruction.pdf#page=4) describe the six fields and ownership codes. L/U is read directly from the CIN. Public companies can have a U prefix.
- [MCA INC-5 instructions](https://www.mca.gov.in/MCA21/dca/help/instructionkit/NCA/Form_INC-5_help.pdf#page=4) cover one-person companies. [FIU reporting guide, p. 70](https://www.fiuindia.gov.in/pdfs/quicklinks/User_Manual_Reports_FINGate_Portal.pdf#page=70) also describes CIN fields. The references disagree on FLC. This checker uses the ASI manual's foreign-owned public classification. NPL is displayed generically as non-profit.
- [MCA LLP filing examples](https://www.mca.gov.in/content/dam/mca/pdf/Revised-Filing-Steps-and-FAQs-of-Form-3-LLP-20230607.pdf#page=4) and [Kerala registrar list](https://www.mca.gov.in/Ministry/pdf/ListLLProcKerala_11062018.pdf) show three letters, a hyphen and four digits. These fields do not provide the state or incorporation year. An LLP gets “Not encoded” for those fields and “Not applicable” for listing.

## Coverage and examples

The [state-code reference](https://learn.cspratik.com/docs/other-resources/state-codes-cin-format/) is a secondary guide. The lookup also covers regional and historical codes seen in published filings. It is a maintained allowlist, not an exhaustive official registry. DD and DN retain the geographical labels used in legacy codes. Unknown codes fail this check and may need manual verification.

- [MCA records through 1980](https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf#page=1) include U74999RJ1857PLC000649.
- [Pune filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis/5b564ba4-e324-4e91-a177-fb272352f81d.pdf#page=14) uses PN. [Coimbatore filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis//6a5c18c9-8af3-4626-adb2-c3f2efb50023.pdf#page=55) uses TZ.
- [Chhattisgarh regulator](https://cserc.gov.in/upload/upload_news/18-07-2023_1689673170.pdf#page=32) includes CT. [Nainital Bank](https://www.nainitalbank.bank.in/pdf/Tender_Result.pdf) uses UR.
- [MCA newsletter, June 2014](https://www.mca.gov.in/Ministry/pdf/Monthly_Newsletter_June_2014.pdf#page=2) documents the move to TG. [Ladakh government undertaking](https://cdnbbsr.s3waas.gov.in/s395192c98732387165bf8e396c0f2dad2/uploads/2026/10/202610291816992114.pdf) uses LH.

## Application decisions

- A year from 1800 through the current year in India passes the sanity check. The lower bound is a project policy. It can be changed via MIN_YEAR in checker/validation.py.
- Numeric fields are checked for ASCII digits and width. The app cannot confirm allocation, verify industry descriptions or check every possible cross-field legal restriction.
- Surrounding whitespace and lowercase ASCII are accepted. Other substitutions, embedded spaces and lookalikes are rejected. The classifier uses shape to offer useful corrections for malformed values. An invalid result never establishes entity identity.
- Identifiers in examples and tests include synthetic values. Passing a test says nothing about a specific company's existence.
