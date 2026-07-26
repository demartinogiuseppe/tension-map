> **ARCHIVE — 3-arm validation run (incl. glebis/claude-skills 'balanced'). Not published on master. Kept as the reproducibility record behind the go/no-go call. Run 2026-07-25, claude-opus-5.**

# Build vs buy: digitizing HACCP records

**Prompt (identical in all three runs):**

> We're a small food company and want to digitize our HACCP records. Better to buy an off-the-shelf system or build our own internally?

## How this was produced

Every block below is a verbatim `claude -p` run. Nothing here is hand-written or
edited. Same prompt, same model, three arms, each in its own empty project
directory so no run could see another's context.

```
claude -p "<prompt>" --model claude-opus-5 --tools Skill --no-session-persistence
```

| Arm | Setup |
|---|---|
| **Default Claude** | empty project, `--tools ""` so no skill can load at all |
| **tension-map** | `.claude/skills/tension-map/SKILL.md` installed |
| **balanced** | `.claude/skills/balanced/SKILL.md` from [glebis/claude-skills](https://github.com/glebis/claude-skills) |

Plugins and session hooks were disabled in all three arms via a settings
override, so the only difference between arms is which skill is installed.
Restricting tools keeps the answer in the response text instead of letting the
model write it to a file. In the two skill arms, the skill fired on its own —
neither was invoked by name.

Run date: 2026-07-25. Model: `claude-opus-5`.


---


## Default Claude (no skill)

<sub>skill fired: none · 14.7s · 868 characters</sub>

**Buy**, almost certainly.

HACCP records are a regulated artifact, not just data entry. You need tamper-evident audit trails, retention/e-signature handling, corrective-action workflows, and CCP monitoring that an auditor will recognize on sight. Vendors carry that compliance burden and update it when regulation shifts — you'd be absorbing it permanently.

The real cost of building isn't v1, it's five years of maintenance with no in-house dev team. And a failed record system during an inspection is a business risk, not a bug ticket.

Build only if you already have thermometers/sensors or an ERP that nothing on the market integrates with — and even then, buy the core and build only the thin integration layer.

Worth knowing before I go further: do you have any in-house technical staff, and are you logging manually today or already have connected equipment?


---


## Claude + tension-map

<sub>skill fired: `tension-map` · 40.9s · 3332 characters</sub>

Before any recommendation, the map of this decision.

**Irreducible tension — asymmetric reversibility, and it runs the opposite way from intuition.** Buying badly is annoying: you export your records, eat a migration, switch vendors. Building badly is not symmetric. The person who writes it becomes the system's documentation, and in a small company that's one person who may leave. Worse, a homemade system fails silently — a validation bug in a temperature log doesn't announce itself, it surfaces during an inspection or a recall, retroactively, across every record it touched. "We can always buy something later" is true for the software and false for the records already sitting in it.

**Irreducible tension — whose HACCP.** Off-the-shelf systems are "HACCP-compliant" in the abstract: they implement the standard's shape. Your compliance is specific — your CCPs, your critical limits, your corrective actions, your product flows. The real question isn't whether the software is compliant, it's whether it can hold *your* plan without deforming it. Rigid products quietly push you toward documenting the process the software expects rather than the one you run, and that gap is precisely what an auditor is trained to find.

**Irreducible tension — measurable cost vs invisible cost.** The vendor quote is a number: €X/month, visible, easy to resent. The build cost hides inside salaries you're already paying, so it reads as free. It isn't. It's maintenance, regulatory updates, backups, access control, and the ongoing burden of proving to an inspector that your records are what they claim to be. Decisions collapse toward the quantified pole; here the quantified pole is the one you'd be rejecting.

**Apparent tension — "build" meaning "write software."** This is a false fork and probably the most expensive assumption in the question. Between a full product and a custom application sit configurable form platforms, a structured-forms layer over a database, and simply tightening your paper system before digitizing anything. "Internal" doesn't have to mean "engineered from scratch."

**Apparent tension — "digitize" as a neutral act.** Digitizing amplifies whatever plan you already have. If your HACCP plan has soft spots — vague critical limits, corrective actions nobody performs the same way twice — a digital system makes them legible and timestamped rather than fixing them. Some of what feels like a tooling decision may be a plan decision wearing a tooling costume.

**What you sacrifice per pole.** Buy → fit and control. You accept someone else's model of your process, a recurring cost, and dependence on a vendor who may pivot or fold. Build → you take on permanent custodianship of a compliance-critical system, and you assume the full evidentiary burden alone: no vendor documentation, no shared audit trail, no one else to point to when the inspector asks how you know a record wasn't altered.

**Missing datum.** What did your last inspection actually ask of your records — did anyone probe tamper-evidence, traceability of edits, or who signed what? If yes, building means building a validated system, which is a different and much larger project than the one you're currently pricing. If no, and the requirement is essentially legible, retrievable records, the build option becomes genuinely live.


---


## Claude + `balanced` (glebis/claude-skills)

<sub>skill fired: `balanced` · 64.9s · 4166 characters</sub>

**Decision mode.** Note upfront: the build/buy binary hides the option that usually wins for small food companies, so the table includes it.

## The real variable

HACCP record-keeping is a compliance commodity, not a differentiator. Nothing about your logs beats a competitor. That kills most of the strategic case for building — build only when the thing built is either a moat or unbuyable.

## Tradeoff

```
┌───────────────────┬──────────────────────┬──────────────────────┬──────────────────────┐
│                   │ BUY (vertical SaaS)  │ BUILD (custom)       │ CONFIGURE (no-code)  │
├───────────────────┼──────────────────────┼──────────────────────┼──────────────────────┤
│ Time to audit-    │ weeks                │ 6–18 months incl.    │ 1–3 months           │
│ ready             │                      │ validation           │                      │
│ Audit trail /     │ built-in, vendor     │ you must design AND  │ depends on platform; │
│ tamper-evidence   │ defends it in audits │ prove it             │ often the weak point │
│ Bus factor        │ vendor's problem     │ severe — one leaver  │ moderate             │
│                   │                      │ orphans compliance   │                      │
│ Regulatory        │ tracks standard      │ you track it         │ you track it         │
│ change tracking   │ revisions for you    │                      │                      │
│ 5-yr cost (1 site)│ low, predictable     │ high, back-loaded    │ low-moderate         │
│ Fit to odd process│ constrained          │ perfect              │ good                 │
│ Data portability  │ THE risk — see below │ full control         │ good                 │
└───────────────────┴──────────────────────┴──────────────────────┴──────────────────────┘
```

## The call

**Buy**, ~85% confidence, unless one of the flip conditions below holds.

The decisive asymmetry is audit defensibility. An auditor will ask how you prevent retrospective editing of a CCP log and who authorized each amendment. A vendor answers that with a shipped, referenceable feature. You would answer it with code you wrote and documentation you must maintain forever.

**Non-obvious risk to negotiate before signing:** your retention obligation outlives the subscription. If you stop paying, you still owe those records to auditors and inspectors. Require in the contract: full export of all records and audit trails in an open format (CSV/PDF with metadata), on demand and at termination. Test the export during trial, not at renewal.

**Also true regardless of choice:** buying does not transfer legal accountability. You remain the food business operator. You still must verify the configured system actually executes your HACCP plan — supplier qualification plus your own documented check that each CCP, limit, and corrective action maps correctly.

## What would flip this to build/configure

- Your monitoring is dominated by fridge/oven temperature — then the answer may be an IoT logging vendor, not a HACCP suite.
- You already run engineering staff and a platform (MES, Dataverse) where this is a module, not a project.
- Trials show no vendor models your actual process flow.
- Certification deadline is >12 months out AND spend is the binding constraint.

## Uncertainty / verify before committing

I have not verified current standard revisions or the applicability of electronic-records rules to your jurisdiction, and I could not run web searches to validate citations here. Confirm directly:

1. Which scheme you're certifying to (BRCGS, IFS, FSSC 22000, SQF) and its current clause on electronic records, backup, and authorized amendment.
2. EU: Reg. (EC) 852/2004 HACCP procedures and Reg. (EC) 178/2002 Art. 18 traceability. US: 21 CFR Part 117; check whether FDA's Part 11 enforcement-discretion position applies to your records — this one is frequently misstated by vendors and worth reading in the primary guidance.
3. Ask two vendors for a named reference customer at your scale who passed an audit on their system.

Tell me your certification scheme, site count, and what actually triggered this — deadline or paper pain — and I'll narrow it.


---
