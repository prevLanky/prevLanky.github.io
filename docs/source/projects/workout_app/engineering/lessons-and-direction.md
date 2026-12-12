# Engineering lessons and future direction

The project combines mobile product engineering with a study of architecture-driven,
AI-assisted development. The public lessons describe design rationale and limitations rather
than claimed experimental results.

## Modelling evolving training state

Training intent, prescription, execution and historical evidence have different meanings.
Representing them as one mutable object makes it difficult to preserve history or evaluate
progress consistently. The project separates these responsibilities while keeping ordinary
workflows understandable.

## Foundation components with real consumers

Persistence, history and performance evaluation cannot be designed from only their immediate
implementation. Statistics, corrections, recovery and future recommendations determine
additional requirements for identity, meaning and continuity.

The development process analyzes those downstream needs before treating a foundation as
settled, while avoiding speculative complexity that no approved requirement needs.

## Modularity and simplicity

Clear ownership is useful, but it does not justify a large number of tiny abstractions.
The preferred outcome is coherent reuse, meaningful domain boundaries and removal of
competing implementations.

Activity-specific semantics, authorization boundaries and different data lifecycle rules may
remain separate even where they share low-level code.

## Engineering competencies demonstrated

| Area | Public responsibility |
|---|---|
| Systems engineering | Responsibilities, dependencies, contracts and cross-system impact |
| Software architecture | Modular local-first boundaries and lifecycle ownership |
| Mobile engineering | React Native, Expo, TypeScript, device storage and interaction |
| Domain modelling | Training intent, execution, history and recommendations |
| Reliability engineering | Atomic changes, retries, restart and recoverability |
| Security engineering | Data classification, trust boundaries, privacy and review |
| Test engineering | Domain, architecture, integration, UI and native evidence |
| AI-assisted engineering | Scoped agents, independent review and defect auditing |
| Technical governance | Current requirements, decisions and release acceptance |
| Product engineering | Research-informed but explicitly scoped training behavior |

## AI-assisted change control

Coding agents can accelerate investigation and implementation, but they can also duplicate
rules, overstate evidence or choose locally convenient fixes. Requirements, system ownership,
bounded context and independent review are therefore engineering controls.

Separate review does not make a review infallible. A reviewer must evaluate actual source and
evidence rather than repeat the implementer's summary.

## Documentation authority

Documentation is useful when it keeps approved behaviour, implementation reality and execution
state distinct. It becomes a liability when obsolete decisions or conversational summaries are
treated as authority.

The public architecture should be updated from implementation evidence and supersede obsolete
public wording rather than maintain competing descriptions.

## Critical limitations

* An architecture that is coherent in documentation can still contain implementation defects.
* A passing test at one layer does not prove a complete user journey or native release.
* AI review shares some incorrect assumptions with implementation and does not replace testing.
* Training recommendations are not medical assessments or guaranteed performance outcomes.
* Synthetic simulation does not establish physiological efficacy.
* No measured AI productivity claim is established without a controlled comparison.

## Future engineering direction

The next meaningful milestone is to finish the approved offline product and establish evidence
for supported native platforms. That includes:

* coherent gym, running and cycling journeys;
* durable local data and recovery;
* backup and restore behavior;
* meaningful presentation and accessibility;
* applicable training intelligence;
* native build and device qualification;
* remaining integration and source verification.

Future connected functionality remains outside the current offline milestone. Synchronization,
identity, conflict resolution and remote authority introduce separate responsibilities that
should be evaluated against established local behavior.

## Engineering tradeoffs

The project has to balance several incompatible goals:

| Goal | Benefit | Cost or risk |
|---|---|---|
| Local-first simplicity | Offline availability and low setup | Backup, portability and future sync must be explicit |
| Strong invariants | Predictable data and behavior | Excessive abstraction can constrain useful training |
| Reuse | Less duplicate logic | Shared modules can become accidental domain owners |
| Agent acceleration | Faster bounded implementation | Incorrect assumptions can propagate quickly |
| Rich training intelligence | Personalization | Greater explainability and evidence requirements |
| Fast delivery | Earlier feedback | Incomplete native, recovery and release evidence |

Tradeoffs should be resolved in source and contracts, not merely in a status report. A feature
that weakens history correctness or recovery guarantees is not complete even if it is visually
usable.

## Failure modes in the engineering process

The process can fail without crashing the application:

* a plan interprets an intended design as completed implementation;
* a test duplicates production rules and validates only itself;
* an agent changes a shared model without updating all consumers;
* architecture review becomes a restatement instead of source-based criticism;
* a passing mobile unit test is used as release evidence;
* stale documentation remains authoritative after implementation changes;
* cleanup removes compatibility or recovery behavior.

The controls are current-source review, independent evidence, exact candidate qualification and
explicit remaining gaps.

## Definition of engineering progress

Progress is not measured by line count or generated test count. It is measured when a declared
behavior is implemented, consumed by its downstream boundaries and supported by evidence for
the intended platform.

Useful checkpoints include:

* source and contract consistency;
* real persistence and retry behavior;
* visible and accessible user-flow behavior;
* native build and device evidence;
* unresolved defects and risks;
* documentation that matches the current revision.
