---
decision_uuid: 4976070a-808a-4f8a-bd1b-a2956b746b3a
decision_slug: 2026-12-19-friction-a-default-adds-is-disclosed-where-it-is-met
title: "Friction a default adds is disclosed where it is met, with the change offered"
record_schema_version: 1
scope: principles
decided_on: 2026-12-19
concerns: [session-conduct, standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 68d9acf4-735f-4f71-8b5b-033a9a4cc50e, record_title: "Disclose Friction Where It Is Met"}
  - {record_kind: principle, record_uuid: 7e5bb47b-7f99-424e-9765-69df96be9a0e, record_title: "Least Surprise"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-31, stated_at: "2026-12-31T23:11:01Z"}
---

# Friction a default adds is disclosed where it is met, with the change offered

## Challenge Statement

Products and engines ship defaults that add friction on purpose. Examples are a confirmation before an action, a wait before a release is adopted, and a check that stops a commit. Each is right for most people, and some can be turned off or changed in settings. Someone who meets one without knowing it can be changed has two choices. They can bear a cost they need not, or they can work around it in a way that loses what the default protects. When the setting is documented only in a file or on a settings page, they have to know to look for it.

No principle in this module or in the `design-principles` module says that the person should learn this where the friction is felt. `principle:least-surprise` asks that behaviour match expectations and that changes be announced. A default can be fully expected and still cost a person more than it gives them.

## Decision

- **`principle:disclose-friction-where-it-is-met` is added to this module:** when a default adds friction, the person who meets it is told, the first time, that it can be turned off or changed and plainly what the risk of turning it off is, and is offered the change there rather than pointed elsewhere to make it. The principle record holds its statement and reason.
- **It holds in every line of work.** It covers a product's users and a group's members working through an engine alike, so it lives in this module (`guideline:principles` § A Principle and Its Home).
- **The risk is always stated.** Wherever a person is told that a frictional default can be turned off or changed, they are also told plainly what turning it off risks: what the default protects against, and what can go wrong without it. An offer to turn off a protection without its risk is not a disclosure.
- **It is disclosed once per person and default,** at the first encounter, and not repeated at later encounters or until dismissed. Being told again at every encounter would be friction of its own.
- **It declares no tension.** It was asked of each principle in this module and in the `design-principles` module. Following it never requires breaking another: it adds a disclosure and an offer, and it never changes the default itself.

## Rationale

A default is chosen for most people, so it is wrong for some. The friction usually exists because the default protects something, so the choice is only informed when the person learns what they would give up along with what they would save. The moment a person feels the cost is the moment they can best judge it, because the reason is in front of them. Offering the change in the same place turns the knowledge into a choice they can act on. Pointing them to a file or a settings page leaves most of them where they were.

The two closed questions of `guideline:principles` § Adding a Principle were asked of every existing principle.

**Is it the same value in other words? No.**

- `principle:least-surprise` concerns behaviour matching expectations and changes being announced. This concerns telling a person about a choice they already have, even when nothing surprised them.
- `principle:fail-loud-never-silent-loss` concerns failures being seen. Friction is working as intended.

**Can following it ever require breaking another? No.**

- `principle:fail-closed` and `principle:prefer-releases-proven-by-time` set protective defaults. This principle does not turn them off; it says that they can be changed, says what turning them off risks, and lets the person decide. A default that must not be changed is not a setting, and this principle does not ask for one to be made.

**When to revisit:** if a default exists whose disclosure would itself cause harm even with its risk stated, for example by inviting people to switch off a protection most need; that would be a tension to record with the principle that sets the default.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `principle:disclose-friction-where-it-is-met` joins this module's principles and its README index. It is in force once this Decision is ratified.
- Standards and tools that add a frictional default carry a notice shown once, at the first encounter, that states the risk of turning the default off and offers the change. Each default that does not yet do so is a gap in that tool or standard. It is recorded and fixed in the repository that owns it (`principle:work-conforms-to-standards`).
- No tension record is added.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
