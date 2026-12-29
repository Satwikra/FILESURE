# CIN Checker Plan

**User:** Anonymous  
**Created:** 12/27/2026 12:58:39  
**Updated:** 12/29/2026 12:22:23  
**Exported:** 12/29/2026 12:27:14  
**Link:** [https://chatgpt.com/c/6b30be26-3790-83ee-bf97-47417f2e1d43](https://chatgpt.com/c/6b30be26-3790-83ee-bf97-47417f2e1d43)  

## Prompt:
12/27/2026, 11:46:50 AM

CIN checker
Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.

FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.

Use AI. We expect it. Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.

There is one task. It takes about 3 hours. Send everything from the Send your work tab by Tuesday, 29 December at 11:59 pm India time.

The task: build a CIN checker
Every Indian company has a 21-character Corporate Identity Number (CIN), for example L17110MH1973PLC019786. Every LLP has an LLPIN, for example AAA-1234. Build a web page where someone pastes a list of CINs and LLPINs, one per line, and gets back what each one means:

Valid or not (and if not, exactly what is wrong)
Company or LLP
Listed or unlisted
State
Year of incorporation
Company type (public, private, one-person company, government company, …)
Research the CIN format yourself. Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).

How we assess the project. AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:

How clear and pleasant it is to use, the first time, with no instructions
Layout, typography, spacing and colour
How it looks and works on a phone as well as on a laptop
What it shows when the input is empty, wrong, or very long
What to send
Live link to the page. It must open for anyone, without signing in.
Code repository. A public GitHub link, with all your code pushed.
Your full AI chats. Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, and also save each chat as a Markdown file (.md) in a folder named ai-chats in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
A video where you show us your project, as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.
Without the AI chats and the video, the project is not reviewed.

The video: show us your project, as you would in a live interview
Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.

We’d like to hear the story of your project:

What you built. Open the page and use it, the way a customer would.
How the parts connect. Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
The decisions you made. What did you choose, and why? What did you decide against?
How you steered the AI. What did you ask for, and where did you have to change its direction?
What the AI got wrong. Show us a real example.
How you fixed it. How did you notice, and what did you do?
Talk to us, don’t read to us. In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.

If you read from a script, we can’t take your project forward, because we can’t tell what you understand.

The next round: live, with your AI tools
If we shortlist you, we meet for 30 minutes on a video call. You share your screen, and we ask you to change something in your own page, live, using whatever AI tools you like, while you talk us through it.

What we look at
Does it work? We’ll paste in tricky numbers.
Is it well designed? Would a first-time visitor understand it and enjoy it?
How do you prompt? Clear asks, good context, steering the AI when it goes wrong, not just accepting its first answer.
Do you understand what you built? Can you explain it simply?

Make the project assessment plan so if I give to antigravity it can able to make properly

## Response:
12/27/2026, 11:46:53 AM · gpt-6.3-astra-wm

I’ll check the CIN and LLPIN rules against public sources, then turn the brief into a Markdown plan you can give Antigravity, with build steps, test cases, and submission checks.

I found two cases worth testing early. An LLPIN doesn’t encode a state or year, and real CINs use codes like `PN` for Maharashtra and `TZ` for Tamil Nadu. I’ll include those examples and their expected results so you can check Antigravity’s work. genui{"citation":{"refs":["turn568245230search0","turn974800380search12","turn207266584search12"]}}

I’ve prepared 46 test cases, including a mixed batch with blank lines and duplicates. The plan will have Antigravity run them before polishing the interface, so you can catch mistakes in the validation logic early.

The plan now separates the format rules from project choices, such as how to handle unknown codes. I also added an 1857 company from MCA records to catch validators that incorrectly reject every year before 1900. genui{"citation":{"ref":"turn727430364view0"}}

I’m checking that the test data matches the plan, including field positions, expected errors, duplicate line numbers and sample totals. These checks cover the handoff files. Antigravity will still need to run the tests against the app it builds.

Harsh, I’ve prepared a complete **FileSure assessment implementation plan for Antigravity**, aligned with their 100-point evaluation criteria.

## 1. Download both files

| File | Purpose |
|---|---|
| [FileSure-Antigravity-Plan.md](sandbox:/mnt/data/FileSure-Antigravity-Plan.md) | Complete implementation plan, architecture, UI design, validation rules and deployment |
| [cin-acceptance.json](sandbox:/mnt/data/cin-acceptance.json) | 46 prepared test cases with expected results |

## 2. Recommended technology stack

| Component | Technology |
|---|---|
| Frontend | React + TypeScript |
| Build tool | Vite |
| Styling | CSS |
| Testing | Vitest |
| Deployment | Vercel |
| Repository | GitHub |
| Backend | Not required |

## 3. Give this prompt to Antigravity

Place both downloaded files inside your project folder, then paste the following prompt.

```text
Act as a Senior Frontend Engineer and Product Designer.

I am completing a take-home assessment for FileSure.

Read both files completely before implementing anything.

1. FileSure-Antigravity-Plan.md
2. cin-acceptance.json

Follow the implementation plan carefully.

Build a production-quality CIN and LLPIN checker using
React, TypeScript, Vite and CSS.

Priorities:
- Accurate validation and decoding.
- Professional financial SaaS interface.
- Responsive mobile and desktop experience.
- Clean, modular and maintainable architecture.
- Detailed validation errors.
- Efficient bulk processing.
- Automated testing against all supplied test cases.

First explain your understanding, architecture,
validation strategy and implementation sequence.

Then implement Phase 1, including validation logic
and automated tests.

Stop at Checkpoint A for my review before building
the user interface.

Do not blindly accept assumptions.
Research uncertain rules and provide evidence.
Do not modify expected test results simply to pass.
Do not generate fake AI conversations or mistakes.
Preserve all existing project files.

Keep the implementation simple enough for me to
understand, explain and modify during a live interview.
```

## 4. Assessment scoring strategy

| Evaluation | Marks | Our approach |
|---|---:|---|
| AI steering | 35 | Phased prompts, manual reviews, genuine corrections |
| System architecture | 20 | Modular validation engine and reusable components |
| Functionality | 20 | Detailed validation and 46 prepared test cases |
| Presentation | 15 | Professional README and live demonstration |
| Design | 10 | Clean, responsive financial SaaS interface |
| **Total** | **100** | |

## 5. Important research findings

The plan covers tricky cases that simple validators can miss.

- `PN` represents Maharashtra and `TZ` represents Tamil Nadu in actual CIN records. ([bajajauto.com](https://www.bajajauto.com/-/media/images/bajajauto/media-kit/press-release/new-annual-reports/fy2023-24/bal-mgt-7.pdf?utm_source=chatgpt.com#page=1), [elgi.com](https://www.elgi.com/in/wp-content/uploads/2026/11/Financial-Results-Newspaper-Publication-Q2-FY-2026-27.pdf?utm_source=chatgpt.com#page=3))
- Companies incorporated before 1900 can have legitimate CINs. ([mca.gov.in](https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf?utm_source=chatgpt.com#page=1))
- LLPINs do not encode incorporation year or state. ([datagalactica.com](https://datagalactica.com/blog/llpin-number-format-check-india?utm_source=chatgpt.com))
- Format validation alone cannot confirm whether a company actually exists.

## 6. Final submission checklist

- [ ] Public live website
- [ ] Public GitHub repository
- [ ] All automated tests passing
- [ ] Responsive mobile and desktop design
- [ ] Complete README
- [ ] Original ChatGPT conversation export
- [ ] Original Antigravity conversation exports
- [ ] All Markdown conversations inside `ai-chats/`
- [ ] ChatGPT share link
- [ ] Five-minute personal demonstration video
- [ ] Verify all links without signing in

**Deadline - 29 December 2026, 11:59 PM IST.**

**My strongest recommendation:** Since AI steering carries 35 marks, work through the checkpoints personally. Review Antigravity's output, test it, challenge incorrect decisions and preserve those genuine conversations.

The plan and test fixtures are ready and checked for internal consistency. The application itself still needs to be implemented and tested.

---

**Sources:**

- [Form_MGT_7BAL.pdf](https://www.bajajauto.com/-/media/images/bajajauto/media-kit/press-release/new-annual-reports/fy2023-24/bal-mgt-7.pdf?utm_source=chatgpt.com#page=1)
- [# இந்து தமிழ் திசை](https://www.elgi.com/in/wp-content/uploads/2026/11/Financial-Results-Newspaper-Publication-Q2-FY-2026-27.pdf?utm_source=chatgpt.com#page=3)
- [“List of Companies/LLPs registered upto the year 1980”](https://www.mca.gov.in/Ministry/pdf/llpreg_1980.pdf?utm_source=chatgpt.com#page=1)
- [LLPIN format: read and check an Indian LLP number](https://datagalactica.com/blog/llpin-number-format-check-india?utm_source=chatgpt.com)

- `FileSure-Antigravity-Plan.md`
- `cin-acceptance.json`

## Response:
12/27/2026, 11:54:28 AM · gpt-6.3-astra-wm

I’ll put the plan directly in the chat so you can copy it into Antigravity without attaching either file.

# FileSure – CIN & LLPIN Checker Project Plan

**Copy and paste the complete plan below into Antigravity.**

---

# Project Development Instructions

Act as a Senior Software Engineer, React Developer, UI/UX Designer and Software Testing Engineer.

I am completing a take-home assessment for FileSure. Build a production-quality CIN and LLPIN checker designed for Chartered Accountants, lawyers, financial professionals and business owners.

The application should be professional, accurate, responsive, maintainable and easy to understand.

Before writing code, carefully analyse the requirements, research the identifier formats and prepare an implementation strategy.

## 1. Project Objective

Build a web application where users can paste multiple Indian company and LLP identification numbers, one per line, and receive detailed validation and decoded information.

Example input:

```text
L17110MH1973PLC019786
U62099KA2024PTC194183
AAA-1234
U74140DL2015OPC284935
L17110ZZ1973PLC019786
ABC-12O4
```

For every identifier, display:

- Original identification number
- Valid or invalid status
- Exact reason for invalidity
- Entity type – Company or LLP
- Listing status – Listed or Unlisted
- State or union territory
- Year of incorporation
- Company type
- Industry code
- Registration number
- Original input line number

## 2. Assessment Evaluation Criteria

Develop the project according to these priorities.

| Category | Marks |
|---|---:|
| AI Steering | 35 |
| System Architecture | 20 |
| Functionality | 20 |
| Presentation | 15 |
| Design | 10 |
| **Total** | **100** |

Focus on maintainable architecture, accurate validation, professional design and genuine AI-assisted development.

## 3. Technology Stack

Use the following technologies.

- **Frontend:** React.js
- **Language:** TypeScript with strict mode
- **Build Tool:** Vite
- **Styling:** CSS with reusable design variables
- **Icons:** Lucide React
- **Testing:** Vitest
- **Version Control:** Git and GitHub
- **Deployment:** Vercel
- **Architecture:** Client-side processing

A Python backend, database, authentication system and external paid API are unnecessary for the current requirements.

All validation should happen inside the user's browser to provide fast processing and privacy.

## 4. Research Before Implementation

Research CIN and LLPIN structures using reliable sources.

Prioritize:

- Ministry of Corporate Affairs – MCA
- Government publications
- Official company annual reports
- MCA registration records
- Reliable corporate compliance documentation

Verify:

- CIN structure
- LLPIN structure
- Indian state codes
- Historical state codes
- Company ownership codes
- Incorporation year handling
- Special company types
- Limitations of format-based validation

Document research sources in README.md.

Do not invent validation rules or unsupported company information.

---

# 5. CIN Validation Engine

A Corporate Identity Number contains exactly 21 characters.

Example:

```text
L17110MH1973PLC019786
```

### CIN Breakdown

| Position | Value | Meaning |
|---|---|---|
| 1 | L | Listing status |
| 2–6 | 17110 | Industry code |
| 7–8 | MH | State code |
| 9–12 | 1973 | Incorporation year |
| 13–15 | PLC | Company type |
| 16–21 | 019786 | Registration number |

### 5.1 Listing Status

- L – Listed
- U – Unlisted

Any other character should generate a detailed validation error.

### 5.2 Industry Code

- Exactly five numerical digits.
- Alphabetical characters are invalid.
- Preserve leading zeros.
- Display the original industry code.

Avoid assigning an industry description without a verified classification dataset.

### 5.3 State Code

Create a separate state-code mapping file.

Support Indian states, union territories and verified historical CIN codes.

Important examples include:

| Code | State |
|---|---|
| MH | Maharashtra |
| PN | Maharashtra |
| TN | Tamil Nadu |
| TZ | Tamil Nadu |
| KA | Karnataka |
| DL | Delhi |
| TG | Telangana |
| AP | Andhra Pradesh |
| GJ | Gujarat |
| WB | West Bengal |
| UP | Uttar Pradesh |
| RJ | Rajasthan |
| KL | Kerala |
| CT | Chhattisgarh |
| UR | Uttarakhand |
| OR | Odisha |
| HR | Haryana |
| MP | Madhya Pradesh |
| BR | Bihar |
| PB | Punjab |

Research and implement the remaining verified codes.

Do not assume GST codes and CIN state codes are identical.

### 5.4 Incorporation Year

- Exactly four numerical digits.
- Reject future years.
- Reject year 0000.
- Calculate the current year dynamically using Indian time.
- Support historical companies incorporated before 1900.

Use 1800 as a configurable lower-bound sanity check and document this as an application assumption.

### 5.5 Company Type

Implement a separate company-type mapping file.

| Code | Company Type |
|---|---|
| PLC | Public Limited Company |
| PTC | Private Limited Company |
| OPC | One Person Company |
| GOI | Central Government Company |
| SGC | State Government Company |
| NPL | Non-Profit Company |
| FTC | Foreign-owned Private Limited Company incorporated in India |
| FLC | Foreign-owned Public Limited Company incorporated in India |
| GAP | Public Guarantee and Association Company |
| GAT | Private Guarantee and Association Company |
| ULL | Public Unlimited Company |
| ULT | Private Unlimited Company |

Verify mappings against government publications.

### 5.6 Registration Number

- Exactly six numerical digits.
- Preserve leading zeros.
- Store the registration number as a string.
- Reject alphabetical characters.

### 5.7 CIN Regular Expression

Use the following expression for structural validation.

```javascript
/^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$/
```

Implement individual segment validation as well.

A single regular expression cannot provide sufficiently detailed error messages.

---

# 6. LLPIN Validation Engine

Example:

```text
AAA-1234
```

### Validation Rules

- Exactly eight characters, including the hyphen.
- First three characters must be English letters.
- Fourth character must be a hyphen.
- Last four characters must be numerical digits.
- Accept lowercase input through normalization.

Regular expression:

```javascript
/^[A-Z]{3}-[0-9]{4}$/
```

### Expected Output

| Field | Result |
|---|---|
| Identifier | AAA-1234 |
| Status | Valid |
| Entity | LLP |
| Company Type | Limited Liability Partnership |
| Listing Status | Not applicable |
| State | Not encoded |
| Incorporation Year | Not encoded |

LLPIN does not contain state, incorporation year or listing information.

Never generate fake information for these fields.

---

# 7. Intelligent Error Handling

This is one of the most important components of the application.

Provide exact, understandable and actionable validation errors.

| Invalid Input | Expected Error |
|---|---|
| X17110MH1973PLC019786 | Listing status must be L or U |
| L1711AMH1973PLC019786 | Industry code must contain five digits |
| L17110ZZ1973PLC019786 | State code ZZ is not recognised |
| L17110MH2099PLC019786 | Incorporation year cannot be in the future |
| L17110MH1973XYZ019786 | Company type XYZ is not recognised |
| L17110MH1973PLC01978A | Registration number must contain six digits |
| AAA1234 | Missing hyphen after the first three letters |
| ABC-12A4 | Last four characters must be digits |
| ABC-123 | LLPIN requires four numerical digits |
| 123-4567 | First three characters must be letters |

### Additional Requirements

- Display exact character positions wherever possible.
- Identify multiple independent errors in one identifier.
- Avoid unnecessary errors caused by incorrect input length.
- Never silently correct incorrect characters.
- Never replace the letter O with zero automatically.
- Display errors directly below or alongside the corresponding result.
- Provide a **Fix line** action that selects the incorrect line in the input field.

---

# 8. System Architecture

Use a modular, component-based architecture.

### Recommended Project Structure

```text
filesure-cin-checker/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Header.tsx
│   │   ├── InputPanel.tsx
│   │   ├── SummaryCards.tsx
│   │   ├── ResultsTable.tsx
│   │   ├── ResultCard.tsx
│   │   ├── FilterBar.tsx
│   │   ├── Pagination.tsx
│   │   ├── IdentifierBreakdown.tsx
│   │   └── Footer.tsx
│   │
│   ├── domain/
│   │   ├── cinValidator.ts
│   │   ├── llpinValidator.ts
│   │   ├── identifierDetector.ts
│   │   ├── batchProcessor.ts
│   │   └── normalizer.ts
│   │
│   ├── data/
│   │   ├── stateCodes.ts
│   │   ├── companyTypes.ts
│   │   └── sampleData.ts
│   │
│   ├── types/
│   │   └── validation.ts
│   │
│   ├── utils/
│   │   └── exportCsv.ts
│   │
│   ├── styles/
│   │   ├── variables.css
│   │   ├── global.css
│   │   └── responsive.css
│   │
│   ├── App.tsx
│   └── main.tsx
│
├── tests/
│   ├── cinValidator.test.ts
│   ├── llpinValidator.test.ts
│   ├── batchProcessor.test.ts
│   └── edgeCases.test.ts
│
├── ai-chats/
├── README.md
├── package.json
├── tsconfig.json
└── vite.config.ts
```

Create only the files that serve a clear purpose.

### Architecture Rules

- Keep validation logic independent of React.
- Use pure functions for validation.
- Maintain reusable components.
- Avoid duplicate logic.
- Avoid unnecessary dependencies.
- Avoid putting business logic inside App.tsx.
- Use TypeScript interfaces and discriminated unions.
- Maintain a single source of truth for state and company codes.
- Make validation functions independently testable.
- Keep the project easy to modify during a live interview.

---

# 9. Application Working Flow

```mermaid
flowchart TD
    A[User pastes identifiers] --> B[Split input by lines]
    B --> C[Normalize input]
    C --> D[Detect identifier type]
    D --> E[CIN Validator]
    D --> F[LLPIN Validator]
    D --> G[Unknown format]
    E --> H[Validate CIN segments]
    F --> I[Validate LLPIN structure]
    H --> J[Generate result]
    I --> J
    G --> J
    J --> K[Calculate summary]
    K --> L[Display results]
    L --> M[Filter or fix errors]
```

### Processing Steps

1. Receive multiline input.
2. Split identifiers line by line.
3. Preserve original line numbers.
4. Remove surrounding whitespace.
5. Convert English lowercase letters to uppercase.
6. Ignore blank lines.
7. Detect CIN, LLPIN or unknown format.
8. Execute the appropriate validator.
9. Decode valid identifiers.
10. Generate detailed validation errors.
11. Detect duplicate entries.
12. Calculate summary statistics.
13. Render results.
14. Allow filtering and corrections.

---

# 10. UI/UX Design Requirements

Design the application as a premium financial and corporate compliance tool.

The application should feel suitable for real professional use on FileSure.

### Design Principles

- Clean and minimal interface
- Professional typography
- Consistent spacing
- Clear visual hierarchy
- Excellent readability
- Subtle shadows
- Professional icons
- Smooth interactions
- Accessible colours
- Fully responsive layout

Avoid excessive gradients, unnecessary animations, large decorative banners, distracting illustrations and generic dashboard clutter.

### Recommended Colour Palette

| Element | Colour |
|---|---|
| Primary Blue | `#2563EB` |
| Dark Navy | `#0F172A` |
| Background | `#F8FAFC` |
| Card Background | `#FFFFFF` |
| Primary Text | `#0F172A` |
| Secondary Text | `#475569` |
| Border | `#E2E8F0` |
| Success | `#15803D` |
| Error | `#B91C1C` |
| Warning | `#B45309` |

### Typography

- Primary font – Inter or system sans-serif
- Identifier font – Monospace
- Main heading – 32–36px
- Section heading – 20–24px
- Body text – 14–16px
- Input text – 16px
- Border radius – 10–12px

Check colour contrast and mobile readability.

---

# 11. Page Layout

## Section 1 – Header

Include:

- Simple identification or document icon
- CIN & LLPIN Checker title
- How it works button
- Privacy indicator

Avoid unnecessary navigation links and misleading official branding.

## Section 2 – Introduction

### CIN & LLPIN Checker

Validate and decode Indian company and LLP identification numbers in seconds.

Paste one identifier per line to check its format and understand its details.

## Section 3 – Input Panel

Create a professional white input container containing:

- Multiline textarea
- Visible input label
- Placeholder examples
- Live entry count
- Try Example button
- Clear button
- Check Identifiers button
- Keyboard shortcut support
- Privacy message

Example placeholder:

```text
L17110MH1973PLC019786
U62099KA2024PTC194183
AAA-1234
```

Below the input, display:

> Your identifiers are processed locally in your browser.

The primary action should be visually prominent.

## Section 4 – Summary Cards

After validation, display compact summary statistics.

| Total Checked | Valid | Invalid | Duplicates |
|---:|---:|---:|---:|
| 10 | 7 | 3 | 2 |

Duplicates are included in the valid and invalid counts.

Use subtle colours and appropriate icons. Allow users to click applicable summary cards to filter results.

## Section 5 – Results Section

Create a professional results table.

| Identifier | Status | Entity | Listing | State | Year | Type |
|---|---|---|---|---|---|---|
| L17110MH1973PLC019786 | Valid | Company | Listed | Maharashtra | 1973 | Public Limited |
| AAA-1234 | Valid | LLP | N/A | Not encoded | Not encoded | LLP |
| U74140DL2015OPC284935 | Valid | Company | Unlisted | Delhi | 2015 | OPC |
| ABC-12O4 | Invalid | LLPIN format | — | — | — | Invalid numerical suffix |

Include:

- Original line number
- Valid and invalid badges
- Detailed error messages
- All, Valid and Invalid filters
- Company and LLP filters if time permits
- Pagination
- Expandable identifier details
- Copy identifier action
- Fix invalid line action

## Section 6 – CIN Breakdown

Allow users to expand a valid CIN and understand its structure.

For example:

**L17110MH1973PLC019786**

| Segment | Meaning |
|---|---|
| L | Listed |
| 17110 | Industry code |
| MH | Maharashtra |
| 1973 | Incorporation year |
| PLC | Public Limited Company |
| 019786 | Registration number |

Display this using visually distinct segments and readable labels.

This feature should help users understand how the validation works.

## Section 7 – Footer

Include a clear disclaimer.

> This tool validates identifier formats and decodes available information. Registration and current company status must be verified through MCA records.

---

# 12. Responsive Design

### Desktop

- Maximum content width around 1080–1200px.
- Full-width results table.
- Horizontal summary cards.
- Properly aligned buttons.
- Comfortable spacing.

### Tablet

- Two-column summary cards.
- Responsive input container.
- Flexible filter controls.
- Readable results.

### Mobile

- Single-column layout.
- Full-width primary button.
- Stacked result cards.
- No page-level horizontal scrolling.
- Minimum 44px touch targets.
- Readable identifier numbers.
- Visible error messages without hovering.

Test at the following screen widths.

- 320px
- 360px
- 375px
- 390px
- 768px
- 1024px
- 1440px

---

# 13. Edge Cases and Input Handling

Handle all the following situations.

### Empty Input

- Disable the validation button.
- Display helpful placeholder examples.
- Avoid unnecessary error messages.

### Lowercase Input

```text
l17110mh1973plc019786
```

Normalize to uppercase and validate.

### Extra Spaces

```text
   AAA-1234   
```

Remove surrounding spaces.

### Internal Spaces

```text
AAA -1234
```

Display an error with the whitespace position.

### Duplicate Entries

```text
AAA-1234
AAA-1234
aaa-1234
```

- Preserve all three entries.
- Mark repeated entries.
- Reference the original line number.
- Do not classify duplicates as invalid.

### Multiple Identifiers on One Line

```text
AAA-1234,BBB-1234
```

Display a message asking the user to enter one identifier per line.

### Mixed Input

Support CINs, LLPINs, incorrect identifiers, blank lines and duplicate values in the same input.

### Historical Companies

Support verified historical identifiers such as:

```text
U74999RJ1857PLC000649
```

### Special LLPIN Cases

```text
LLP-0248
UAA-0001
```

Recognize these as LLPINs even though they begin with L or U.

### Very Long Input

- Support at least 10,000 identifiers as a performance target.
- Use efficient processing.
- Use Map or Set for duplicate detection.
- Use pagination with 50 results per page.
- Avoid unnecessary React re-renders.
- Avoid freezing the interface.
- Never silently truncate results.

---

# 14. Additional Features

Implement these after completing the core functionality.

### High Priority

- Try Example
- Clear All
- Duplicate detection
- Invalid-only filter
- Copy identifier
- Fix line
- CIN breakdown
- Summary statistics
- Pagination

### Optional Features

- Export CSV with spreadsheet formula-injection protection
- Copy invalid identifiers
- Search within results
- Company and LLP filters
- Keyboard shortcuts
- Expandable format guide

Do not sacrifice core functionality to complete optional features.

---

# 15. Testing Strategy

Create automated unit tests using Vitest.

Target at least 50 meaningful test cases.

| Test Category | Target |
|---|---:|
| Valid CINs | 10 |
| Invalid CINs | 12 |
| Valid LLPINs | 5 |
| Invalid LLPINs | 8 |
| Input normalization | 5 |
| Duplicate handling | 3 |
| Batch processing | 4 |
| Boundary and special cases | 5 |
| **Total** | **52** |

### Important Test Cases

```text
L17110MH1973PLC019786
U62099KA2024PTC194183
U74140DL2015OPC284935
L40101DL1975GOI007966
U40108CT2003SGC015822
U40109UR2001SGC025867
L65993PN2007PLC130076
L29120TZ1960PLC000351
U74999RJ1857PLC000649
AAA-1234
abc-1234
ABC-0001
AAA1234
ABC-123
ABC-12345
ABC-12O4
XYZ@1234
X17110MH1973PLC019786
L17110ZZ1973PLC019786
L17110MH2099PLC019786
L17110MH1973XYZ019786
X17110ZZ1973PLCO19786
```

Verify:

- Correct decoded information
- Accurate error messages
- Multiple errors in a single identifier
- Dynamic year validation
- State-code accuracy
- Unknown company types
- Historical codes
- Original line numbers
- Large batch performance
- Duplicate handling

Run the tests and report actual results.

Do not change expected results simply to make tests pass.

---

# 16. Performance and Security

- Process data locally.
- Avoid sending identifiers to external servers.
- Avoid storing user input in local storage.
- Avoid logging identifiers.
- Prevent HTML injection.
- Render user input as plain text.
- Protect optional CSV exports against spreadsheet injection.
- Use efficient linear-time batch processing.
- Avoid unnecessary network requests.
- Avoid unnecessary dependencies.

Target high Lighthouse scores for performance, accessibility and best practices. Report measured scores only.

---

# 17. Documentation Requirements

Create a professional README.md containing:

1. Project title
2. Project description
3. Live demo link
4. Screenshots
5. Problem statement
6. Features
7. Technology stack
8. System architecture
9. Project structure
10. Installation instructions
11. CIN validation logic
12. LLPIN validation logic
13. Error-handling strategy
14. Testing instructions
15. Research sources
16. Technical decisions
17. Assumptions and limitations
18. Deployment instructions
19. Future improvements
20. AI-assisted development process

Include the following working commands.

```bash
npm install
npm run dev
npm test
npm run lint
npm run build
npm run preview
```

---

# 18. AI-Assisted Development Workflow

AI steering is worth 35 marks.

Follow a phased development approach and allow me to review important decisions.

## Phase 1 – Research and Planning

- Analyse the assessment.
- Research CIN and LLPIN.
- Verify code mappings.
- Identify uncertain rules.
- Explain architecture decisions.

## Phase 2 – Core Validation Engine

- Implement TypeScript interfaces.
- Implement state mappings.
- Implement company-type mappings.
- Implement CIN validation.
- Implement LLPIN validation.
- Implement normalization.
- Implement batch processing.
- Write and run unit tests.

**Stop here for my first review.**

## Phase 3 – UI Development

- Implement the design system.
- Build input components.
- Build summary cards.
- Build the results table.
- Implement mobile result cards.
- Implement detailed error handling.
- Build the CIN breakdown view.

**Stop here for my second review.**

## Phase 4 – Testing and Improvement

- Execute all unit tests.
- Test mobile responsiveness.
- Test large inputs.
- Test incorrect identifiers.
- Check accessibility.
- Identify actual defects.
- Fix and document genuine issues.

## Phase 5 – Finalization

- Refactor unnecessary code.
- Remove unused dependencies.
- Complete README.md.
- Run the production build.
- Prepare GitHub repository.
- Prepare Vercel deployment.
- Provide final completion report.

Do not generate fake AI chat history, artificial mistakes or fabricated test reports.

---

# 19. Development Time Allocation

Complete the assessment within approximately three hours.

| Task | Duration |
|---|---:|
| Research and architecture | 15 minutes |
| Validation engine and tests | 40 minutes |
| UI development | 50 minutes |
| Testing and bug fixing | 25 minutes |
| Documentation and deployment | 20 minutes |
| Video and submission preparation | 30 minutes |
| **Total** | **180 minutes** |

---

# 20. Final Acceptance Checklist

Before declaring the project complete, verify every item.

### Functionality

- [ ] CIN validation works correctly.
- [ ] LLPIN validation works correctly.
- [ ] State decoding works.
- [ ] Company-type decoding works.
- [ ] Incorporation year validation works.
- [ ] Listing status works.
- [ ] Detailed error messages work.
- [ ] Multiple errors are detected.
- [ ] Duplicate detection works.
- [ ] Bulk processing works.
- [ ] Historical identifiers work.
- [ ] Empty input is handled.
- [ ] Unknown identifiers are handled.

### UI/UX

- [ ] Professional visual design.
- [ ] Consistent typography.
- [ ] Proper spacing.
- [ ] Responsive mobile layout.
- [ ] Responsive desktop layout.
- [ ] Accessible buttons.
- [ ] Clear validation statuses.
- [ ] No layout overflow.
- [ ] No unnecessary animations.

### Code Quality

- [ ] Modular architecture.
- [ ] Strict TypeScript.
- [ ] Reusable components.
- [ ] Independent validation functions.
- [ ] No unnecessary duplicate code.
- [ ] Automated tests pass.
- [ ] No TypeScript errors.
- [ ] No lint errors.
- [ ] No unexpected console errors.
- [ ] Production build succeeds.

### Submission

- [ ] Public GitHub repository.
- [ ] Public live deployment.
- [ ] Complete README.
- [ ] Genuine AI chats exported as Markdown.
- [ ] All conversations inside the ai-chats folder.
- [ ] ChatGPT share links.
- [ ] Personal demonstration video.
- [ ] All links checked while logged out.

---

# 21. Final Instructions to Antigravity

Begin by analysing the complete project requirements.

Do not immediately generate the entire application.

First provide:

1. Your understanding of the assessment.
2. Proposed implementation architecture.
3. Research findings.
4. Validation rules and assumptions.
5. Important edge cases.
6. Proposed folder structure.
7. UI/UX design strategy.
8. Testing strategy.
9. Potential technical risks.

Then proceed with Phase 1 and Phase 2.

Keep the application simple enough that I can understand every major component, explain architectural decisions and modify the application during a live technical interview.

**The final product must be accurate, professionally designed, thoroughly tested and ready for public deployment.**

---

**End of Antigravity project plan.**

## Prompt:
12/27/2026, 12:17:24 PM

Make the good UI

## Response:
12/27/2026, 12:17:28 PM · gpt-6.3-astra-wm

I’ll build a working checker with a clean input area, scannable results and a mobile layout, then test it with mixed lists and invalid entries.

I’m using a blue-and-white layout with a colour-coded format guide below the input. Once you check a list, the results take that space so you can find and fix errors without scrolling past instructions.

All 53 validation tests passed, including the 10,000-line batch and historical CIN cases. I’m now connecting that logic to the interface, including a “Fix line” action that selects the exact entry in the input.

The first production build caught a font import that the installed package doesn’t provide. I’ll switch to the bundled font entry, rebuild and check the rendered page in the browser.

::browser-complete{title="Verified the correction workflow"}

The browser test confirmed that “Fix line 5” selected only the incorrect LLPIN. After I corrected it, the result changed from three valid entries to four. I also spotted a clipped line number in the empty input and will fix it before checking the phone layout.

::browser-complete{title="Checked three mobile layouts"}

I checked the layout at 320, 390 and 588 pixels and adjusted the input spacing for the smallest screen. The production build and all 53 tests pass. I’ve also packaged the source for Antigravity and am resolving a certificate error that interrupted the private deployment.

::browser-complete{title="Opened the private deployment"}

I've built a working **FileSure CIN & LLPIN Checker** with a professional, responsive UI.

### [Open the live UI preview](https://cin-llpin-checker-hk.azurebrine256.chatgpt.site)

### [FileSure-Checker-UI.zip](sandbox:/mnt/data/FileSure-Checker-UI.zip)

The ZIP contains the complete React and TypeScript source code, ready to open in Antigravity.

**Features implemented**

- Professional blue-and-white design
- Custom Mumbai skyline illustration
- Light and dark modes
- Bulk identifier validation
- Colour-coded CIN and LLPIN breakdown
- Detailed errors with Fix Line functionality
- Duplicate detection and result filters
- CSV export
- Responsive mobile layouts

**Testing:** All 53 automated tests passed, including 10,000-entry batch processing.

**Important:** The deployed preview is currently private. You'll need a public deployment and GitHub repository before submitting the FileSure assessment.

- `FileSure-Checker-UI.zip`

## Prompt:
12/27/2026, 12:59:46 PM

make whole backend plan and only according to the&#x20;

# CIN checker

Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.

FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.

**Use AI. We expect it.** Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.

There is one task. It takes about 3 hours. Send everything from the [Send your work](https://careers.filesure.in/project/send) tab by **Tuesday, 29 December at 11:59 pm India time**.

## The task: build a CIN checker

Every Indian company has a 21-character Corporate Identity Number (CIN), for example L17110MH1973PLC019786. Every LLP has an LLPIN, for example AAA-1234. Build a web page where someone pastes a list of CINs and LLPINs, one per line, and gets back what each one means:

- Valid or not (and if not, exactly what is wrong)
- Company or LLP
- Listed or unlisted
- State
- Year of incorporation
- Company type (public, private, one-person company, government company, …)

Research the CIN format yourself. Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).

**How we assess the project.** AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:

- How clear and pleasant it is to use, the first time, with no instructions
- Layout, typography, spacing and colour
- How it looks and works on a phone as well as on a laptop
- What it shows when the input is empty, wrong, or very long

## What to send

1. **Live link to the page.** It must open for anyone, without signing in.
2. **Code repository.** A public GitHub link, with all your code pushed.
3. **Your full AI chats.** Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, **and also save each chat as a Markdown file (.md)** in a folder named **ai-chats** in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
4. **A video where you show us your project,** as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.

**Without the AI chats and the video, the project is not reviewed.**

## The video: show us your project, as you would in a live interview

Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.

We’d like to hear the story of your project:

- **What you built.** Open the page and use it, the way a customer would.
- **How the parts connect.** Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
- **The decisions you made.** What did you choose, and why? What did you decide against?
- **How you steered the AI.** What did you ask for, and where did you have to change its direction?
- **What the AI got wrong.** Show us a real example.
- **How you fixed it.** How did you notice, and what did you do?

**Talk to us, don’t read to us.** In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.

**If you read from a script, we can’t take your project forward, because we can’t tell what you understand.**

## The next round: live, with your AI tools

If we shortlist you, we meet for 30 minutes on a video call. You share your screen, and we ask you to change something in your own page, live, using whatever AI tools you like, while you talk us through it.

## What we look at

- **Does it work?** We’ll paste in tricky numbers.
- **Is it well designed?** Would a first-time visitor understand it and enjoy it?
- **How do you prompt?** Clear asks, good context, steering the AI when it goes wrong, not just accepting its first answer.
- **Do you understand what you built?** Can you explain it simply?

generate plan for theproject&#x20;

## Response:
12/27/2026, 12:59:37 PM · gpt-6-2

# FileSure - CIN &amp; LLPIN Checker

## Complete Project Architecture &amp; Backend Implementation Plan

This plan is strictly aligned with the original FileSure assessment. No unnecessary features, complicated infrastructure, paid APIs or functionality outside the project scope.

**The most important architectural decision\:** FileSure requires a web page that validates and decodes identification numbers, not a company-record retrieval system. Therefore, a separate backend server is unnecessary. We can build a robust TypeScript validation engine that acts as the application's business logic layer and runs entirely in the browser.

This gives you a simpler architecture, faster processing, free hosting and fewer points of failure.

Copy the following plan into Antigravity.

---

# 1\. Project Mission

Act as a senior full-stack software engineer, system architect and QA engineer.

Build a production-quality CIN and LLPIN checker for the FileSure take-home assessment.

The application must allow users to paste multiple CINs and LLPINs, one per line, validate each identifier independently and decode all information available within the identifier.

Follow the original FileSure assessment strictly. Do not introduce unnecessary features or overengineer the solution.

The entire project should be achievable within approximately three hours.

# 2\. Assessment Priorities

---

**Total assessment score**

**100 marks**

Prioritize correctness, maintainability, thoughtful AI usage and a professional user experience.

# 3\. Project Scope

## Mandatory requirements

| Requirement | Implementation |
|--------|--------|
| Bulk input | One identifier per line |
| CIN validation | Validate all 21 characters |
| LLPIN validation | Validate letters, hyphen and digits |
| Validity | Valid or invalid |
| Error reporting | Exact reason for invalidity |
| Entity type | Company or LLP |
| Listing status | Listed, unlisted or not applicable |
| State | Decode CIN state code |
| Incorporation year | Decode CIN year |
| Company type | Decode company classification |
| Empty input | Helpful initial state |
| Incorrect input | Detailed validation errors |
| Very long input | Efficient batch processing |
| Responsive design | Mobile and desktop |
| Deployment | Public, free hosting |

## Strictly out of scope

Do not implement\:

- User authentication or registration
- Database or persistent storage
- Payment systems
- Company financial information
- Director information
- MCA document retrieval
- Company name lookup
- External AI integration
- Admin dashboards
- Live MCA scraping
- Subscription systems
- Unnecessary microservices

The task is identifier validation and decoding, not verification of a company's existence.

---

# 4\. Technology Stack

| Layer | Technology |
|--------|--------|
| Frontend | React |
| Programming language | TypeScript |
| Build system | Vite |
| Business logic | Pure TypeScript functions |
| State management | React hooks |
| Validation | Regular expressions and segment validators |
| Reference data | Static TypeScript mappings |
| Styling | CSS |
| Unit testing | Vitest |
| Version control | Git |
| Repository | GitHub |
| Deployment | Vercel or GitHub Pages |
| Database | Not required |
| Backend server | Not required |
| External API | Not required |

Use the existing frontend design if available. Inspect the existing project before creating or replacing files.

---

# 5\. Complete System Architecture

All processing takes place inside the browser. No server, database or network request is required for validation.

## Architecture principles

Separate the application into four logical layers.

| Layer | Responsibility |
|--------|--------|
| Presentation | Input and results interface |
| Application | Coordinate batch validation |
| Domain | Identifier validation and decoding |
| Reference data | State and company-type mappings |

The validation engine must not depend on React. It should be possible to test the entire business logic without launching the website.

---

# 6\. Recommended Project Structure

```text
filesure-cin-checker/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Header.tsx
│   │   ├── IdentifierInput.tsx
│   │   ├── ResultsTable.tsx
│   │   ├── ResultCard.tsx
│   │   ├── ResultSummary.tsx
│   │   └── FormatGuide.tsx
│   │
│   ├── domain/
│   │   ├── normalizeInput.ts
│   │   ├── detectIdentifier.ts
│   │   ├── validateCIN.ts
│   │   ├── validateLLPIN.ts
│   │   ├── validateIdentifier.ts
│   │   └── validateBatch.ts
│   │
│   ├── data/
│   │   ├── stateCodes.ts
│   │   └── companyTypes.ts
│   │
│   ├── types/
│   │   └── validation.ts
│   │
│   ├── styles/
│   │   └── global.css
│   │
│   ├── App.tsx
│   └── main.tsx
│
├── tests/
│   ├── cin.test.ts
│   ├── llpin.test.ts
│   ├── batch.test.ts
│   └── edgeCases.test.ts
│
├── ai-chats/
├── README.md
├── .gitignore
├── package.json
├── tsconfig.json
└── vite.config.ts
```

Do not create unnecessary abstraction layers, repositories, controllers or service classes.

---

# 7\. Backend Module 1 - Input Normalization

**File\:** `src/domain/normalizeInput.ts`

### Responsibilities

Convert raw multiline input into a structured collection of identifiers.

Normalization rules\:

- Split input by line breaks.
- Support Windows and Unix line endings.
- Remove surrounding whitespace.
- Convert ASCII lowercase letters to uppercase.
- Ignore blank lines.
- Preserve original input values.
- Preserve original line numbers.
- Do not remove internal spaces.
- Do not silently correct incorrect characters.
- Do not automatically replace O with 0 or I with 1.

### Input example

```text
  l17110mh1973plc019786

aaa-1234
ABC-12O4
```

### Expected normalized output

```json
[
  {
    "lineNumber": 1,
    "original": "  l17110mh1973plc019786",
    "normalized": "L17110MH1973PLC019786"
  },
  {
    "lineNumber": 3,
    "original": "aaa-1234",
    "normalized": "AAA-1234"
  },
  {
    "lineNumber": 4,
    "original": "ABC-12O4",
    "normalized": "ABC-12O4"
  }
]
```

The original line numbers must remain accurate even when blank lines are ignored.

---

# 8\. Backend Module 2 - Identifier Detection

**File\:** `src/domain/detectIdentifier.ts`

The detection module determines which validator should process the identifier.

Supported categories\:

```typescript
type IdentifierKind =
  | "CIN"
  | "LLPIN"
  | "UNKNOWN";
```

### Detection strategy

First check exact structural patterns. If the identifier does not match, use its length and character arrangement to identify the likely format and provide meaningful errors.

| Input | Detected format |
|--------|--------|
| L17110MH1973PLC019786 | CIN |
| U62099KA2024PTC194183 | CIN |
| AAA-1234 | LLPIN |
| LLP-1234 | LLPIN |
| UAA-1234 | LLPIN |
| AAA1234 | Malformed LLPIN |
| X17110MH1973PLC019786 | Malformed CIN |
| ABC-12O4 | Malformed LLPIN |
| HELLO | Unknown |

### Critical requirement

Do not classify an identifier as a CIN simply because it begins with L or U.

An LLPIN can also begin with either of those letters.

For genuinely ambiguous malformed inputs, report an unknown or ambiguous format rather than claiming an entity type with certainty.

---

# 9\. Backend Module 3 - CIN Validation Engine

**File\:** `src/domain/validateCIN.ts`

A Corporate Identity Number contains exactly 21 characters.

## CIN structure

## Character positions

| Segment | Positions | Length |
|--------|--------|--------|
| Listing status | 1 | 1 |
| Industry code | 2-6 | 5 |
| State code | 7-8 | 2 |
| Incorporation year | 9-12 | 4 |
| Company type | 13-15 | 3 |
| Registration number | 16-21 | 6 |

### Structural regular expression

```typescript
const CIN_PATTERN =
  /^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$/;
```

Do not rely exclusively on this regular expression. Validate each segment individually to provide exact error messages.

## 9.1 Length validation

Expected length: 21 characters.

If the length is incorrect, report\:

```text
CIN must contain exactly 21 characters.
Received 20 characters.
```

Avoid producing misleading segment errors when incorrect length makes the character positions unreliable.

## 9.2 Listing status validation

| Code | Meaning |
|--------|--------|
| L | Listed |
| U | Unlisted |

Example error\:

```text
Position 1: Expected L or U, received X.
```

The listing status is decoded from the identifier, not independently verified as the company's current stock exchange status.

## 9.3 Industry code validation

Positions 2-6 must contain exactly five ASCII digits.

```typescript
const industryCode = cin.slice(1, 6);
```

Validate using\:

```typescript
/^[0-9]{5}$/
```

Preserve leading zeros.

Industry descriptions are not required by the assessment. Do not introduce an unverified industry classification dataset.

## 9.4 State code validation

```typescript
const stateCode = cin.slice(6, 8);
```

Check that the state code contains two English letters and exists in the verified state-code mapping.

Unknown codes must generate a specific error.

```text
Positions 7-8: State code ZZ is not recognised.
```

## 9.5 Incorporation year validation

```typescript
const year = cin.slice(8, 12);
```

Rules\:

- Exactly four digits.
- Cannot be year 0000.
- Cannot be later than the current year.
- Support historical companies incorporated before 1900.
- Do not impose an arbitrary minimum year without research evidence.
- Calculate the current year dynamically in Indian time.

Example\:

```text
Positions 9-12: Incorporation year 2099
cannot be in the future.
```

Allow the current year to be injected into the validation function for deterministic automated tests.

## 9.6 Company-type validation

```typescript
const companyTypeCode = cin.slice(12, 15);
```

Check the code against the researched company-type mapping.

Example\:

```text
Positions 13-15: Company type XYZ
is not recognised.
```

## 9.7 Registration number validation

```typescript
const registrationNumber = cin.slice(15, 21);
```

Rules\:

- Exactly six ASCII digits.
- Preserve leading zeros.
- Do not convert to an integer.

Example\:

```text
Positions 16-21: Registration number
must contain six digits.
```

---

# 10\. Backend Module 4 - State Code Reference Data

**File\:** `src/data/stateCodes.ts`

Create a static, immutable state-code dictionary.

Use the following as a starting point for research, not as an automatically authoritative or exhaustive mapping.

| Code | State or union territory |
|--------|--------|
| AN | Andaman and Nicobar Islands |
| AP | Andhra Pradesh |
| AR | Arunachal Pradesh |
| AS | Assam |
| BR | Bihar |
| CH | Chandigarh |
| CT | Chhattisgarh |
| DL | Delhi |
| GA | Goa |
| GJ | Gujarat |
| HR | Haryana |
| HP | Himachal Pradesh |
| JK | Jammu and Kashmir |
| JH | Jharkhand |
| KA | Karnataka |
| KL | Kerala |
| MH | Maharashtra |
| PN | Maharashtra |
| MP | Madhya Pradesh |
| MN | Manipur |
| ML | Meghalaya |
| MZ | Mizoram |
| NL | Nagaland |
| OR | Odisha |
| PB | Punjab |
| RJ | Rajasthan |
| SK | Sikkim |
| TN | Tamil Nadu |
| TZ | Tamil Nadu |
| TG | Telangana |
| TR | Tripura |
| UP | Uttar Pradesh |
| UR | Uttarakhand |
| WB | West Bengal |
| PY | Puducherry |
| LD | Lakshadweep |

Research remaining union territories, historical codes and registrar-specific variations.

### Important research requirements

Do not assume that CIN state codes are identical to GST, vehicle registration or ISO state codes.

Support verified historical and regional codes. In particular, investigate `PN` and `TZ`, which appear in existing CIN records.

Maintain source references in the README.

Example implementation\:

```typescript
export const STATE_CODES:
  Readonly<Record<string, string>> = Object.freeze({
    MH: "Maharashtra",
    KA: "Karnataka",
    DL: "Delhi",
    TN: "Tamil Nadu"
  });
```

Populate the complete mapping after verifying the research.

---

# 11\. Backend Module 5 - Company Type Reference Data

**File\:** `src/data/companyTypes.ts`

Research and implement all supported CIN company classification codes.

| Code | Classification to verify |
|--------|--------|
| PLC | Public Limited Company |
| PTC | Private Limited Company |
| OPC | One Person Company |
| GOI | Central Government Company |
| SGC | State Government Company |
| NPL | Non-Profit Company |
| FTC | Foreign-owned Private Limited Company |
| FLC | Foreign-owned Public Limited Company |
| GAP | Public Guarantee and Association Company |
| GAT | Private Guarantee and Association Company |
| ULL | Public Unlimited Company |
| ULT | Private Unlimited Company |

Verify the exact official meanings and any additional historical codes before implementation.

Do not infer company classification from listing status. A public limited company can be unlisted.

Store each code and its display name in a central dictionary rather than duplicating mappings throughout the application.

---

# 12\. Backend Module 6 - LLPIN Validation Engine

**File\:** `src/domain/validateLLPIN.ts`

An LLP Identification Number follows the format\:

# AAA

# \-

# 1234

3 letters

Positions 1-3

Hyphen

Position 4

4 digits

Positions 5-8

### Regular expression

```typescript
const LLPIN_PATTERN =
  /^[A-Z]{3}-[0-9]{4}$/;
```

### Validation rules

| Segment | Rule |
|--------|--------|
| Total length | Exactly 8 characters |
| Prefix | Three ASCII letters |
| Separator | One hyphen |
| Suffix | Four ASCII digits |

### Error handling

| Input | Expected error |
|--------|--------|
| AAA1234 | Missing hyphen after the first three letters |
| 123-4567 | Prefix must contain three letters |
| ABC\@1234 | Fourth character must be a hyphen |
| ABC-12O4 | Suffix must contain four digits |
| ABC-123 | Suffix contains too few digits |
| ABC-12345 | Suffix contains too many digits |

### Decoded output

| Field | Value |
|--------|--------|
| Entity type | LLP |
| Company type | Limited Liability Partnership |
| Listing status | Not applicable |
| State | Not encoded |
| Incorporation year | Not encoded |

**Critical\:** An LLPIN does not encode the state or incorporation year. Do not fabricate this information or attempt to derive it from the alphabetical prefix.

---

# 13\. Backend Module 7 - Data Models

**File\:** `src/types/validation.ts`

Use strict TypeScript interfaces and discriminated unions.

```typescript
export type IdentifierKind =
  | "CIN"
  | "LLPIN"
  | "UNKNOWN";

export type EntityType =
  | "Company"
  | "LLP";

export type ListingStatus =
  | "Listed"
  | "Unlisted";

export interface InputEntry {
  lineNumber: number;
  original: string;
  normalized: string;
}

export interface ValidationError {
  code: string;
  field: string;
  message: string;
  startPosition?: number;
  endPosition?: number;
}

export interface DecodedCompany {
  entityType: "Company";
  listingStatus: ListingStatus;
  industryCode: string;
  stateCode: string;
  state: string;
  incorporationYear: number;
  companyTypeCode: string;
  companyType: string;
  registrationNumber: string;
}

export interface DecodedLLP {
  entityType: "LLP";
  listingStatus: null;
  state: null;
  incorporationYear: null;
  companyType: "Limited Liability Partnership";
}

export type DecodedIdentifier =
  | DecodedCompany
  | DecodedLLP;

export type ValidationResult = InputEntry & (
  | {
      valid: true;
      kind: "CIN";
      data: DecodedCompany;
      errors: [];
    }
  | {
      valid: true;
      kind: "LLPIN";
      data: DecodedLLP;
      errors: [];
    }
  | {
      valid: false;
      kind: IdentifierKind;
      data: null;
      errors: ValidationError[];
    }
);

export interface BatchResult {
  total: number;
  valid: number;
  invalid: number;
  results: ValidationResult[];
}
```

Use `null` for information that is unavailable or not encoded. The presentation layer should translate it into meaningful labels.

Do not use empty strings or zero as substitutes for unavailable incorporation years.

---

# 14\. Backend Module 8 - Error Handling System

Every validation error should have a stable machine-readable code and a human-readable explanation.

| Error code | Meaning |
|--------|--------|
| INVALID\_LENGTH | Incorrect identifier length |
| INVALID\_LISTING\_STATUS | Listing character is not L or U |
| INVALID\_INDUSTRY\_CODE | Industry segment is not numeric |
| INVALID\_STATE\_FORMAT | State segment is not alphabetical |
| UNKNOWN\_STATE\_CODE | State code not recognised |
| INVALID\_YEAR\_FORMAT | Year contains invalid characters |
| INVALID\_YEAR | Year is not meaningful |
| FUTURE\_YEAR | Incorporation year is in the future |
| INVALID\_COMPANY\_TYPE\_FORMAT | Company-type segment is malformed |
| UNKNOWN\_COMPANY\_TYPE | Company type not recognised |
| INVALID\_REGISTRATION\_NUMBER | Registration number is not numeric |
| INVALID\_LLPIN\_PREFIX | LLPIN prefix is malformed |
| INVALID\_LLPIN\_SEPARATOR | Missing or incorrect hyphen |
| INVALID\_LLPIN\_SUFFIX | LLPIN suffix is malformed |
| INTERNAL\_WHITESPACE | Unexpected internal whitespace |
| MULTIPLE\_IDENTIFIERS | More than one identifier on a line |
| UNKNOWN\_FORMAT | Identifier format cannot be recognised |

### Multiple-error example

Input\:

```text
X17110ZZ1973PLC01978A
```

Expected result\:

```json
{
  "valid": false,
  "kind": "CIN",
  "data": null,
  "errors": [
    {
      "code": "INVALID_LISTING_STATUS",
      "field": "listingStatus",
      "message": "Expected L or U, received X.",
      "startPosition": 1,
      "endPosition": 1
    },
    {
      "code": "UNKNOWN_STATE_CODE",
      "field": "state",
      "message": "State code ZZ is not recognised.",
      "startPosition": 7,
      "endPosition": 8
    },
    {
      "code": "INVALID_REGISTRATION_NUMBER",
      "field": "registrationNumber",
      "message": "Registration number must contain six digits.",
      "startPosition": 16,
      "endPosition": 21
    }
  ]
}
```

Collect independent validation errors instead of stopping at the first error.

---

# 15\. Backend Module 9 - Main Validation Service

**File\:** `src/domain/validateIdentifier.ts`

This module connects identifier detection with the appropriate validation engine.

```typescript
function validateIdentifier(
  entry: InputEntry,
  currentYear: number
): ValidationResult {

  const kind = detectIdentifier(entry.normalized);

  switch (kind) {
    case "CIN":
      return validateCIN(entry, currentYear);

    case "LLPIN":
      return validateLLPIN(entry);

    default:
      return createUnknownFormatResult(entry);
  }
}
```

The function must be pure, predictable and independently testable.

It must not modify the original input, perform network requests or depend on browser UI state.

---

# 16\. Backend Module 10 - Batch Processing

**File\:** `src/domain/validateBatch.ts`

This module acts as the primary entry point for the entire validation engine.

### Function contract

```typescript
function validateBatch(
  rawInput: string,
  currentYear: number
): BatchResult;
```

### Processing workflow

```mermaid
flowchart TD
    A[Receive multiline text] --> B[Normalize and split lines]
    B --> C[Ignore blank lines]
    C --> D[Validate each identifier]
    D --> E[Collect decoded data and errors]
    E --> F[Calculate summary]
    F --> G[Return structured batch result]
```

### Processing requirements

- Process every non-empty line.
- Preserve input order.
- Preserve original line numbers.
- Validate repeated identifiers independently.
- Do not discard duplicates.
- Do not stop processing when an invalid identifier is found.
- Calculate valid and invalid counts.
- Return results without modifying the original input.

### Performance requirements

Use linear-time processing relative to the total input size.

Target at least 10,000 identifiers in a batch as a project performance goal, not an official FileSure requirement.

For large result sets, render a limited number of results per page rather than mounting thousands of DOM elements simultaneously.

Introduce Web Workers only if actual performance measurements demonstrate that synchronous processing causes noticeable freezing.

---

# 17\. Complete Backend Output Example

### Input

```text
L17110MH1973PLC019786
AAA-1234
ABC-12O4
```

### Expected output

```json
{
  "total": 3,
  "valid": 2,
  "invalid": 1,
  "results": [
    {
      "lineNumber": 1,
      "original": "L17110MH1973PLC019786",
      "normalized": "L17110MH1973PLC019786",
      "valid": true,
      "kind": "CIN",
      "data": {
        "entityType": "Company",
        "listingStatus": "Listed",
        "industryCode": "17110",
        "stateCode": "MH",
        "state": "Maharashtra",
        "incorporationYear": 1973,
        "companyTypeCode": "PLC",
        "companyType": "Public Limited Company",
        "registrationNumber": "019786"
      },
      "errors": []
    },
    {
      "lineNumber": 2,
      "original": "AAA-1234",
      "normalized": "AAA-1234",
      "valid": true,
      "kind": "LLPIN",
      "data": {
        "entityType": "LLP",
        "listingStatus": null,
        "state": null,
        "incorporationYear": null,
        "companyType": "Limited Liability Partnership"
      },
      "errors": []
    },
    {
      "lineNumber": 3,
      "original": "ABC-12O4",
      "normalized": "ABC-12O4",
      "valid": false,
      "kind": "LLPIN",
      "data": null,
      "errors": [
        {
          "code": "INVALID_LLPIN_SUFFIX",
          "field": "suffix",
          "message": "Last four characters must be digits.",
          "startPosition": 5,
          "endPosition": 8
        }
      ]
    }
  ]
}
```

This structured output becomes the contract between the backend logic and the frontend.

---

# 18\. Frontend Integration

The frontend should call only the batch validation service instead of implementing its own validation rules.

```typescript
const handleCheck = () => {
  const currentYear = Number(
    new Intl.DateTimeFormat("en-IN", {
      year: "numeric",
      timeZone: "Asia/Kolkata"
    }).format(new Date())
  );

  const result = validateBatch(input, currentYear);

  setBatchResult(result);
};
```

### Expected UI behaviour

**CIN &amp; LLPIN Checker**

Validate Indian business identifiers

---

Enter identifiers

3 identifiers · One per line

Check identifiers

---

**L17110MH1973PLC019786**

Company · Listed

State

**Maharashtra**

Incorporation year

**1973**

Company type

Public Limited Company

**AAA-1234**

Limited Liability Partnership

State and year are not encoded in LLPIN.

**ABC-12O4**

Invalid suffix: positions 5-8 must contain four digits.

Format validation only. Company registration and current status are not verified.

This is the proposed results presentation, not a screenshot of the implemented application.

### UI states

| State | Expected behaviour |
|--------|--------|
| Empty | Show examples and helpful placeholder |
| Whitespace only | Treat as empty |
| Valid input | Show decoded information |
| Invalid input | Show exact errors |
| Mixed input | Show all results independently |
| Long input | Paginate results if necessary |
| Edited input | Clear or mark previous results as outdated |
| Mobile | Use readable stacked result cards |

Keep the interface focused on the task.

---

# 19\. Testing Strategy

Create automated tests before completing frontend integration.

## CIN test cases

| Input | Expected |
|--------|--------|
| `L17110MH1973PLC019786` | Valid, listed, Maharashtra |
| `U62099KA2024PTC194183` | Valid format, unlisted, Karnataka |
| `U74140DL2015OPC284935` | Valid format, OPC |
| `L17110ZZ1973PLC019786` | Unknown state |
| `X17110MH1973PLC019786` | Invalid listing status |
| `L1711AMH1973PLC019786` | Invalid industry code |
| `L17110MH2099PLC019786` | Future year when tested in 2026 |
| `L17110MH0000PLC019786` | Invalid year |
| `L17110MH1973XYZ019786` | Unknown company type |
| `L17110MH1973PLC01978A` | Invalid registration number |
| `L17110MH1973PLC01978` | Incorrect length |
| `l17110mh1973plc019786` | Valid after normalization |

## LLPIN test cases

| Input | Expected |
|--------|--------|
| `AAA-1234` | Valid format |
| `abc-1234` | Valid after normalization |
| `LLP-1234` | Valid LLPIN format |
| `UAA-1234` | Valid LLPIN format |
| `AAA1234` | Missing hyphen |
| `AAA-123` | Incorrect suffix length |
| `AAA-12345` | Incorrect suffix length |
| `ABC-12O4` | Invalid numerical suffix |
| `123-4567` | Invalid alphabetical prefix |
| `ABC@1234` | Incorrect separator |
| `ABC -1234` | Unexpected whitespace |

## Batch and edge-case testing

| Scenario | Expected behaviour |
|--------|--------|
| Empty string | Zero results |
| Blank lines | Ignored |
| Windows line endings | Correctly processed |
| Leading spaces | Normalized |
| Internal spaces | Rejected |
| Repeated identifiers | Preserved |
| Mixed CIN and LLPIN | Correct classification |
| Multiple errors | All independent errors returned |
| Historical incorporation year | Not arbitrarily rejected |
| Current incorporation year | Accepted |
| Unicode lookalike digits | Rejected |
| HTML or JavaScript input | Displayed safely as text |
| Two identifiers on one line | Meaningful error |
| 10,000 identifiers | Complete processing |

Aim for approximately 40-50 meaningful automated tests, including verified historical state and company-type codes.

Do not fabricate test results or change expected results merely to make the implementation pass.

---

# 20\. Interactive Validation Reference

Use this simplified structural checker to understand how the identifier segments work before implementing the complete engine.

## Identifier logic preview

[Input placeholder: Enter a CIN or LLPIN] (Current value unavailable.)

---

Illustrative checker with limited reference mappings and a fixed 2026 year boundary. The production engine must use complete researched mappings and dynamic year validation.

---

# 21\. Security and Privacy

The application handles public corporate identifiers, but should still follow good engineering practices.

| Risk | Prevention |
|--------|--------|
| HTML injection | Render input as plain React text |
| Unnecessary data collection | Do not store submitted identifiers |
| External data exposure | Process entirely in the browser |
| Excessive input | Efficient batch processing |
| Application freezing | Measure performance and paginate results |
| Incorrect business information | Clearly state validation limitations |
| Dependency vulnerabilities | Minimize dependencies |

Do not introduce authentication, API keys, secrets or environment variables unless there is a genuine technical requirement.

---

# 22\. Research and Documentation

Antigravity must research the CIN and LLPIN formats before implementing the final reference mappings.

Prioritize official sources such as the [mca.gov.in](https://www.mca.gov.in/?utm_source=chatgpt.com), government publications and actual corporate filings.

Create a README containing\:

- Project overview and live link
- Installation and execution instructions
- System architecture
- CIN and LLPIN structure
- Validation rules
- State and company-type mapping sources
- Error-handling approach
- Testing instructions and actual results
- Architecture decisions
- Known limitations
- Deployment instructions

### Mandatory disclaimer

> This application validates and decodes CIN and LLPIN formats. A structurally valid identifier does not guarantee that the entity exists, is currently registered, active or listed. Verify official company information through MCA records.

---

# 23\. Three-Hour Development Roadmap

# 180 minutes

Total development budget

## Phase 1 - Research and architecture

Verify identifier formats, mappings, historical cases and assumptions.

**Checkpoint\:** Present research findings and proposed validation rules for my approval.

## Phase 2 - Backend implementation

Implement all domain modules, data models, reference mappings and unit tests.

**Checkpoint\:** Run automated tests and show actual results before connecting the UI.

## Phase 3 - Frontend integration

Connect the existing UI to the batch validation engine. Implement empty, valid, invalid, mixed and long-input states.

**Checkpoint\:** Demonstrate the working application.

## Phase 4 - Quality assurance

Test tricky identifiers, mobile layouts, accessibility and large batches. Identify genuine issues and fix them.

## Phase 5 - Deployment

Complete documentation, production build, public GitHub repository and public hosting.

## Phase 6 - Submission

Export genuine AI conversations, record the demonstration video and verify all public links.

---

# 24\. Deployment Plan

Use Vercel for straightforward static hosting.

### Production checks

```bash
npm install
npm run test
npm run lint
npm run build
npm run preview
```

Configure these scripts in `package.json` if they are not already present.

### Vercel configuration

| Setting | Value |
|--------|--------|
| Framework | Vite |
| Install command | npm install |
| Build command | npm run build |
| Output directory | dist |
| Environment variables | None |
| Authentication | Disabled for public deployment |

Push the complete project to a public GitHub repository.

Open the deployed website in an incognito browser and verify that it works without signing in.

---

# 25\. AI Steering Strategy

This is the highest-weighted category in the assessment. Do not ask Antigravity to build everything in a single uncontrolled execution.

Use these prompts at appropriate stages.

**Prompt 1 - Research**

```text
Research CIN and LLPIN formats before coding.

Verify state codes, historical codes and company
classification codes using reliable sources.

Separate confirmed facts from implementation
assumptions.

Explain any uncertainty and do not invent rules.

Wait for my approval before implementation.
```

**Prompt 2 - Architecture**

```text
Implement the validation engine as independent
TypeScript functions.

Keep React separate from the business logic.

Explain why a backend server and database are
unnecessary for this assessment.

Implement structured results and detailed errors.
```

**Prompt 3 - Testing**

```text
Act as an independent QA engineer.

Challenge the validation engine with malformed
identifiers, historical state codes, LLPINs
beginning with L or U, incorrect years, lowercase
input and very large batches.

Report genuine failures and their root causes.

Do not modify test expectations just to pass.
```

**Prompt 4 - Frontend integration**

```text
Connect the existing frontend to the tested
validation engine.

Preserve the professional design.

Ensure all required decoded fields and exact
validation errors are visible on mobile and desktop.

Do not introduce unrelated features.
```

**Prompt 5 - Final review**

```text
Review the complete project strictly against
the original FileSure assessment.

Identify missing requirements, incorrect
assumptions, unnecessary complexity and
potential bugs.

Run all tests and the production build.

Report actual results and remaining limitations.
```

These prompts should guide real development conversations. Do not manufacture AI mistakes or artificial chat histories for the assessment.

---

# 26\. Final Assessment Checklist

# / completed

%

# 27\. Final Instructions to Antigravity

```text
Build this project strictly according to the
original FileSure assessment.

The project is a CIN and LLPIN format validator
and decoder, not a company information platform.

Use the existing UI if available.

Do not introduce a backend server, database,
authentication or external API unless a verified
requirement makes it necessary.

Implement the business logic as a modular,
client-side TypeScript validation engine.

Research all identifier rules and reference mappings.

Prioritize accurate validation, meaningful errors,
simple architecture, responsive design and testing.

Work in phases and stop at review checkpoints.

Explain important architectural decisions so I can
understand and modify the project during an interview.

Do not fabricate research, test results, AI chats,
development mistakes or deployment status.

Finish with a public-deployment-ready application,
complete source code, tests and documentation.
```

---

## Final architecture decision

| Decision | Reason |
|--------|--------|
| Client-side backend logic | No server required for decoding |
| Static reference mappings | Fast, deterministic and free |
| Pure validation functions | Easy to test and modify |
| TypeScript | Strongly typed input and output |
| No database | No persistence requirement |
| No MCA API | Assessment requires decoding, not live verification |
| Vercel hosting | Simple public deployment |
| Minimal dependencies | Easier maintenance and live interview changes |

**The goal is not to build the biggest project. It is to build the most reliable, understandable and polished solution to the exact problem FileSure has given you.**

The architectural choices, 10,000-entry performance target and suggested test count are proposed implementation decisions, not official FileSure requirements. The reference mappings still require source verification, and this plan does not claim that a new implementation has been built or tested.

**Submission deadline\:** Tuesday, 29 December 2026, 11:59 PM IST.

[careers.filesure.in](https://careers.filesure.in/project/send?utm_source=chatgpt.com)

## Prompt:
12/27/2026, 1:03:09 PM

make the backend and frontend plan UI and database and connection

## Response:
12/27/2026, 1:02:59 PM · gpt-6-2

# FileSure - CIN &amp; LLPIN Checker

## Complete Full-Stack Project Implementation Plan

This is a complete development blueprint covering the **frontend, UI/UX, backend, database, REST APIs, system connections, testing and deployment**, ready to give to Antigravity.

The architecture remains focused on the original FileSure assessment.

Although FileSure does not explicitly require a backend server or database, this version includes both as requested. The database will store researched reference mappings rather than unnecessary user information or company records.

---

# 1\. Project Overview

**Project name\:** FileSure CIN &amp; LLPIN Checker

**Objective\:** Build a professional web application that validates and decodes Indian Corporate Identity Numbers (CINs) and Limited Liability Partnership Identification Numbers (LLPINs) in bulk.

**Target users\:** Chartered accountants, lawyers, compliance professionals and business owners.

**Core functionality\:**

- Accept multiple CINs and LLPINs, one per line.
- Validate each identifier independently.
- Explain exactly why an identifier is invalid.
- Identify companies and LLPs.
- Decode listed or unlisted status.
- Decode state and incorporation year.
- Decode company classification.
- Handle empty, malformed and very long inputs.
- Provide a responsive mobile and desktop experience.

# 2\. Technology Stack

| Layer | Technology |
|--------|--------|
| Frontend | React.js + TypeScript |
| Build tool | Vite |
| UI styling | Tailwind CSS |
| UI components | shadcn/ui |
| Icons | Lucide React |
| Backend | Node.js + Express.js |
| API architecture | REST API |
| Database | PostgreSQL |
| Database hosting | Supabase |
| Database connection | Supabase JS SDK |
| Request validation | Zod |
| Frontend API connection | Fetch API |
| Backend testing | Vitest + Supertest |
| Browser testing | Playwright |
| Frontend hosting | Vercel |
| Backend hosting | Vercel Functions |
| Version control | GitHub |

Use TypeScript throughout the frontend and backend to maintain consistent data types.

---

# 3\. Complete System Architecture

```svg
<svg viewBox="0 0 350 560" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="70" y="10" width="210" height="55" rx="9" fill="#2563EB" /><text x="175" y="32" font-size="13" font-weight="600" fill="#FFFFFF" text-anchor="middle">User Browser</text><text x="175" y="48" font-size="10" fill="#DBEAFE" text-anchor="middle">Desktop / Mobile</text><path d="M175 65 V87" stroke="#94A3B8" stroke-width="1.5" /><rect x="45" y="87" width="260" height="66" rx="9" fill="#2563EB" fill-opacity=".09" stroke="#2563EB" /><text x="175" y="108" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">Frontend - React</text><text x="175" y="125" font-size="10" fill="currentColor" text-anchor="middle">Input · Results · Filters · UI State</text><text x="175" y="140" font-size="10" fill="#64748B" text-anchor="middle">Vercel Hosting</text><path d="M175 153 V194" stroke="#94A3B8" stroke-width="1.5" /><path d="M170 188 L175 194 L180 188" stroke="#94A3B8" fill="none" /><text x="185" y="171" font-size="9" fill="currentColor">HTTPS / JSON</text><rect x="45" y="194" width="260" height="59" rx="9" fill="#0D9488" fill-opacity=".1" stroke="#0D9488" /><text x="175" y="215" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">Backend - Express REST API</text><text x="175" y="233" font-size="10" fill="currentColor" text-anchor="middle">Request validation · Error handling</text><path d="M175 253 V277" stroke="#94A3B8" stroke-width="1.5" /><rect x="45" y="277" width="260" height="62" rx="9" fill="#7C3AED" fill-opacity=".09" stroke="#7C3AED" /><text x="175" y="298" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">Validation Service</text><text x="175" y="315" font-size="10" fill="currentColor" text-anchor="middle">Normalize · Detect · Validate · Decode</text><text x="175" y="329" font-size="10" fill="currentColor" text-anchor="middle">Batch processing</text><path d="M175 339 V355 H85 V371 M175 355 H265 V371" stroke="#94A3B8" fill="none" /><rect x="9" y="371" width="152" height="49" rx="7" fill="#64748B" fill-opacity=".1" stroke="#94A3B8" /><text x="85" y="391" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">CIN Validator</text><text x="85" y="407" font-size="10" fill="currentColor" text-anchor="middle">Six identifier segments</text><rect x="189" y="371" width="152" height="49" rx="7" fill="#64748B" fill-opacity=".1" stroke="#94A3B8" /><text x="265" y="391" font-size="12" font-weight="600" fill="currentColor" text-anchor="middle">LLPIN Validator</text><text x="265" y="407" font-size="10" fill="currentColor" text-anchor="middle">Letters · Hyphen · Digits</text><path d="M85 420 V443 H175 V459" stroke="#94A3B8" fill="none" /><rect x="45" y="459" width="260" height="82" rx="10" fill="#16A34A" fill-opacity=".09" stroke="#16A34A" /><text x="175" y="480" font-size="13" font-weight="600" fill="currentColor" text-anchor="middle">PostgreSQL - Supabase</text><text x="175" y="498" font-size="10" fill="currentColor" text-anchor="middle">State codes · Company types</text><text x="175" y="513" font-size="10" fill="currentColor" text-anchor="middle">Research sources · Reference mappings</text><text x="175" y="529" font-size="10" fill="#64748B" text-anchor="middle">Cached reference data</text></svg>
```

The frontend communicates with the backend through HTTPS. The backend validates identifiers using pure functions and cached database reference mappings.

## Architecture principles

Use a modular monolith instead of microservices.

Maintain separation between\:

- Presentation layer
- API communication layer
- Business logic layer
- Database access layer
- Reference data layer

The frontend should never contain database credentials or connect directly to privileged database operations.

---

# 4\. Frontend UI/UX Design Plan

Design the website as a premium corporate compliance tool that could realistically be integrated into FileSure.

## 4.1 Design inspiration

[![Hyperkit – The Minimal SaaS Figma UI Kit by Erol Mujak on Dribbble](https://images.openai.com/static-rsc-4/Q2BwDdEoWXybj0dtKbiOeZDYpNthfdwxzWgux8nUxx388oA2JfikA3oGdaN4kFwy_q0kJEqTqcOq1VgzZcGXq6C2GcMPu6MyhBB1_aFoeDAgUGS9vg6B5DAQQaiR7JFMOqd5nre1yHcGlPSnUh8jgR2Rlx9n1k8-vnH3lMaXb5arCohQh_M8pH183MKo-MmW?purpose=fullsize)](https://dribbble.com/shots/22402644-Hyperkit-The-Minimal-SaaS-Figma-UI-Kit)

**Linear**

Minimalism and typography

[![Create an E-Commerce store from your Stripe products](https://images.openai.com/static-rsc-4/K0NCXYYRCavIkvCRohcq2mjNbmg3I55qziVzLHdOfV6BiZd6l7sNBPDpd84Og9VDkrSpwx_ujH3pencO5GH01mSmAZUjj5E3wSCskakEDZlBP31E-RFW2DAMkf2Z6cfaUXAdEAorF3znrNUwqeS6VbeP_KFojXHuSaB4wHIPmHHT29KOAGFhxaKnPF_LK83j?purpose=fullsize)](https://reetail.store/?via=topaitools)

**Stripe**

Professional financial interface

[![Dashboard redesign - Vercel](https://images.openai.com/static-rsc-4/qpdxyB_aZ6Krb4uF82JJi3jyzLYGVzQhqkklBy74hkMQUGmrYhsUFRyguLt8I8KUIkaQeTJ1hcrc9Qmc43pTXv6XFi_4tI9l8Y1_YTjsCZxfsoBA0JW71UmkZZ9A01IlvjGnA1qf764zeNtU-tLuaSQukFIkwcIQ-bgA5rc-Jnv5t1-nAyyhCEZqs-oN61Wk?purpose=fullsize)](https://vercel.com/blog/dashboard-redesign)

**Vercel**

Spacing and visual hierarchy

[![Developer marketing strategies: 5 proven approaches](https://images.openai.com/static-rsc-4/7yWnxAZcttEVdetR48TJgnHF5a92W6v5DFu-_EFs70ylB0gAjwdE1VYfp13TKlEX_JGRIYuEKMVvj9JrzWFeXoYKsr2_yNVi2chu3_uuo6JwnmJSzJe3MWRUCESM48iXUfxR5PXnrJZLX6X7lVVbYHl5eA5qdmQ01zAgmFRwaX8Nz01I2YtN5Rjh4NyCra-p?purpose=fullsize)](https://hackmamba.io/developer-marketing/developer-marketing-strategy/)

**Supabase**

Structured data presentation

Use these as design references, not exact copies.

## 4.2 Design system

---

# CIN &amp; LLPIN Checker

Validate Indian business identifiers with confidence.

Typography: Inter or Geist · Monospace for identifiers

| Design property | Specification |
|--------|--------|
| Maximum content width | 1200px |
| Heading size | 32-36px |
| Body size | 14-16px |
| Card radius | 12px |
| Button radius | 8px |
| Spacing system | 4, 8, 12, 16, 24, 32px |
| Shadows | Subtle |
| Animations | Minimal |
| Touch targets | At least 44px |

---

# 5\. Proposed Website UI

The following is an interactive UI concept demonstrating the intended layout. It uses a limited illustrative validator, not the complete production backend.

## CIN Checker

Corporate identity tools

---

BUSINESS IDENTIFIER VALIDATION

# Know your company.

Validate and decode CINs and LLPINs in seconds.

**Enter identifiers**

[Try example]

[Textarea placeholder: L17110MH1973PLC019786 U62099KA2024PTC194183 AAA\-1234] (Current value unavailable.)

identifiers entered

[Clear]

[Check identifiers]

Enter one CIN or LLPIN per line.

---

Format validation only. Registration and current company status are not independently verified. Interactive concept uses limited reference mappings.

---

# 6\. Frontend Components

| Component | Responsibility |
|--------|--------|
| Header | Branding and page identity |
| HeroSection | Explain the tool's purpose |
| IdentifierInput | Multiline text input |
| ActionButtons | Check, clear and example actions |
| LoadingState | API request feedback |
| SummaryCards | Total, valid and invalid counts |
| ResultsTable | Desktop result presentation |
| ResultCard | Mobile result presentation |
| ErrorMessage | Exact validation errors |
| FilterBar | All, valid and invalid filters |
| FormatGuide | CIN and LLPIN explanation |
| Pagination | Handle large result sets |
| Footer | Validation disclaimer |

### Frontend state management

Use React hooks instead of Redux.

```typescript
interface AppState {
  input: string;
  results: ValidationResult[];
  loading: boolean;
  error: string | null;
  filter: "all" | "valid" | "invalid";
  currentPage: number;
}
```

### Responsive behaviour

| Desktop | Mobile |
|--------|--------|
| Wide content container | Single-column layout |
| Results table | Stacked result cards |
| Horizontal action buttons | Full-width primary action |
| Three summary cards | Compact summary grid |
| Expanded format guide | Compact format guide |

Test at 320px, 390px, 768px, 1024px and 1440px.

---

# 7\. Backend Architecture

Use Node.js and Express.js to create a small, stateless REST API.

## Backend responsibilities

The backend must\:

1. Receive multiline identifier input.
2. Validate the API request.
3. Normalize each line.
4. Detect CIN or LLPIN format.
5. Load verified reference mappings.
6. Validate each identifier.
7. Decode available information.
8. Generate structured errors.
9. Calculate summary counts.
10. Return JSON results.

## Backend layers

Keep controllers thin. All business logic belongs inside the validation services.

---

# 8\. CIN Validation Logic

Example CIN\:

### Structural validation

```typescript
const CIN_PATTERN =
  /^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$/;
```

### Segment validation

| Segment | Validation |
|--------|--------|
| Length | Exactly 21 characters |
| Listing | L or U |
| Industry | Five ASCII digits |
| State | Recognised state code |
| Year | Four digits, nonzero and not in future |
| Company type | Recognised company classification |
| Registration | Six ASCII digits |

Do not use the regular expression alone. Validate individual segments to generate meaningful error messages.

Support verified historical state codes and company classifications. Do not arbitrarily reject companies incorporated before 1900.

---

# 9\. LLPIN Validation Logic

```typescript
const LLPIN_PATTERN =
  /^[A-Z]{3}-[0-9]{4}$/;
```

| Segment | Rule |
|--------|--------|
| Length | Eight characters |
| Prefix | Three English letters |
| Separator | Hyphen |
| Suffix | Four digits |

Expected result for `AAA-1234`\:

```json
{
  "valid": true,
  "identifierType": "LLPIN",
  "entityType": "LLP",
  "listingStatus": null,
  "state": null,
  "incorporationYear": null,
  "companyType": "Limited Liability Partnership"
}
```

LLPIN does not encode state or incorporation year. Display these fields as **Not encoded**, and listing status as **Not applicable**\.

Do not fabricate information.

---

# 10\. Database Architecture

Use Supabase PostgreSQL as a lightweight reference-data database.

The database is not intended to store all Indian companies or LLPs. It stores the researched mappings needed by the validation engine.

## Database ER diagram

Each reference mapping can be linked to a documented research source. No user accounts or submitted identifiers are stored.

## Table 1 - Research sources

```sql
CREATE TABLE research_sources (
    id BIGINT GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,
    title TEXT NOT NULL,
    source_url TEXT NOT NULL UNIQUE,
    verified_at TIMESTAMPTZ DEFAULT NOW()
);
```

## Table 2 - State codes

```sql
CREATE TABLE state_codes (
    code VARCHAR(2) PRIMARY KEY,
    state_name TEXT NOT NULL,
    is_legacy BOOLEAN DEFAULT FALSE,
    source_id BIGINT REFERENCES research_sources(id),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT valid_state_code
        CHECK (code ~ '^[A-Z]{2}$')
);
```

### Example seed data

```sql
INSERT INTO state_codes (code, state_name)
VALUES
    ('MH', 'Maharashtra'),
    ('KA', 'Karnataka'),
    ('DL', 'Delhi'),
    ('TN', 'Tamil Nadu'),
    ('GJ', 'Gujarat'),
    ('WB', 'West Bengal'),
    ('RJ', 'Rajasthan'),
    ('UP', 'Uttar Pradesh');
```

Research the complete mapping before populating production data.

## Table 3 - Company types

```sql
CREATE TABLE company_types (
    code VARCHAR(3) PRIMARY KEY,
    type_name TEXT NOT NULL,
    description TEXT,
    source_id BIGINT REFERENCES research_sources(id),
    updated_at TIMESTAMPTZ DEFAULT NOW(),

    CONSTRAINT valid_company_code
        CHECK (code ~ '^[A-Z]{3}$')
);
```

### Example seed data

```sql
INSERT INTO company_types (code, type_name)
VALUES
    ('PLC', 'Public Limited Company'),
    ('PTC', 'Private Limited Company'),
    ('OPC', 'One Person Company'),
    ('GOI', 'Central Government Company'),
    ('SGC', 'State Government Company');
```

Research additional classifications such as NPL, FTC, FLC, GAP, GAT, ULL and ULT before adding their verified definitions.

## Database security

```sql
ALTER TABLE research_sources
ENABLE ROW LEVEL SECURITY;

ALTER TABLE state_codes
ENABLE ROW LEVEL SECURITY;

ALTER TABLE company_types
ENABLE ROW LEVEL SECURITY;
```

Use backend-only credentials for accessing the database. Do not expose write permissions or administrative credentials to the browser.

No user accounts, passwords, validation history or submitted identifiers need to be stored.

---

# 11\. Backend and Database Connection

Install the Supabase SDK in the backend.

```bash
npm install @supabase/supabase-js
```

### Backend environment variables

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_SERVICE_ROLE_KEY=your_server_only_key
PORT=3001
```

Store these values in the backend environment configuration.

Never commit `.env` files or expose the service role key through Vite environment variables.

### Database connection module

**File\:** `server/src/config/database.ts`

```typescript
import { createClient } from "@supabase/supabase-js";

const url = process.env.SUPABASE_URL;
const key = process.env.SUPABASE_SERVICE_ROLE_KEY;

if (!url || !key) {
  throw new Error("Missing database configuration");
}

export const supabase = createClient(url, key, {
  auth: {
    persistSession: false,
    autoRefreshToken: false
  }
});
```

### Reference repository

**File\:** `server/src/repositories/referenceRepository.ts`

```typescript
import { supabase } from "../config/database";

export async function getReferenceData() {
  const [states, types] = await Promise.all([
    supabase
      .from("state_codes")
      .select("code, state_name"),

    supabase
      .from("company_types")
      .select("code, type_name")
  ]);

  if (states.error || types.error) {
    throw new Error("Reference data unavailable");
  }

  return {
    states: new Map(
      states.data.map(row => [
        row.code,
        row.state_name
      ])
    ),

    companyTypes: new Map(
      types.data.map(row => [
        row.code,
        row.type_name
      ])
    )
  };
}
```

### Database performance strategy

Do not query PostgreSQL for every identifier.

Instead\:

- Load both reference tables together.
- Convert the records into JavaScript Maps.
- Cache mappings in the backend.
- Reuse them throughout batch processing.
- Include a verified local reference-data snapshot as a fallback.
- Report fallback usage in server diagnostics.

This prevents a batch of 10,000 identifiers from generating 10,000 database requests.

---

# 12\. REST API Design

Keep the API minimal.

| Method | Endpoint | Purpose |
|--------|--------|--------|
| GET | `/api/health` | Backend health check |
| POST | `/api/validate` | Validate and decode a batch |
| GET | `/api/reference-data` | Retrieve public reference mappings |

The reference-data endpoint is optional. The validation endpoint is the primary requirement.

## Main validation endpoint

```http
POST /api/validate
Content-Type: application/json
```

### Request

```json
{
  "input": "L17110MH1973PLC019786\nAAA-1234\nABC-12O4"
}
```

### Response

```json
{
  "success": true,
  "summary": {
    "total": 3,
    "valid": 2,
    "invalid": 1
  },
  "results": [
    {
      "lineNumber": 1,
      "identifier": "L17110MH1973PLC019786",
      "valid": true,
      "identifierType": "CIN",
      "entityType": "Company",
      "listingStatus": "Listed",
      "state": "Maharashtra",
      "incorporationYear": 1973,
      "companyType": "Public Limited Company",
      "errors": []
    },
    {
      "lineNumber": 2,
      "identifier": "AAA-1234",
      "valid": true,
      "identifierType": "LLPIN",
      "entityType": "LLP",
      "listingStatus": null,
      "state": null,
      "incorporationYear": null,
      "companyType": "Limited Liability Partnership",
      "errors": []
    },
    {
      "lineNumber": 3,
      "identifier": "ABC-12O4",
      "valid": false,
      "identifierType": "LLPIN",
      "entityType": null,
      "listingStatus": null,
      "state": null,
      "incorporationYear": null,
      "companyType": null,
      "errors": [
        {
          "code": "INVALID_LLPIN_SUFFIX",
          "message": "Positions 5-8 must contain four digits."
        }
      ]
    }
  ]
}
```

An invalid CIN or LLPIN should not cause the entire API request to fail. It should appear as an invalid result within a successful batch response.

### HTTP status codes

| Status | Meaning |
|--------|--------|
| 200 | Batch processed successfully |
| 400 | Malformed request body |
| 413 | Input exceeds supported size |
| 429 | Too many requests, if rate limiting is configured |
| 500 | Unexpected server error |
| 503 | Reference data unavailable without fallback |

---

# 13\. Frontend and Backend Connection

**File\:** `client/src/services/validationApi.ts`

```typescript
export async function validateIdentifiers(
  input: string
) {
  const response = await fetch("/api/validate", {
    method: "POST",

    headers: {
      "Content-Type": "application/json"
    },

    body: JSON.stringify({ input })
  });

  if (!response.ok) {
    throw new Error(
      "Unable to validate identifiers. Please try again."
    );
  }

  return response.json();
}
```

Use a relative API URL so the frontend and backend can operate under the same deployed domain.

For local development, configure Vite to proxy `/api` requests to Express.

### Vite proxy configuration

```typescript
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],

  server: {
    proxy: {
      "/api": {
        target: "http://localhost:3001",
        changeOrigin: true
      }
    }
  }
});
```

### React integration

```typescript
async function handleValidation() {
  if (!input.trim()) return;

  setLoading(true);
  setError(null);

  try {
    const data = await validateIdentifiers(input);

    setResults(data.results);
    setSummary(data.summary);
  } catch (error) {
    setError(
      error instanceof Error
        ? error.message
        : "Unexpected error"
    );
  } finally {
    setLoading(false);
  }
}
```

Disable repeated submissions while a request is processing. Prevent outdated responses from replacing newer results if the user changes the input during a request.

---

# 14\. End-to-End Connection Flow

Database access happens only when reference data needs loading or refreshing. Validation itself uses in-memory mappings.

---

# 15\. Complete Project Folder Structure

```text
filesure-cin-checker/
│
├── client/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.tsx
│   │   │   ├── HeroSection.tsx
│   │   │   ├── IdentifierInput.tsx
│   │   │   ├── SummaryCards.tsx
│   │   │   ├── ResultsTable.tsx
│   │   │   ├── ResultCard.tsx
│   │   │   ├── FilterBar.tsx
│   │   │   ├── FormatGuide.tsx
│   │   │   └── Footer.tsx
│   │   │
│   │   ├── hooks/
│   │   │   └── useValidation.ts
│   │   │
│   │   ├── services/
│   │   │   └── validationApi.ts
│   │   │
│   │   ├── styles/
│   │   │   └── globals.css
│   │   │
│   │   ├── App.tsx
│   │   └── main.tsx
│   │
│   └── vite.config.ts
│
├── server/
│   ├── src/
│   │   ├── config/
│   │   │   └── database.ts
│   │   │
│   │   ├── routes/
│   │   │   └── validationRoutes.ts
│   │   │
│   │   ├── controllers/
│   │   │   └── validationController.ts
│   │   │
│   │   ├── services/
│   │   │   ├── cinValidator.ts
│   │   │   ├── llpinValidator.ts
│   │   │   ├── batchValidator.ts
│   │   │   ├── identifierDetector.ts
│   │   │   └── normalizer.ts
│   │   │
│   │   ├── repositories/
│   │   │   └── referenceRepository.ts
│   │   │
│   │   ├── middleware/
│   │   │   ├── requestValidator.ts
│   │   │   └── errorHandler.ts
│   │   │
│   │   ├── data/
│   │   │   └── referenceSnapshot.ts
│   │   │
│   │   ├── app.ts
│   │   └── index.ts
│   │
│   └── tests/
│       ├── cin.test.ts
│       ├── llpin.test.ts
│       ├── batch.test.ts
│       └── api.test.ts
│
├── shared/
│   └── types/
│       └── validation.ts
│
├── database/
│   ├── migrations/
│   │   └── 001_initial_schema.sql
│   └── seed.sql
│
├── api/
│   └── index.ts
│
├── ai-chats/
├── .env.example
├── .gitignore
├── package.json
├── vercel.json
└── README.md
```

Use shared TypeScript types so frontend and backend agree on the API response structure.

---

# 16\. Error Handling Plan

| Incorrect input | Error message |
|--------|--------|
| `X17110MH1973PLC019786` | Listing status must be L or U |
| `L1711AMH1973PLC019786` | Industry code must contain five digits |
| `L17110ZZ1973PLC019786` | State code ZZ is not recognised |
| `L17110MH2099PLC019786` | Incorporation year cannot be in the future |
| `L17110MH1973XYZ019786` | Company type XYZ is not recognised |
| `L17110MH1973PLC01978A` | Registration number must contain six digits |
| `AAA1234` | Missing hyphen |
| `ABC-12O4` | LLPIN suffix must contain four digits |
| `ABC-123` | Incorrect LLPIN length |
| `123-4567` | LLPIN prefix must contain three letters |

Collect multiple independent errors for a single identifier when possible.

Handle lowercase, blank lines, surrounding spaces, duplicate entries, Unicode lookalikes and multiple identifiers on the same line.

Do not silently correct invalid characters.

---

# 17\. Security and Performance

| Area | Implementation |
|--------|--------|
| API request validation | Zod |
| SQL injection | Supabase SDK queries |
| XSS prevention | React text rendering |
| Secret management | Server environment variables |
| Database security | Row-level security |
| Request size | Explicit configurable limits |
| Database performance | Cached reference mappings |
| Batch processing | Linear-time validation |
| Results rendering | Pagination |
| Network errors | Retry-friendly UI |
| Privacy | Do not persist submitted identifiers |

Target 10,000 identifiers per batch as an engineering performance goal.

Measure actual response time rather than claiming untested performance.

---

# 18\. Testing Plan

## Proposed test coverage

---

**Target**

# 60 tests

Suggested test targets, not completed test results.

### Mandatory integration scenarios

| Scenario | Expected result |
|--------|--------|
| Frontend submits valid CIN | Correct decoded response |
| Mixed batch | Independent results |
| Empty request | Helpful empty state or request error |
| Malformed JSON | HTTP 400 |
| Database unavailable | Verified snapshot fallback |
| Backend unavailable | Clear retry message |
| Large batch | Complete results within supported limits |
| Mobile device | No horizontal page overflow |
| Production deployment | Publicly accessible |

---

# 19\. Deployment Architecture

**GitHub**

Public source repository

**Vercel**

**React frontend**

Static application

**Express API**

Serverless function

Single public website domain

**Supabase PostgreSQL**

Reference mappings and research sources

### Deployment steps

1. Create a Supabase project.
2. Execute database migrations.
3. Insert verified reference mappings.
4. Configure backend environment variables.
5. Test frontend and backend locally.
6. Push all source code to GitHub.
7. Import the repository into Vercel.
8. Configure Vercel to build the React frontend and expose the Express API as a serverless function.
9. Configure database secrets in Vercel.
10. Verify the deployed website and API in an incognito browser.

Use the free tiers where available and verify current hosting limits.

Useful platforms: [github.com](https://github.com/?utm_source=chatgpt.com), [vercel.com](https://vercel.com/?utm_source=chatgpt.com) and [supabase.com](https://supabase.com/?utm_source=chatgpt.com)\.

---

# 20\. Three-Hour Implementation Schedule

# 180 minutes

Project deadline budget

This schedule assumes Antigravity accelerates implementation and the existing UI can be reused. If database or deployment setup consumes too much time, prioritize the required validation functionality and public website.

---

# 21\. Assessment Scoring Strategy

| Category | Marks | Implementation strategy |
|--------|--------|--------|
| AI steering | 35 | Phased development, genuine review and corrections |
| System architecture | 20 | Modular frontend, backend and database |
| Functionality | 20 | Accurate decoding and detailed validation |
| Presentation | 15 | Documentation and personal demonstration |
| Design | 10 | Professional responsive interface |
| **Total** | **100** |  |

A full-stack architecture does not automatically earn more marks. Be prepared to explain why each component exists and why the database is used only for reference data.

---

# 22\. Master Prompt for Antigravity

Copy this prompt along with the implementation plan above.

**standard: **

Act as a Senior Full-Stack Engineer, System Architect, UI/UX Designer and QA Engineer.

I am completing the FileSure CIN & LLPIN Checker take-home assessment.

Build a complete, production-quality full-stack application strictly according to the original assessment requirements and the supplied implementation plan.

## Technology stack

- React, TypeScript and Vite frontend
- Tailwind CSS and shadcn/ui
- Node.js and Express.js backend
- REST API communication
- Supabase PostgreSQL database
- Zod request validation
- Vitest and Supertest testing
- GitHub repository
- Vercel public deployment

## Core requirements

Users must be able to paste multiple CINs and LLPINs, one per line, and receive:

- Valid or invalid status
- Exact validation errors
- Company or LLP classification
- Listed or unlisted status
- State
- Incorporation year
- Company type

Research official CIN and LLPIN formats before implementation. Verify historical state codes and company classification codes. Do not fabricate mappings or unavailable information.

LLPIN does not encode state or incorporation year.

## Frontend

Create a professional corporate compliance interface with excellent typography, spacing, accessibility and responsive design.

Include multiline input, example input, validation button, clear button, result summary, detailed results, valid/invalid filters and a format guide.

Reuse the existing UI where appropriate.

## Backend

Implement modular validation services, API routes, request validation, controllers, structured errors and batch processing.

Keep validation logic independent of Express and the database.

Provide a POST /api/validate endpoint.

## Database

Create PostgreSQL tables for state codes, company types and research sources.

Include SQL migrations and seed data.

Load reference mappings efficiently and cache them in memory. Include a verified local snapshot fallback.

Do not store user input, create user accounts or introduce unnecessary database tables.

## Connections

Connect the React frontend to the Express backend through REST APIs.

Connect Express to Supabase using server-only environment variables.

Never expose database credentials to the frontend.

Configure a same-origin production deployment and local Vite proxy.

## Development workflow

Phase 1: Research identifier formats and explain architectural decisions.

Phase 2: Create database schema, verified reference mappings and backend validation services.

Stop for my review and show actual automated test results.

Phase 3: Build or integrate the frontend UI.

Phase 4: Connect frontend, backend and database.

Stop for my review and demonstrate the complete request-response flow.

Phase 5: Test malformed identifiers, historical codes, empty inputs, mixed batches, large inputs, mobile responsiveness and network failures.

Phase 6: Complete documentation, production build and public deployment.

## Important constraints

- Follow the original FileSure assessment strictly.
- Keep the project simple enough to explain in a live interview.
- Do not introduce authentication, payments, company-record scraping or unrelated features.
- Do not fabricate AI conversations, research sources, test results or development mistakes.
- Do not change expected test results merely to make tests pass.
- Explain genuine technical trade-offs and remaining limitations.
- Prioritize functionality and accuracy over unnecessary complexity.

Before writing code, inspect the existing repository and present the implementation architecture, database schema, API contracts, research findings and development sequence.

Wait for my approval at the specified checkpoints.

---

# 23\. Final Submission Checklist

# %

of  tasks complete

## Final recommendation

For your FileSure project, use **React + TypeScript + Express + Supabase + Vercel** if you specifically want to demonstrate full-stack development.

However, the backend and database are additional architectural choices, not mandatory assessment requirements. The database should support verified reference data rather than become an unnecessary dependency for simple identifier decoding.

This is an implementation plan, not a completed or tested full-stack application. The SQL seed mappings are illustrative, the complete reference data requires research, and deployment configuration must be verified during implementation.

**Submission deadline\:** 29 December 2026, 11:59 PM IST.

[careers.filesure.in](https://careers.filesure.in/project/send?utm_source=chatgpt.com)

## Prompt:
12/27/2026, 1:07:08 PM

make full stack project mern whole projectfrontend and backend

## Response:
12/27/2026, 1:06:58 PM · gpt-6-2-thinking-wm

I’ll build this as a complete MERN project: React UI, Express API, MongoDB reference collections, validation logic, tests and deployment instructions. I’ll keep the scope focused on FileSure’s assessment and package the source for Antigravity.

## Prompt:
12/27/2026, 1:09:19 PM

make full stack project mern whole projectfrontend and backend

give the plan so ican paste in agent

## Response:
12/27/2026, 1:09:09 PM · gpt-6-2-thinking-wm

I’ll make this a single copy-paste Antigravity prompt, using MongoDB, Express, React and Node.js instead of Supabase. I’ll include the connection contracts, deployment steps and acceptance tests.

## Prompt:
12/27/2026, 1:10:48 PM

make full stack project mern whole projectfrontend and backend

give the plan so ican paste in agent

# CIN checker

Thank you for applying to FileSure. This is your take-home project: one task, about 3 hours.

FileSure (filesure.in) holds the official records of every Indian company and LLP: master data, directors, financials, filings and the original MCA documents. A small team builds it with the best AI tools available.

**Use AI. We expect it.** Claude, ChatGPT, Cursor, Copilot, anything you like. We are not testing whether you can work without AI. We are testing how well you work with it: how you prompt it, how you check it, and what you make with it.

There is one task. It takes about 3 hours. Send everything from the [Send your work](https://careers.filesure.in/project/send) tab by **Tuesday, 29 December at 11:59 pm India time**.

## The task: build a CIN checker

Every Indian company has a 21-character Corporate Identity Number (CIN), for example L17110MH1973PLC019786. Every LLP has an LLPIN, for example AAA-1234. Build a web page where someone pastes a list of CINs and LLPINs, one per line, and gets back what each one means:

- Valid or not (and if not, exactly what is wrong)
- Company or LLP
- Listed or unlisted
- State
- Year of incorporation
- Company type (public, private, one-person company, government company, …)

Research the CIN format yourself. Then put the page online on any free host (GitHub Pages, Vercel, Netlify, …).

**How we assess the project.** AI steering 35 points, system architecture 20, functionality 20, presentation 15 and design 10. We use automated checks and AI to assess submissions and rank qualified projects for interview slots. Design it as if it were going live on filesure.in tomorrow, for CAs, lawyers and business owners. We will judge:

- How clear and pleasant it is to use, the first time, with no instructions
- Layout, typography, spacing and colour
- How it looks and works on a phone as well as on a laptop
- What it shows when the input is empty, wrong, or very long

## What to send

1. **Live link to the page.** It must open for anyone, without signing in.
2. **Code repository.** A public GitHub link, with all your code pushed.
3. **Your full AI chats.** Every conversation you had with AI for this task, unedited. We read them to see how you prompt. For Claude.ai or ChatGPT, share links to the chats, **and also save each chat as a Markdown file (.md)** in a folder named **ai-chats** in your repository. Use a chat-export browser extension: it saves the whole chat as Markdown in one click. We need Markdown, not PDF or screenshots. Open the file and check it shows your own messages in full. Don’t ask the AI to write out the chat for you: that is a rewrite, not the chat. We can’t always open share links, and a chat we can’t read counts as not sent. For Claude Code, Cursor or another editor, export the chat history into that same folder.
4. **A video where you show us your project,** as you would in a live interview. About 5 minutes, 10 at most. How to make it is just below.

**Without the AI chats and the video, the project is not reviewed.**

## The video: show us your project, as you would in a live interview

Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.

We’d like to hear the story of your project:

- **What you built.** Open the page and use it, the way a customer would.
- **How the parts connect.** Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
- **The decisions you made.** What did you choose, and why? What did you decide against?
- **How you steered the AI.** What did you ask for, and where did you have to change its direction?
- **What the AI got wrong.** Show us a real example.
- **How you fixed it.** How did you notice, and what did you do?

what Frontendand backendrequired is mentioned in this

## Response:
12/27/2026, 1:10:39 PM · gpt-6.3-astra-wm

## 1. What exactly does FileSure require?

FileSure has **not specified any particular frontend, backend, database or programming language**. You are free to choose your technology stack.

Since you want to build a complete MERN stack project, we can implement it using MongoDB, Express.js, React.js and Node.js while keeping the functionality strictly aligned with the assessment.

| Requirement | Mentioned in assessment |
|---|---|
| Frontend web page | ✅ Required |
| Bulk CIN and LLPIN input | ✅ Required |
| Validation and decoding logic | ✅ Required |
| Detailed error messages | ✅ Required |
| Responsive mobile UI | ✅ Required |
| Handling very long inputs | ✅ Required |
| Public deployment | ✅ Required |
| GitHub repository | ✅ Required |
| Backend server | Optional |
| MongoDB database | Optional |
| REST API | Optional |
| Login and registration | ❌ Not requested |
| Admin dashboard | ❌ Not requested |
| Company name lookup | ❌ Not requested |
| AI integration inside the application | ❌ Not requested |
| Live MCA API integration | ❌ Not requested |

**My recommendation:** Build a lightweight MERN application where MongoDB stores reference mappings, Express handles API requests, Node.js performs validation, and React displays the results.

---

# 2. Complete MERN Stack Architecture

```text
                USER
                  │
                  ▼
       ┌──────────────────────┐
       │    React Frontend    │
       │                      │
       │  Multiline Input     │
       │  Validation Button   │
       │  Results Table       │
       │  Error Messages      │
       │  Responsive UI       │
       └──────────┬───────────┘
                  │
            REST API / JSON
                  │
                  ▼
       ┌──────────────────────┐
       │   Node.js + Express  │
       │                      │
       │  Input Processing    │
       │  CIN Validator       │
       │  LLPIN Validator     │
       │  Decoding Engine     │
       │  Error Handling      │
       └──────────┬───────────┘
                  │
               Mongoose
                  │
                  ▼
       ┌──────────────────────┐
       │   MongoDB Atlas      │
       │                      │
       │  State Codes         │
       │  Company Types       │
       │  Reference Sources   │
       └──────────────────────┘
```

# 3. Recommended Technology Stack

| Technology | Purpose |
|---|---|
| React.js | Frontend development |
| Vite | Development and production builds |
| Tailwind CSS | Responsive styling |
| shadcn/ui | Reusable UI components |
| Lucide React | Professional icons |
| Node.js | Backend runtime |
| Express.js | REST API |
| MongoDB Atlas | Cloud database |
| Mongoose | Database models and connection |
| Axios | Frontend-backend communication |
| Zod | API request validation |
| Vitest | Unit testing |
| Supertest | Backend API testing |
| Playwright | Browser testing |
| GitHub | Source code repository |
| Render | Full-stack deployment |

Render supports Express applications, and MongoDB Atlas offers a free database cluster. Render's free web service can take approximately a minute to restart after inactivity, so test the public link carefully before submission. ([render.com](https://render.com/docs/deploy-node-express-app?utm_source=chatgpt.com), [render.com](https://render.com/docs/free?utm_source=chatgpt.com), [mongodb.com](https://www.mongodb.com/docs/atlas/tutorial/deploy-free-tier-cluster/?utm_source=chatgpt.com))

---

# 4. Complete Master Prompt for Antigravity

**Copy everything inside the following block and paste it directly into your AI coding agent.**

```text
PROJECT NAME
FileSure - CIN & LLPIN Checker

Act as a Senior MERN Stack Developer, Software Architect,
UI/UX Designer and Quality Assurance Engineer.

Build a complete, working, full-stack MERN application
for my FileSure take-home assessment.

Do not provide only an implementation plan.
Create the actual project files, frontend, backend,
database models, API connections, automated tests,
documentation and deployment configuration.

==================================================
1. PROJECT OBJECTIVE
==================================================

Build a professional web application where users
can paste multiple Indian Corporate Identity Numbers
(CINs) and Limited Liability Partnership Identification
Numbers (LLPINs), one per line.

For every identifier, return:

1. Valid or invalid status
2. Exact reason for invalidity
3. Company or LLP classification
4. Listed or unlisted status
5. State
6. Year of incorporation
7. Company type

The target audience includes Chartered Accountants,
lawyers, compliance professionals and business owners.

The project must be simple, professional, accurate,
responsive and easy to understand during an interview.

The original assessment takes approximately three hours.

==================================================
2. ASSESSMENT PRIORITIES
==================================================

AI steering          - 35 marks
System architecture - 20 marks
Functionality        - 20 marks
Presentation         - 15 marks
Design               - 10 marks

Prioritize accurate validation, clean architecture,
professional design and understandable code.

Avoid unnecessary features and overengineering.

==================================================
3. TECHNOLOGY STACK
==================================================

Frontend:
- React.js
- Vite
- JavaScript ES Modules
- Tailwind CSS
- shadcn/ui where useful
- Lucide React
- Axios
- React Hooks

Backend:
- Node.js
- Express.js
- Mongoose
- Zod
- Helmet
- dotenv

Database:
- MongoDB Atlas

Testing:
- Vitest
- Supertest
- Playwright

Deployment:
- GitHub
- Render
- MongoDB Atlas

Use a single repository containing frontend and backend.

==================================================
4. PROJECT FOLDER STRUCTURE
==================================================

filesure-cin-checker/
│
├── client/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx
│   │   │   ├── HeroSection.jsx
│   │   │   ├── IdentifierInput.jsx
│   │   │   ├── SummaryCards.jsx
│   │   │   ├── ResultsTable.jsx
│   │   │   ├── ResultCard.jsx
│   │   │   ├── ErrorMessage.jsx
│   │   │   ├── FilterBar.jsx
│   │   │   ├── FormatGuide.jsx
│   │   │   ├── Pagination.jsx
│   │   │   └── Footer.jsx
│   │   │
│   │   ├── hooks/
│   │   │   └── useValidation.js
│   │   │
│   │   ├── services/
│   │   │   └── api.js
│   │   │
│   │   ├── utils/
│   │   │   └── formatResults.js
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── server/
│   ├── config/
│   │   └── database.js
│   │
│   ├── models/
│   │   ├── StateCode.js
│   │   └── CompanyType.js
│   │
│   ├── controllers/
│   │   └── validationController.js
│   │
│   ├── routes/
│   │   └── validationRoutes.js
│   │
│   ├── services/
│   │   ├── cinValidator.js
│   │   ├── llpinValidator.js
│   │   ├── identifierDetector.js
│   │   ├── batchValidator.js
│   │   └── referenceService.js
│   │
│   ├── middleware/
│   │   ├── errorHandler.js
│   │   └── validateRequest.js
│   │
│   ├── utils/
│   │   └── normalizeInput.js
│   │
│   ├── data/
│   │   └── referenceData.json
│   │
│   ├── scripts/
│   │   └── seedDatabase.js
│   │
│   ├── tests/
│   │   ├── cin.test.js
│   │   ├── llpin.test.js
│   │   ├── batch.test.js
│   │   └── api.test.js
│   │
│   ├── app.js
│   ├── server.js
│   └── package.json
│
├── ai-chats/
├── .env.example
├── .gitignore
├── package.json
├── README.md
└── render.yaml

Create only files that serve a clear purpose.

==================================================
5. RESEARCH BEFORE IMPLEMENTATION
==================================================

Research CIN and LLPIN formats using reliable sources.

Prioritize:
- Ministry of Corporate Affairs
- Government publications
- Official corporate filings
- Company annual reports
- Reliable corporate compliance documentation

Verify:
- CIN character positions
- LLPIN structure
- State and union territory codes
- Historical CIN state codes
- Company classification codes
- Incorporation year rules
- Special company classifications

Document all sources in README.md.

Clearly distinguish confirmed format rules from
implementation assumptions.

Do not invent company information.

==================================================
6. FRONTEND UI/UX REQUIREMENTS
==================================================

Create a premium, clean financial SaaS interface.

The design should feel suitable for a professional
corporate compliance website.

Design principles:
- Clean white background
- Professional blue primary colour
- Dark navy headings
- Consistent spacing
- Minimal shadows
- Rounded cards
- Clear visual hierarchy
- Accessible typography
- Subtle hover effects
- Responsive layouts
- Professional Lucide icons

Avoid:
- Excessive gradients
- Unnecessary animations
- Decorative dashboards
- Large marketing sections
- Distracting backgrounds
- Fake statistics
- Unnecessary navigation

Colour palette:

Primary Blue     #2563EB
Dark Navy        #0F172A
Background       #F8FAFC
White            #FFFFFF
Secondary Text   #475569
Border           #E2E8F0
Success          #15803D
Error            #B91C1C
Warning          #B45309

Typography:
- Inter or Geist
- Monospace for identifiers
- Heading 32-36px
- Body 14-16px
- Border radius 10-12px
- Maximum content width 1120px

==================================================
7. WEBSITE PAGE STRUCTURE
==================================================

Build a single-page application.

SECTION A - HEADER

Include:
- Simple document or building icon
- CIN & LLPIN Checker branding
- How it works button

Do not create unnecessary navigation pages.

SECTION B - HERO SECTION

Main heading:
CIN & LLPIN Checker

Supporting text:
Validate and decode Indian company and LLP
identification numbers in seconds.

Keep the hero compact and immediately show the
input section.

SECTION C - INPUT PANEL

Create a professional input card containing:

- Multiline textarea
- Visible input label
- Placeholder examples
- Live identifier count
- Try Example button
- Clear button
- Check Identifiers button

Placeholder examples:

L17110MH1973PLC019786
U62099KA2024PTC194183
AAA-1234

Display:
Enter one CIN or LLPIN per line.

Support Ctrl+Enter or Command+Enter to validate.

Disable the validation button when input is empty.

SECTION D - SUMMARY CARDS

After validation, display:

- Total checked
- Valid identifiers
- Invalid identifiers

Use compact cards with meaningful icons and colours.

SECTION E - RESULTS TABLE

Create a professional desktop results table.

Columns:

1. Line number
2. Identifier
3. Validation status
4. Entity
5. Listing status
6. State
7. Incorporation year
8. Company type

Show invalidity reasons directly below or alongside
the corresponding identifier.

Provide:
- All results filter
- Valid results filter
- Invalid results filter
- Pagination for large batches
- Fix Line action for incorrect identifiers

The Fix Line action must focus the textarea and
select the exact original line.

SECTION F - FORMAT GUIDE

Explain how CIN and LLPIN formats work.

Display a colour-coded breakdown of:

L | 17110 | MH | 1973 | PLC | 019786

Explain:
- Listing status
- Industry code
- State
- Incorporation year
- Company type
- Registration number

Also explain the LLPIN structure:

AAA-1234

SECTION G - FOOTER

Display the disclaimer:

This tool validates identifier formats and decodes
available information. Registration and current
company status must be verified through MCA records.

==================================================
8. BACKEND DEVELOPMENT
==================================================

Build a Node.js and Express.js REST API.

Responsibilities:

1. Receive multiline input
2. Validate request structure
3. Normalize input
4. Detect identifier type
5. Validate CIN segments
6. Validate LLPIN segments
7. Load cached database reference data
8. Decode valid information
9. Generate exact validation errors
10. Calculate summary statistics
11. Return structured JSON

Keep business logic independent of Express.

Controllers should coordinate requests and responses.

Validation services should contain pure functions
that can be tested independently.

==================================================
9. CIN VALIDATION ENGINE
==================================================

A CIN contains exactly 21 characters.

Example:

L17110MH1973PLC019786

Character positions:

1      Listing status
2-6    Industry code
7-8    State code
9-12   Incorporation year
13-15  Company type
16-21  Registration number

Structural regex:

/^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$/

Implement individual segment validation.

Do not rely on the regular expression alone.

LISTING STATUS

L = Listed
U = Unlisted

Return a specific error for any other character.

INDUSTRY CODE

Exactly five ASCII numerical digits.

Preserve leading zeros.

Do not provide industry descriptions without a
verified classification dataset.

STATE CODE

Exactly two English letters.

Validate against the researched MongoDB state-code
reference collection.

Support verified historical and regional codes.

Research important examples:

MH = Maharashtra
PN = Maharashtra
TN = Tamil Nadu
TZ = Tamil Nadu
KA = Karnataka
DL = Delhi
TG = Telangana
AP = Andhra Pradesh
GJ = Gujarat
WB = West Bengal
UP = Uttar Pradesh
UR = Uttarakhand
CT = Chhattisgarh
LH = Ladakh

Research all remaining states, union territories
and historical codes.

Do not assume GST codes and CIN codes are identical.

INCORPORATION YEAR

Exactly four numerical digits.

Reject:
- Invalid characters
- Year 0000
- Future years

Calculate the current year dynamically using
Asia/Kolkata time.

Support verified historical companies incorporated
before 1900.

Do not impose an arbitrary minimum year without
research evidence.

COMPANY TYPE

Research and verify these codes:

PLC - Public Limited Company
PTC - Private Limited Company
OPC - One Person Company
GOI - Central Government Company
SGC - State Government Company
NPL - Non-Profit Company
FTC - Foreign-owned Private Limited Company
FLC - Foreign-owned Public Limited Company
GAP - Guarantee and Association Public
GAT - Guarantee and Association Private
ULL - Public Unlimited Company
ULT - Private Unlimited Company

Resolve conflicting sources and document the
chosen mappings.

Do not assume every public company is listed.

REGISTRATION NUMBER

Exactly six ASCII numerical digits.

Preserve leading zeros.

Store as a string.

==================================================
10. LLPIN VALIDATION ENGINE
==================================================

Example:

AAA-1234

Regex:

/^[A-Z]{3}-[0-9]{4}$/

Rules:

- Exactly eight characters
- First three characters must be letters
- Fourth character must be a hyphen
- Last four characters must be digits

Expected output:

Entity: LLP
Company type: Limited Liability Partnership
Listing status: Not applicable
State: Not encoded
Incorporation year: Not encoded

Do not generate fake state or year information.

Do not classify identifiers beginning with L or U
as CINs automatically.

LLP-1234 and UAA-1234 are valid LLPIN structures.

==================================================
11. INPUT NORMALIZATION
==================================================

Implement the following:

- Split input by line breaks
- Support Windows and Unix line endings
- Trim surrounding whitespace
- Normalize lowercase ASCII letters to uppercase
- Ignore blank lines
- Preserve original line numbers
- Preserve original input
- Preserve duplicate identifiers
- Reject unexpected internal whitespace
- Never automatically replace O with zero
- Never automatically replace I with one

Handle mixed CIN and LLPIN inputs correctly.

==================================================
12. DATABASE DEVELOPMENT
==================================================

Use MongoDB Atlas and Mongoose.

Database name:

filesure_checker

Create two primary collections.

COLLECTION 1 - statecodes

Fields:

code:
- String
- Required
- Unique
- Uppercase
- Exactly two characters

stateName:
- String
- Required

isLegacy:
- Boolean

sourceUrl:
- String

timestamps:
- Enabled

Example document:

{
  "code": "MH",
  "stateName": "Maharashtra",
  "isLegacy": false
}

COLLECTION 2 - companytypes

Fields:

code:
- String
- Required
- Unique
- Uppercase
- Exactly three characters

typeName:
- String
- Required

description:
- String

sourceUrl:
- String

timestamps:
- Enabled

Example document:

{
  "code": "PTC",
  "typeName": "Private Limited Company"
}

Create a database seed script.

The seed script must:

- Read verified reference data from JSON
- Connect to MongoDB
- Insert or update all reference mappings
- Prevent duplicate records
- Use idempotent upserts
- Close the database connection safely

Provide the command:

npm run seed

Do not create collections for user accounts,
passwords, validation history or pasted identifiers.

==================================================
13. DATABASE CONNECTION
==================================================

Create server/config/database.js.

Use Mongoose to connect to MongoDB Atlas.

Environment variables:

MONGODB_URI=
PORT=3001
NODE_ENV=development

Provide a working .env.example file.

Never expose database credentials to React.

Never commit actual .env files.

Use a small MongoDB connection timeout.

Load state and company-type mappings into memory
using JavaScript Maps.

Avoid querying MongoDB separately for every CIN.

Implement a versioned local reference-data snapshot
as a fallback if MongoDB is temporarily unavailable.

The fallback should use the same researched mapping
dataset as the database seed script.

Report whether the backend is using MongoDB or
fallback reference data in health diagnostics.

Do not claim MongoDB connectivity unless a real
connection and query have succeeded.

==================================================
14. REST API ENDPOINTS
==================================================

Create these endpoints:

GET /api/health

Purpose:
Check server health and reference-data availability.

POST /api/validate

Purpose:
Receive multiple identifiers and return validation
results.

Example request:

{
  "input": "L17110MH1973PLC019786\\nAAA-1234"
}

Example response:

{
  "success": true,
  "summary": {
    "total": 2,
    "valid": 2,
    "invalid": 0
  },
  "results": [
    {
      "lineNumber": 1,
      "identifier": "L17110MH1973PLC019786",
      "valid": true,
      "entityType": "Company",
      "listingStatus": "Listed",
      "state": "Maharashtra",
      "incorporationYear": 1973,
      "companyType": "Public Limited Company",
      "errors": []
    },
    {
      "lineNumber": 2,
      "identifier": "AAA-1234",
      "valid": true,
      "entityType": "LLP",
      "listingStatus": null,
      "state": null,
      "incorporationYear": null,
      "companyType": "Limited Liability Partnership",
      "errors": []
    }
  ]
}

In application code, serialize actual multiline
input correctly using Axios or JSON.stringify.

Invalid identifiers must return individual errors
inside a successful batch response.

HTTP status codes:

200 - Successfully processed batch
400 - Invalid request format
413 - Input exceeds supported request size
500 - Unexpected server error
503 - Reference data unavailable without fallback

==================================================
15. FRONTEND AND BACKEND CONNECTION
==================================================

Create an Axios API service in:

client/src/services/api.js

Use relative API paths:

POST /api/validate

Configure Vite development proxy:

Frontend:
http://localhost:5173

Backend:
http://localhost:3001

Proxy all /api requests to the backend.

Production:

Build the React frontend.

Serve the React production build using Express.

Expose the API and frontend under the same domain.

Register API routes before serving the React
application fallback.

Use Express routing syntax compatible with the
installed Express version.

When the user clicks Check Identifiers:

1. Read the textarea value
2. Set loading state
3. Send input to the backend
4. Receive JSON results
5. Update summary cards
6. Render validation results
7. Display individual errors
8. Clear loading state

Handle network failures and server errors.

Prevent duplicate submissions.

Prevent an outdated API response from replacing
newer input results.

==================================================
16. INTELLIGENT ERROR HANDLING
==================================================

Provide clear and actionable error messages.

Examples:

X17110MH1973PLC019786
Position 1 must be L or U.

L1711AMH1973PLC019786
Positions 2-6 must contain five digits.

L17110ZZ1973PLC019786
State code ZZ is not recognised.

L17110MH2099PLC019786
Incorporation year cannot be in the future.

L17110MH1973XYZ019786
Company type XYZ is not recognised.

L17110MH1973PLC01978A
Registration number must contain six digits.

AAA1234
Missing hyphen after the first three letters.

ABC-12O4
The LLPIN suffix must contain four digits.

123-4567
The LLPIN prefix must contain three letters.

Return stable machine-readable error codes and
human-readable messages.

Collect multiple independent errors where possible.

Avoid generating misleading segment errors when
the identifier length is incorrect.

==================================================
17. EDGE CASES
==================================================

Handle all these conditions:

- Empty input
- Whitespace-only input
- Lowercase identifiers
- Leading and trailing spaces
- Internal spaces
- Blank lines
- Duplicate identifiers
- Incorrect CIN length
- Incorrect LLPIN length
- Unknown state code
- Unknown company type
- Invalid listing status
- Future incorporation year
- Historical incorporation year
- Invalid registration number
- Multiple errors in one identifier
- Unicode lookalike characters
- Special characters
- Mixed CIN and LLPIN batches
- Multiple identifiers on one line
- Very long input
- Database connection failure
- Backend connection failure

Never discard submitted entries silently.

==================================================
18. PERFORMANCE REQUIREMENTS
==================================================

Target processing at least 10,000 identifiers
in a batch.

Use:

- Linear-time batch processing
- In-memory state and company-type lookups
- Cached reference mappings
- Pagination of 50 results per page
- Efficient React rendering
- Explicit request-size limits
- Clear feedback when limits are exceeded

Test the actual performance.

Do not invent performance results.

==================================================
19. RESPONSIVE DESIGN
==================================================

Desktop:
- Maximum content width of 1120px
- Readable results table
- Horizontal summary cards
- Consistent alignment

Tablet:
- Responsive input panel
- Flexible filters
- Compact result layout

Mobile:
- Single-column layout
- Full-width primary button
- Stacked result cards
- Minimum 44px touch targets
- Visible error messages
- No page-level horizontal scrolling
- Long identifiers must remain readable

Test at:

320px
375px
390px
768px
1024px
1440px

==================================================
20. SECURITY
==================================================

Implement:

- Zod request validation
- Helmet security headers
- Server-side request-size limits
- Secure database credentials
- Environment variables
- Safe React text rendering
- Centralized error handling
- Safe database queries

Do not log submitted identifiers.

Do not store submitted identifiers.

Do not expose database connection strings.

Do not claim that processing happens entirely
inside the browser because validation uses an API.

==================================================
21. AUTOMATED TESTING
==================================================

Create meaningful automated tests for:

- Valid CIN identifiers
- Invalid CIN identifiers
- LLPIN validation
- State mappings
- Company-type mappings
- Dynamic year validation
- Input normalization
- Duplicate handling
- Original line numbers
- Batch processing
- API responses
- Database fallback
- Frontend integration
- Large input handling

Important test inputs:

L17110MH1973PLC019786
U62099KA2024PTC194183
U74140DL2015OPC284935
U74999LH2021GOI011282
U65923UR1922PLC000234
L17110ZZ1973PLC019786
X17110MH1973PLC019786
L17110MH2099PLC019786
L17110MH1973XYZ019786
AAA-1234
abc-1234
LLP-1234
UAA-1234
AAA1234
ABC-123
ABC-12345
ABC-12O4
123-4567

Use an injected current year of 2026 for fixed
future-year test fixtures.

Run tests and show actual results.

Do not change test expectations simply to pass.

==================================================
22. ROOT NPM COMMANDS
==================================================

Provide working commands from the repository root:

npm install
npm run dev
npm run seed
npm test
npm run build
npm start

Use npm workspaces or an equivalent simple setup.

npm run dev must start both frontend and backend.

npm start must start the production Express server
and serve the built React application.

==================================================
23. DEPLOYMENT
==================================================

Prepare the complete project for deployment using:

- GitHub public repository
- Render web service
- MongoDB Atlas free cluster

Create render.yaml if appropriate.

Production build command:

npm ci && npm run build

Production start command:

npm start

Use the hosting provider's PORT environment variable.

Bind the server to 0.0.0.0.

Provide detailed instructions to:

1. Create the MongoDB Atlas cluster
2. Create a database user
3. Configure network access
4. Add environment variables
5. Seed the database
6. Push the project to GitHub
7. Deploy the application
8. Test the public URL in incognito mode

Do not claim deployment succeeded until the
public application has been verified.

==================================================
24. README DOCUMENTATION
==================================================

Create a professional README.md containing:

- Project overview
- Problem statement
- Features
- Technology stack
- Architecture diagram
- Project folder structure
- Frontend implementation
- Backend implementation
- MongoDB database design
- API documentation
- Installation instructions
- Environment variable configuration
- Database seed instructions
- CIN validation rules
- LLPIN validation rules
- Research sources
- Testing commands and actual results
- Technical decisions
- Known limitations
- Deployment instructions
- Live website link once deployed

Explain why MongoDB is used for reference data
and why submitted identifiers are not persisted.

==================================================
25. FEATURES TO AVOID
==================================================

Do not implement:

- Login and signup
- JWT authentication
- Admin dashboard
- Payment gateway
- Subscription system
- Company financial information
- Director information
- Company name lookup
- MCA scraping
- Chatbot
- AI API integration
- Unnecessary analytics
- Separate microservices
- Complex state management

Keep the project aligned with the FileSure task.

==================================================
26. DEVELOPMENT EXECUTION WORKFLOW
==================================================

Phase 1:
Inspect the existing repository.
Research the validation rules.
Explain the architecture and assumptions.

Phase 2:
Create the MERN project structure.
Configure frontend and backend dependencies.
Create MongoDB models and seed scripts.
Implement validation services.
Implement REST APIs.
Run backend tests.

CHECKPOINT A:
Show actual validation results, database connection
status, important assumptions and test failures.
Wait for my review before continuing.

Phase 3:
Build the professional frontend.
Implement the input panel and results interface.
Connect React to the Express API.
Complete responsive mobile layouts.

CHECKPOINT B:
Demonstrate the complete frontend-backend flow.
Show a valid CIN, valid LLPIN and invalid identifier.
Wait for my review.

Phase 4:
Perform complete QA testing.
Identify real defects.
Fix bugs.
Run all automated tests.
Check responsive design.
Run the production build.

Phase 5:
Complete README documentation.
Prepare GitHub and deployment configuration.
Verify application behaviour.

==================================================
27. IMPORTANT AI ASSESSMENT INSTRUCTIONS
==================================================

This assessment awards 35 marks for AI steering.

Explain important decisions and trade-offs during
development so I can understand the application.

Do not fabricate:
- AI chat history
- Artificial mistakes
- Research sources
- Test results
- Database connectivity
- Deployment status
- GitHub links

Create the ai-chats directory for my original
exported Markdown conversations.

Do not generate rewritten chat transcripts.

Do not write my demonstration video script.

Keep the code simple enough for me to explain
and modify during a live technical interview.

Begin with Phase 1 and Phase 2.

Build the actual working project using the
requirements above.
```

---

# 5. What your final website should contain

```text
┌──────────────────────────────────────────────────────┐
│  CIN Checker                         How it works    │
├──────────────────────────────────────────────────────┤
│                                                      │
│              CIN & LLPIN Checker                     │
│      Validate Indian business identifiers            │
│                                                      │
│  ┌────────────────────────────────────────────────┐  │
│  │ Enter identifiers                 Try Example  │  │
│  │                                                │  │
│  │  L17110MH1973PLC019786                         │  │
│  │  U62099KA2024PTC194183                         │  │
│  │  AAA-1234                                      │  │
│  │  ABC-12O4                                      │  │
│  │                                                │  │
│  │  4 identifiers                         Clear   │  │
│  │                                                │  │
│  │             [ Check Identifiers ]              │  │
│  └────────────────────────────────────────────────┘  │
│                                                      │
│  ┌──────────────┐ ┌──────────────┐ ┌─────────────┐  │
│  │ Total        │ │ Valid        │ │ Invalid     │  │
│  │ 4            │ │ 3            │ │ 1           │  │
│  └──────────────┘ └──────────────┘ └─────────────┘  │
│                                                      │
│  Results                  [ All | Valid | Invalid ]  │
│                                                      │
│  Identifier              Status     State    Year    │
│  L17110MH1973PLC019786    Valid      MH       1973    │
│  U62099KA2024PTC194183    Valid      KA       2024    │
│  AAA-1234                Valid      -        -       │
│  ABC-12O4                Invalid    -        -       │
│  └─ LLPIN suffix must contain four digits.           │
│                                                      │
│  Format validation only. Check MCA for registration. │
└──────────────────────────────────────────────────────┘
```

# 6. Suggested Three-Hour Timeline

| Development phase | Time |
|---|---:|
| Research and architecture | 15 min |
| MongoDB setup | 15 min |
| Backend and validation engine | 40 min |
| Frontend UI development | 40 min |
| API integration | 15 min |
| Testing and bug fixing | 20 min |
| Deployment and README | 15 min |
| Video and submission | 20 min |
| **Total** | **180 min** |

# 7. How to Maximize Your Assessment Score

| Category | Marks | What you should demonstrate |
|---|---:|---|
| AI steering | 35 | Research, questioning AI, reviewing output, genuine corrections |
| System architecture | 20 | Modular MERN architecture, cached mappings, clean APIs |
| Functionality | 20 | Accurate validation and edge cases |
| Presentation | 15 | Clear README and confident personal demonstration |
| Design | 10 | Professional responsive interface |
| **Total** | **100** | |

# 8. Final Submission Checklist

- [ ] Complete React frontend
- [ ] Complete Express backend
- [ ] MongoDB Atlas connection verified
- [ ] Frontend-backend integration working
- [ ] Validation tests passing
- [ ] Mobile and desktop layouts tested
- [ ] Public website accessible without login
- [ ] Public GitHub repository
- [ ] Complete README.md
- [ ] Original ChatGPT conversation exported
- [ ] Original Antigravity conversations exported
- [ ] All conversations inside `ai-chats/`
- [ ] AI conversation share links
- [ ] Personal demonstration video with camera and screen sharing

**Deadline:** Tuesday, 29 December 2026, 11:59 PM IST.

**Submission:** [FileSure - Send your work](https://careers.filesure.in/project/send)

**My advice, Harsh:** AI steering carries more marks than either architecture or functionality individually. Use the master prompt, but personally review both checkpoints. Test the agent's decisions, challenge incorrect assumptions and preserve genuine conversations. A working project that you understand and can modify during the interview is your strongest submission.

---

**Sources:**

- [Deploy a Node Express App on Render](https://render.com/docs/deploy-node-express-app?utm_source=chatgpt.com)
- [Deploy a Free Cluster - Atlas](https://www.mongodb.com/docs/atlas/tutorial/deploy-free-tier-cluster/?utm_source=chatgpt.com)

## Prompt:
12/27/2026, 1:39:05 PM

make the windows project using pythonfull frontend and backend vercel deploy&#x20;

# Send your work

We need all four, and every link must open for anyone without signing in. We test each link when you press Send and tell you which one to fix. You can send only once.

## The video: show us your project, as you would in a live interview

Imagine we are sitting across from you and we say, “Show us what you built.” Share your screen, turn your camera on, and talk us through it. About 5 minutes is enough, 10 at most.

We’d like to hear the story of your project:

- **What you built.** Open the page and use it, the way a customer would.
- **How the parts connect.** Trace one example from input to result. What could go wrong and how would you check it? You can use AI throughout. You don’t need to write or explain individual lines of code.
- **The decisions you made.** What did you choose, and why? What did you decide against?
- **How you steered the AI.** What did you ask for, and where did you have to change its direction?
- **What the AI got wrong.** Show us a real example.
- **How you fixed it.** How did you notice, and what did you do?

**Talk to us, don’t read to us.** In an interview you wouldn’t read your answers from a page, so please don’t do it here, and don’t ask AI to write a script. A few points on paper are fine. So are pauses, small mistakes and simple English. You built this, so nobody can explain it better than you.

**If you read from a script, we can’t take your project forward, because we can’t tell what you understand.**

**Live page**

The working page, open to anyone. Not a file and not localhost

**GitHub repository**

It must be public. We read your code from here, so push all of it

**Your AI chats**

Use each chat’s Share button and paste that link, one on each line, up to 10. The address in your browser bar is private. Also save each chat as a Markdown file (.md) in a folder named ai-chats in your repository, with a chat-export browser extension. We don’t accept a project without it: we can’t always open share links, and a chat we can’t read counts as not sent after that i will provide my git and push in it

## Response:
12/27/2026, 1:38:57 PM · gpt-6.3-astra-wm

I’ll leave the GitHub push for when you share the repository. I’ll package the Python project with a double-click Windows launcher and a Vercel deployment command, then check the interface in Chromium.

The Python API now returns errors with character positions and original line numbers. I’m connecting it to the form so “Fix line” selects the right entry even when the list contains blank lines or duplicates.

The correction flow passed on five screen widths. At 965 pixels, a few table labels broke across lines, so I’m adjusting the layout and rerunning the large-batch test.

The 10,000-entry browser test passed. The checker found the one invalid entry on line 10,000, selected it for correction, and exported all 10,000 rows. Vercel rejected the unauthenticated deployment, so I’ll include a Windows deploy script that signs you in through the browser.

All 15 Python tests now pass. One test caught a real error in my first implementation: `ßA-1234` got a generic “unknown format” message. I fixed the detector so it identifies the malformed LLPIN prefix. I’ll include that regression test in the project.

Connecting Vercel here would let me try publishing from your account. The Windows deploy script will also work as a separate sign-in route.

I’ve added repeatable browser tests for the correction flow, CSV export, mobile layouts and safe handling of pasted HTML. I’ll now run them from a fresh copy of the ZIP to check that the download contains everything it needs.

> **Worked**
>
> 
>
> **⁨Ran⁩ ⁨⁨2⁩ commands⁩**
>
> 
>
> **⁨Ran⁩ ⁨⁨12⁩ commands⁩**
>
> 
>
> **⁨Ran⁩ ⁨⁨12⁩ commands⁩ and searched the web**
>
> 
>
> **⁨Ran⁩ ⁨⁨3⁩ commands⁩**
>
> 
>
> **⁨Ran⁩ ⁨1 command⁩ and searched the web**
>
> 
>
> **Selecting Required Plugin for Task ▁**
>
> 
>
> **⁨Ran⁩ ⁨⁨6⁩ commands⁩**
>
> 
>
> **⁨Ran⁩ ⁨⁨3⁩ commands⁩ and ⁨used⁩ ⁨Library⁩**
>
> 
>
> Worked for 9m 49s

Harsh, I've built your complete **FileSure CIN & LLPIN Checker** using Python, with a responsive frontend and working backend.

## 1. Download the complete project

**[FileSure-Checker-Windows.zip](sandbox:/mnt/data/FileSure-Checker-Windows.zip)**

Extract the ZIP and open the project in VS Code or Antigravity.

## 2. Technology stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python Flask |
| API | REST API |
| Validation | Python validation engine |
| Testing | Unittest and Playwright |
| Windows server | Waitress |
| Deployment | Vercel-ready |

I used Python reference mappings instead of a database because this assessment requires identifier decoding without storing user submissions.

## 3. Implemented features

- Professional blue-and-white interface
- Custom Mumbai skyline illustration
- Light and dark modes
- Bulk CIN and LLPIN validation
- State, incorporation year and company-type decoding
- Exact character-position error messages
- Invalid entry correction
- CSV export and pagination
- Responsive mobile layout

## 4. Testing results

| Test | Status |
|---|---|
| 15 Python tests | ✅ Passed |
| 3 browser integration tests | ✅ Passed |
| 10,000 identifiers | ✅ Passed |
| Five responsive screen widths | ✅ Passed |
| CSV export | ✅ Passed |
| ZIP extraction and retesting | ✅ Passed |

Testing was performed in the available Linux environment with Chromium. The Windows launcher itself still needs verification on Windows.

## 5. Run on your Windows laptop

1. Install [Python 3.12](https://www.python.org/downloads/windows/).
2. Extract the ZIP.
3. Double-click **`Start-Windows.bat`**.
4. Dependencies will install automatically, and the website will open.

Local address: `http://127.0.0.1:5050`

## 6. Vercel deployment

I included **`Deploy-Vercel.bat`** for deployment. Vercel rejected the unauthenticated deployment attempt, so there is no public live URL yet.

You can connect Vercel here or run the deployment file after installing Node.js.

## 7. FileSure submission status

| Deliverable | Status |
|---|---|
| Complete frontend | ✅ Ready |
| Complete backend | ✅ Ready |
| Source code | ✅ Ready |
| README and research documentation | ✅ Ready |
| Public GitHub repository | ⏳ Awaiting your repository |
| Public Vercel website | ⏳ Authentication required |
| Original AI chat exports | ⏳ Your export required |
| Personal demonstration video | ⏳ Your recording required |

The `ai-chats` folder is already included for your original, unedited conversation exports.

**Next step:** Send me your GitHub repository URL when you're ready. I'll help you push the complete project and finish deployment. Don't share your password or access token in the chat.

- `FileSure-Checker-Windows.zip`

## Prompt:
12/27/2026, 1:51:31 PM

CONTIUNE

## Response:
12/27/2026, 1:51:21 PM · gpt-6.3-astra-wm

I’ll use the newly connected Vercel tools to publish the Python checker, then test the public URL without signing in. I’ll leave the GitHub push for when you send the repository.

Vercel has published the production site. The page and Python API both returned HTTP 200 without signing in. I’m checking the live correction flow at desktop and phone widths now.

> **Worked**
>
> 
>
> **⁨Ran⁩ ⁨⁨5⁩ commands⁩, ⁨used⁩ ⁨Vercel⁩, and explored files**
>
> 
>
> **⁨Ran⁩ ⁨⁨7⁩ commands⁩**
>
> 
>
> Worked for 1m 50s

## ✅ Successfully deployed on Vercel!

Harsh, your complete Python full-stack CIN & LLPIN Checker is now live.

### 🌐 [Open your live website](https://filesure-cin-checker-liard.vercel.app/)

**Live URL for submission:**
```text
https://filesure-cin-checker-liard.vercel.app/
```

### Deployment verification

| Component | Status |
|---|---|
| Frontend | ✅ Live |
| Python Flask backend | ✅ Live |
| Validation API | ✅ Working |
| Public access without login | ✅ Verified |
| Desktop interface | ✅ Tested |
| Mobile interface | ✅ Tested |
| Error correction | ✅ Working |

### FileSure submission progress

| Deliverable | Status |
|---|---|
| Live website | ✅ Completed |
| Source code | ✅ Completed |
| Public GitHub repository | ⏳ Pending |
| Original AI chat exports | ⏳ Pending |
| Personal demonstration video | ⏳ Pending |

The application performs format validation and decoding. It does not verify live MCA registration records.

## Next step — GitHub

Send me your **GitHub repository URL** so we can push the complete project.

You can create an empty public repository named `filesure-cin-checker` here:

[Create GitHub Repository](https://github.com/new)

## Prompt:
12/27/2026, 1:55:29 PM

[https://github.com/Satwikra/FILESURE.git](https://github.com/Satwikra/FILESURE.git) TAKE FULL ACCES

## Response:
12/27/2026, 1:55:19 PM · gpt-6.3-astra-wm

I’ll check access to `Satwikra/FILESURE`, inspect the repository for existing work, and push the tested Python project if write access is available. I’ll keep any existing files and history intact.

I verified that the repository is public and empty. The local project is linked to it, and all 15 Python tests passed again. GitHub still needs to authenticate the push. Please connect GitHub and grant write access to `Satwikra/FILESURE` only.

> **Worked**
>
> 
>
> **⁨Ran⁩ ⁨⁨4⁩ commands⁩ and ⁨used⁩ ⁨Plugin Management⁩**
>
> 
>
> **Selecting Required Plugin for Integration**
>
> 
>
> **Searching for GitHub integration**
>
> 
>
> Worked for 48s

Your repository is verified: [Satwikra/FILESURE](https://github.com/Satwikra/FILESURE).

- ✅ Public repository
- ✅ Project connected locally
- ✅ All 15 Python tests passed
- ✅ [Vercel website live](https://filesure-cin-checker-liard.vercel.app/)
- ⏳ GitHub push awaiting authentication

**Connect GitHub using the connection option above**, authorize access to `Satwikra/FILESURE`, and reply **DONE**.

I'll then push the complete frontend, backend, tests and documentation to your repository.

No password or personal access token needs to be shared here.

## Prompt:
12/27/2026, 2:13:23 PM

CONTINUE

## Response:
12/27/2026, 2:13:25 PM · gpt-6.3-astra-wm

I’ll check the new GitHub connection, publish the project to `Satwikra/FILESURE`, and verify that the public repository matches the tested source.

GitHub confirms write access, and the public repository is still empty. I’ll publish the 26 tracked files and compare GitHub’s file tree with the local one, including the bundled font and Windows launchers.

> **Worked**
>
> 
>
> **⁨Ran⁩ ⁨1 command⁩ and ⁨used⁩ ⁨GitHub⁩**
>
> 
>
> **⁨Used⁩ ⁨GitHub⁩ and ⁨ran⁩ ⁨⁨2⁩ commands⁩**
>
> 
>
> **⁨Used⁩ ⁨GitHub⁩ and ⁨ran⁩ ⁨⁨3⁩ commands⁩**
>
> 
>
> Worked for 53s

## ✅ Successfully pushed to GitHub!

Your complete FileSure project is now publicly available.

### Official submission links

| Deliverable | Link | Status |
|---|---|---|
| Live website | [Open Vercel](https://filesure-cin-checker-liard.vercel.app/) | ✅ Live |
| GitHub repository | [Satwikra/FILESURE](https://github.com/Satwikra/FILESURE) | ✅ Public |
| Source code | [View committed files](https://github.com/Satwikra/FILESURE/tree/main) | ✅ Uploaded |

### Verification completed

- ✅ All 26 project files uploaded
- ✅ Frontend and Python backend
- ✅ Windows installation and deployment scripts
- ✅ README and research documentation
- ✅ All 18 automated tests passed
- ✅ GitHub files match the tested source
- ✅ Public repository accessibility verified

## Two things remaining

### 1. AI chats

- Share this ChatGPT conversation using the **Share** button.
- Export the complete, unedited conversation as Markdown.
- Send me the exported `.md` file, and I'll push it into your [ai-chats folder](https://github.com/Satwikra/FILESURE/tree/main/ai-chats).

### 2. Demonstration video

Record your screen with your camera enabled for approximately five minutes. Explain the project naturally, including the genuine validation bug discovered and corrected during development.

**The project is technically complete. Your AI chat exports and personal demonstration video are still mandatory before submission.**

[FileSure submission portal](https://careers.filesure.in/project/send)



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)