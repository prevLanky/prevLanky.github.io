# Data protection and privacy

Data protection is a lifecycle problem, not a single encryption setting. It must cover
collection, classification, access, processing, transfer, retention, recovery and deletion.

## Define purpose before collection

Every collected field should have:

* a business or security purpose;
* a system owner;
* a classification;
* an authorized user or workload;
* a retention trigger;
* a deletion or de-identification method;
* an incident and export handling procedure.

Collecting data because it might be useful later is a future liability. A system should not
request or duplicate personal or sensitive data without a corresponding purpose and control.

## Data classification

| Class | Typical example | Minimum design concern |
|---|---|---|
| Public | Public documentation | Integrity and availability |
| Internal | Internal process or non-sensitive inventory | Authorized access and accidental disclosure |
| Confidential | Customer, employee or security information | Least privilege, encryption and audit |
| Restricted | Credentials, regulated records or secret material | Stronger identity, isolation and lifecycle control |

A simple classification is more useful if it results in rules. For example:

* restricted secrets do not appear in source or logs;
* confidential data is not copied into developer or analytics environments without approval;
* public data cannot become an authority for restricted configuration;
* internal telemetry cannot expose raw personal or security-sensitive fields.

## Data states

### Data at rest

Controls include encryption, access policy, key lifecycle, snapshot protection and storage
isolation. Encryption only protects data from a relevant attacker if the key and authorization
path are not simultaneously exposed.

Consider:

* platform-managed or customer-managed keys;
* key rotation and emergency decryption;
* database, file, backup and snapshot coverage;
* metadata and indexes, which may reveal sensitive context;
* deletion behavior and retained copies;
* export or restore controls.

### Data in transit

Protect data between networks and components with authenticated TLS or another agreed
mechanism. Verify:

* certificate and hostname validation;
* permitted protocol and cipher policy;
* mutual authentication where identity must be bidirectional;
* private network and public endpoint behavior;
* intermediate proxy or gateway trust;
* logging that does not capture payload or secrets.

### Data in use

Sensitive data may exist as plaintext in memory, buffers or application processes. Controls can
include process isolation, workload separation, hardware-backed environments, short-lived
credentials and minimized secret scope. Confidential computing may help in a specific threat
model, but it does not replace application authorization or secure software.

## Privacy versus security telemetry

Security systems need enough information to investigate actions, but collection may create a
second privacy and security risk. Before adding detailed logs or analytics, decide:

* whether the field is required for a detection or incident;
* whether it can be pseudonymized or hashed;
* who can search raw values;
* whether the value will enter third-party or training systems;
* retention and deletion requirements;
* whether retention creates a new regulated data set;
* how access is reviewed and audited.

Hashing is not always equivalent to pseudonymization. Stable identifiers can still support
re-identification when joined with other data.

## Common control mistakes

* encrypting data while leaving backups or snapshots readable;
* storing secrets in environment variables and copying them into process or crash logs;
* treating managed disks as proof that application exports are protected;
* exporting data with file permissions inherited from the wrong user;
* keeping every log indefinitely without a purpose or deletion process;
* returning personal or internal fields in API errors;
* granting read access for troubleshooting instead of using a scoped export;
* deleting application records while retaining search indexes or replicated copies;
* using a customer-managed key in a service where recovery and access dependencies are not tested.

## Encryption decisions

Encryption is useful because it separates data access from key access, but product choice depends
on operational ownership:

| Approach | Advantage | Disadvantage |
|---|---|---|
| Platform-managed key | Low operational work | Less customer control over key lifecycle |
| Customer-managed key | Explicit key policy and revocation | Key outage or permissions can stop the service |
| Application encryption | Separates app data from platform access | Key distribution, recovery and format evolution become application concerns |
| Field-level encryption | Limits encrypted-data exposure | Querying and indexing are harder |
| Hardware-backed key | Strong key protection | Availability, migration and attestation complexity |

The key owner must be able to recover or revoke it. A key nobody can rotate and no backup can
restore is not a mature design.

## Deletion and retention

Deletion should include:

* primary records;
* replicas and read models;
* search or analytics copies;
* backups and archive rules;
* exports and support copies;
* cached material;
* identity and audit evidence required by separate obligations.

Distinguish deletion from de-identification and from legally required audit retention. Deleting
application data does not require deleting evidence that the deletion occurred, if the record
itself is minimized and separately protected.

## Verification

Review data protections with:

* data-flow inventory;
* classification and purpose list;
* authorized identity and role matrix;
* negative access tests;
* encryption coverage and key-rotation test;
* log and error review;
* export and restore test;
* deletion and replication test;
* access-review evidence;
* privacy impact or legal review where required.
