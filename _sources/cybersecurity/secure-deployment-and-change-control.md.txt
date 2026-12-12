# Secure deployment and change control

A secure deployment process is not only a CI/CD pipeline. It combines source authority,
artifact provenance, approval, configuration, promotion, verification, rollback and operational
evidence.

## The deployment chain

```text
approved source
  -> reproducible build
  -> artifact and provenance
  -> policy checks
  -> environment approval
  -> deployment
  -> runtime verification
  -> evidence and rollback
```

Each stage should identify:

* who owns it;
* what input is accepted;
* what artifact or decision is output;
* what can fail;
* how failure is detected;
* whether the result is replayable;
* how the evidence is retained.

## Configuration as code

Infrastructure and deployment configuration should be reviewed and reproducible. Code alone is
not enough if an environment has untracked manual changes.

Best practices include:

* one declared source of desired state;
* pinned provider, module and tool versions;
* separate review and deployment identities;
* no credentials in templates or logs;
* environment-specific inputs supplied through a restricted mechanism;
* plan or diff review before mutation;
* an interruption-safe and repeatable apply process;
* deployed-state comparison after application;
* rollback or reconciliation for partial changes.

Infrastructure drift is a security signal. A resource that differs from approved policy may be
an old configuration, a manual bypass or an incomplete deployment.

## Promotion controls

Promotion should add assurance rather than simply copying an artifact.

| Environment | Typical validation |
|---|---|
| Development | Unit, integration and policy tests |
| Test | Realistic configuration, negative tests and migration behavior |
| Preview | Human approval, external interfaces and operational monitoring |
| Production | Provenance, signed change, rollback prerequisites and final monitoring |

The same artifact digest or immutable version should move through stages where possible. A
rebuild for production can invalidate prior testing and provenance.

## Separation of duties

Important changes should separate:

* source author;
* source reviewer;
* build identity;
* artifact approver;
* deployment identity;
* runtime owner;
* incident approver.

The number of separate people is less important than ensuring that one identity cannot create,
approve and publish a sensitive change without independent review. A broken separation of duties
can still exist where multiple personas share a repository, pipeline or role.

## Change approval

Approval should be proportional to risk:

* dependency and low-risk changes can use documented policy and automated tests;
* network, identity or encryption changes require explicit owner review;
* emergency changes require post-change review and expiry;
* security exception changes identify compensating controls and reversibility;
* database or state migrations require backup, compatibility and rollback evidence.

A successful deployment is not post-approval evidence. Approval should occur on the planned
change and the exact artifact or configuration that is deployed.

## Safe release patterns

| Pattern | Advantage | Risk |
|---|---|---|
| Big-bang replacement | Simple execution | Large blast radius and limited rollback |
| Rolling deployment | Lower capacity impact | Mixed versions and slow failed-feature detection |
| Blue/green | Fast environment switch | Cost and state or identity compatibility |
| Canary | Detects limited exposure | Difficult correlation and small sample size |
| Feature flag | Separates deployment from activation | Flag authority, cleanup and configuration drift |
| Database migration-first | Can support compatibility | Intermediate schemas and reversible data changes |

The pattern should include a kill switch or rollback mechanism. For data, a code rollback cannot
always reverse schema or deleted records.

## Common deployment mistakes

* granting the CI runner production administrator authority;
* approving a source change but rebuilding a different artifact;
* using latest tags instead of immutable digests;
* deploying application and policy simultaneously without an integration test;
* enabling public access before DNS or TLS is verified;
* treating a successful container start as application readiness;
* skipping migration backup because the change is "small";
* retaining emergency credentials after an incident or fire drill;
* deleting previous artifacts before rollback evidence is available;
* accepting a deployment without post-change logs or health signals.

## Readiness gates

A deployment gate can combine:

* source and dependency review;
* signature or provenance verification;
* vulnerability and secret findings;
* policy-as-code checks;
* database compatibility;
* capacity and resource headroom;
* network and identity path test;
* rollback package and runbook;
* monitoring coverage;
* change owner and expiry.

The gate should fail with an actionable reason. A generic "security passed" result hides what
was and was not checked.

## Rollback versus forward recovery

Prefer forward recovery when:

* old code cannot safely interpret a new data format;
* data has already been deleted or transformed;
* the rollback version has a known dependency issue;
* reversing a policy change would leave it weaker.

Prefer rollback when:

* the deployment is stateless;
* the previous artifact was tested;
* database schema remains backward compatible;
* no external state or ledger was mutated.

Every release needs a defined result: "rollback", "forward fix", "isolate" or "accept partial
capacity". Ambiguous release ownership slows recovery.

## Operational verification

After deployment, verify:

* intended identity and permissions;
* network listeners and private/public routes;
* application health and dependency access;
* data migration and record counts;
* audit, metric and alert coverage;
* secret and certificate expiry;
* resource headroom;
* rollback or feature-disable behavior;
* removal of temporary credentials or firewall exceptions.
