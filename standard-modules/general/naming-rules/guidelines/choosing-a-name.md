---
guideline_uuid: 9d0dd477-cbd1-4758-bf8e-cfd6126ded14
guideline_slug: choosing-a-name
title: "Choosing a Name"
record_schema_version: 1
standing: draft
principles:
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
related_records:
  - {record_kind: decision, record_uuid: 7444230f-65b7-41fb-8a70-2b24a51fc777, record_title: "Naming rules are a default standards package"}
---

# Choosing a Name

How a name is chosen: how much of the process a name gets, how it is framed, the rules candidates are screened against and which apply to which type of name, how readers test it, what to do when a pass stalls, and what is recorded. A session reads it when a change introduces a `shared` or `foundational` name (§ Levels), or when a person asks for a naming pass. Every name also meets `guideline:naming`, whose identifiers it cites.

Each statement carries a permanent identifier, written `naming-rules#{words}`, never renamed or reused.

## Levels

- `naming-rules#level-first` Before anything else, two questions set a name's level: how far will the name be read, and what would a rename cost? An agent may raise a level and says why; the ratifier may lower one.

| Level | When | Examples | How much of the process runs |
| --- | --- | --- | --- |
| `local` | Read inside one result; cheap to rename | A variable that never leaves its function, a private function, a working file | None. The agent applies the rules for the name's type as it writes, including R1 to R4 and R10; lint checks the forms; the pull request is the review |
| `shared` | Used by others, stored, sent, logged or published | A stored field, a command, a registry value | A short pass in the session doing the work (`naming-rules#shared-pass`) |
| `foundational` | The name is the result, or other work is written in it | Group vocabulary, a brand, a permanent product | Every phase in full (`naming-rules#foundational-pass`) |

- `naming-rules#shared-pass` A `shared` name gets three lines of frame (what it is, where it is first seen, what the name must do) and one test sentence; three to five candidates, including "no new term"; the screening table; the collision check; a forward and a coverage question to a reader; and one row in the change's names table, which the ratifier reviews once per change.
- `naming-rules#foundational-pass` A `foundational` name gets every phase of § The Process. The frame is confirmed by a person before candidates are generated; five or more families come from at least two generators that do not see each other; reader tests use two wordings; the critique is a consideration with a critic. A second independent run is optional.

## Framing

- `naming-rules#frame-before-candidates` No candidate is proposed until these are written down:

| Question | What to write down |
| --- | --- |
| What is it? | One sentence defining the thing, its boundaries, and what it is not |
| What type of name is it? | Its one primary type, from § Which Rules Apply |
| Where is it first seen? | The exact sentence, heading or screen where a reader meets it |
| Who says or reads it? | Primary and secondary audiences, technical and not |
| What must the name do? | Its job: describe a capability, be spoken, rank, differentiate, own a value proposition |
| What already exists around it? | The vocabulary it will sit beside, so collisions can be checked |

- `naming-rules#test-sentences` Two or three test sentences are written before any candidate exists, including one spoken sentence if people will say the name aloud. The grammar around the blank does not presuppose a word ("an ___" does).
- `naming-rules#objection-as-question` A misreading a person has already stated becomes a pointed reader question before candidates exist.

## The Rules

Each rule has a test. § Which Rules Apply says which rules each type of name must meet. The lessons are the cases the rules came from.

| # | Rule | Test | Lesson it came from |
| --- | --- | --- | --- |
| R1 | Name the essence, not a side effect | Does the name describe what the thing is or does, rather than a symptom of it? | "Consistency engine" named a symptom; convergence is the mechanism |
| R2 | Accurate, with no misdirection | Read each word literally. Does any everyday meaning point the wrong way? | "Strategic" and "tactical" implied long and short term, but the tactical rules served long-term health |
| R3 | Whole, not partial | Does the name cover the entire thing, not one step or outcome of it? | "Accord" is one outcome of coordination, not the whole protocol |
| R4 | No collisions with existing vocabulary | Checked against every term in the surrounding system: could a reader confuse them? | "Foundational" beside the Foundation layer; "requirements" beside use cases |
| R5 | Plain language, no jargon | Would a reader outside the field understand it without a definition? | "Invariant", "datum" and "plumbline" were rejected for headline use |
| R6 | Don't grow a private vocabulary | Does the name pull focus to itself by building on another coined term or reviving an obscure one? | "Engine house" built on "engine" and reached for a historical term |
| R7 | Speakable | Said aloud in the test sentences, does it sound natural in everyday speech? (§ Speakable Without a Person) | "Ask our charter" fails; "ask our steward" passes |
| R8 | Scales and pluralizes | Does it work for the smallest and the largest user, a family and a company, and in the plural? | "Engine houses coordinating" against "stewards coordinating" |
| R9 | Layered meaning, where the role calls for it | Does it carry more than one true meaning, each obvious once seen? | "Fixed Guarantees": the adjective carries rigidity, the noun carries value |
| R10 | Values-consistent connotations | List every association, slang and symbols included. Does any contradict the group's values? | "Investments" framed users as revenue; an S-shaped mark read as a dollar sign; a pyramid risked "pyramid scheme" |
| R11 | Durable | Is any part a current buzzword likely to fade or sour? | "AI" was chosen over "agents"; "agentic" was dropped from the system type |
| R12 | Describes, doesn't sell | For a general capability or protocol: is it a neutral description anyone could adopt, not a product name? | Protocols over products: charter, exchange |
| R13 | Ownable and available (brand names only) | Are the domain, handles and trademark clear, checked privately before anything is announced? | standardsdriven.com was taken, so standardsdrivenai.com was chosen; a 15-character handle limit forced @StdsDrivenAI |
| R14 | Reclaim only with care | If a term has a negative use elsewhere, is the scope small enough to redefine, and does the text address it? | "Convergence" kept as the concept, not the headline, beside a published warning about an agentic convergence trap |
| R15 | Name and description can differ | Is the name doing too much? Split a short spoken name from a precise description | "Steward" is the name; "orchestration suite" is the description |

## Which Rules Apply

- `naming-rules#one-primary-type` Each name has one primary type, settled in the frame before any candidate is judged. A group may replace this matrix with its own by selecting another naming module.

● required, ○ preferred, – not applicable.

| Rule | Brand or category | System type | Structural term (layer, tier) | Everyday spoken noun | Protocol | Component | Concept term | Identifier or interface | Offering |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 Essence | ● | ● | ● | ● | ● | ● | ● | ● | – |
| R2 Accurate | ● | ● | ● | ● | ● | ● | ● | ● | ● (does not mislead) |
| R3 Whole | ● | ● | ● | ● | ● | ● | ● | ● | – |
| R4 No collisions | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| R5 Plain language | ● | ● | ○ (headline plain, body may be precise) | ● | ○ | ○ | ● | ○ | – |
| R6 No private vocabulary | ● | ● | ○ | ● | ○ | ● | ● | ○ | ○ |
| R7 Speakable | ○ | ○ | – | ● | ○ | ○ | ○ | – | ● |
| R8 Scales and pluralizes | ○ | ● | – | ● | ● | ● | ● | ○ | ○ |
| R9 Layered meaning | ● | ○ | ● | ○ | ○ | – | – | – | ○ |
| R10 Values-consistent | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| R11 Durable | ● | ● | ○ | ● | ● | ● | ● | ○ | ○ |
| R12 Describes, doesn't sell | – | ○ | ● | ● | ● | ● | ● | ○ | – |
| R13 Ownable and available | ● | ○ | – | – | ○ (distinguishable) | – | – | – | ○ |
| R14 Reclaim with care | ● | ● | ○ | ○ | ○ | ○ | ○ | – | ○ |
| R15 Name and description | ○ | ○ | – | ● | ● | ○ | ○ | ○ | ○ |

- `naming-rules#new-columns-are-starting-values` The cells of the last four columns are starting values, adjusted when the first real name of that type is chosen. An identifier, interface or component also meets the forms of `guideline:naming`.
- `naming-rules#offerings-need-their-own-rules` An offering (a flavour, a plan) also needs rules the selling group writes: appeal, sound, standing out where it is seen, meaning in other languages, labelling law. Appeal is judged by a few real people.

## Self-Description and R15

R5 asks whether a word is understood; the self-description test (`naming-rules#self-description`) asks whether a new reader can tell what it names. A name can pass the first and fail the second; R15 is the remedy, pairing the name with a description.

- `naming-rules#self-description-by-type` Which one a name must meet depends on its type:

| Type | Requirement |
| --- | --- |
| Identifier, interface, registry value, concept term | Self-description, read within its namespace and beside its siblings |
| Component | Self-description. If two families produce no passing name, an R15 pairing is allowed with the ratifier's sign-off |
| Spoken noun, system type, structural term, protocol | R5, plus a paired description at first use and in the term's registry entry; a program checks the pairing is there |
| Brand, offering | R15 preferred |

## The Process

Nine phases, after the level is set; phases 1 to 3 finish before any candidate is written.

1. **Frame** (§ Framing).
2. **Select the rules** that apply to the name's primary type, and mark any that are hard requirements for this case.
3. **Inventory the vocabulary.** List every existing term the name will sit beside, by a query over the registries the session may read, to check collisions (R4) and avoid building on coined terms (R6).
4. **Generate in families,** themed directions that can be accepted or rejected whole, rather than one long list. "No coined term" is always a family, and names a person has already offered enter as one more family, screened like the rest.
5. **Screen** (§ Screening).
6. **Test in context** (§ Reader Tests): place the strongest in the sentence or screen where the name is first seen, run a forward test (a reader sees only the name) and a coverage test (a reader sees what the thing does and judges whether the name covers it), and say the spoken sentences aloud.
7. **Critique, then converge.** Argue the strongest case against the leading option, from a reviewer who did not generate it, then find the common ground anchored on the purpose. For a `foundational` name this is a consideration with a critic; for a `shared` name the pull request review is the critic.
8. **Decide and record** (§ What a Pass Records).
9. **Verify.** A program confirms the old term is gone outside its record. For a brand: check domain, handles and trademarks privately, then secure them in one sitting.

## Screening

- `naming-rules#three-outcomes` Every generated name gets a row, and each rule gives it one of three outcomes. Findings are never counted against each other. If nothing passes, the record says so.

| Outcome | Meaning | Consequence |
| --- | --- | --- |
| Fails | The rule's test is failed on the evidence in hand | Dropped, if the rule is required |
| At risk | A named test or lookup could clear the finding | Recorded as leading, not yet choosable, with what would clear it; cannot be chosen until cleared |
| Passes | No finding | Advances |

- `naming-rules#pre-screens` Two pre-screens run on every candidate and can only give "at risk": the unhyphenated reading test (how a reader brackets the compound with its hyphens removed) and the short-form test (what people will shorten it to, and whether that short form collides). A short form that collides is at risk until a person accepts it by name.
- `naming-rules#collision-check` The collision check finds exact, normalized and near matches by program; the same word with two definitions, or two words with one definition, by a closed question over definitions of the same type that share words; an established outside meaning by a cited, dated lookup; and whether readers actually confuse two terms by a reader test, never by the program.

## Reader Tests

A reader test asks a reader, from a closed set of options, what a name means. The rules below are what made earlier results trustworthy.

- `naming-rules#reader-without-context` The reader has no session context: a reader inside a working session is not blind, since the session's instructions may already describe the thing.
- `naming-rules#no-shared-words` The answer options share no word with any candidate; one shared word can move a result from certain to nothing.
- `naming-rules#neither-option` Every option set includes a "neither" option.
- `naming-rules#two-wordings` Every question is asked in two wordings. A name passes only if the right reading leads in both, and the verdict cites the worst figure on record.
- `naming-rules#incumbent-control` An option set is valid only if the incumbent name, or another control, fails it. A set the control passes is thrown out.
- `naming-rules#no-answer-in-the-question` A sentence that states the thing's job is not a test, since it cannot fail.
- `naming-rules#definition-out-of-view` A spoken term is tested with its definition out of view, the way it will be heard.
- `naming-rules#questions-printed` Every question asked is printed in the record, so the result can be audited and replayed.

## Speakable Without a Person

R7 asks whether a name sounds natural said and heard. A machine can check part of that, never all of it.

- `naming-rules#speakable-at-risk-only` An agent's pre-screen for R7 can only mark a name "at risk", never "fails" or "passes". A person clears it. The sign-off may be delegated to any member, and takes about a minute per change.
- `naming-rules#read-aloud-list` The read-aloud list given to that person includes the test sentences and every short form.
- `naming-rules#round-trip-trial` A spoken round trip (the sentence spoken by text-to-speech, transcribed by speech-to-text, across several voices, checking whether the name survives) is tried against a person once, on a kept set. It does not count toward R7 until its results have been compared with a person's and agree, like every other stand-in.

## When a Pass Stalls

- `naming-rules#stall-checklist` A pass has stalled when two families have failed, or the same objection has come back twice. Work through these in order; the order is a starting value, built from one case.
  1. **Name the requirement every candidate fails.** Ask the ratifier whether it stands, and whether the frame is right. This is the cheapest step and the most likely cause.
  2. **Restate what it is not,** and screen the survivors against it.
  3. **Ask whether it is one thing.** If every name fails R3, it may be two things.
  4. **Move the load:** between name and description (R15), program and subcommand, word and defining sentence.
  5. **Turn a person's objection into a reader question,** with the guards of § Reader Tests.
  6. **Reframe the object** from the recipient's side, the giver's side, or the result, and write the compounds too, including any established field term.
  7. **Change the generator:** a blind agent, or a different model, given the frame only.
  8. **Stop after one reroute.** After one reroute with no new leading name, go to the person.
  9. **Exit** by choosing from the best two, each with the rule it fails, or by keeping the incumbent and deferring, with a trigger.
- `naming-rules#what-made-it-fruitful` When a reframed pass resolves a case the earlier passes did not, the pass states what about the different approach worked, and what did not, so later hard cases can start from it. A lesson that generalizes becomes a rule, a test sentence or a step here.

## What a Pass Records

- `naming-rules#decision-record` The record of a pass holds the frame; the chosen name and the description it pairs with; each rejected name with the rule that ruled it out; every reader question and its result; and, after a stall, what made the pass fruitful.
- `naming-rules#first-choice-before-ruling` The process records its first choice before the ratifier decides. The ratifier may note a name already in mind before seeing the table. Generators never see the ratifier's candidates.

## From Manual Decisions to Fewer

The aim is that a person is asked only for what needs a person: taste, values and legal exposure.

- `naming-rules#manual-at-first` At first the ratifier decides each `foundational` name, decides `shared` names from one table per change, and sees `local` names in the ordinary pull request.
- `naming-rules#stages` A name type moves from **decide** to **confirm** (the ratifier confirms or overrides one recommendation) after 20 first-choice matches in a row, and from **confirm** to **notify** (a digest, with one name in ten audited) after 30 more confirmed unchanged and a passing replay of the kept set. A rename, a reported misreading, a failed audit or a failed replay returns the type to **confirm**.
- `naming-rules#fair-measures` Runs where the ratifier's preference was known in advance are excluded from first-choice match and recall.
- `naming-rules#stays-with-a-person` R3, R7, R9 and R14 are always judged by a person. Brand, offering and system-type names never leave the ratifier's hands. Each override the ratifier makes becomes a rule with its lesson, a changed cell, a test sentence or an association for R10, and each addition replays the kept set.
