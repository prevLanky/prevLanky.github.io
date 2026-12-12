# File Processing System

This is a design/architecture for how to securely handle files that are uploaded to a webserver from internet.

```{graphviz}
:caption: Secure File Upload & Scanning Architecture
:align: center

digraph architecture {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    /* =======================
       TRUST ZONES
       ======================= */

    subgraph cluster_edge {
        label="Edge Node Pool (Internet-facing)"
        style="filled"
        color="#FFE6E6"

        browser [label="User Browser\n(Anonymous / JWT-based)", fillcolor="#FFFFFF"]
        web [label="Webserver (FastAPI)\n• Upload API\n• Status API\n• JWT Issuer", fillcolor="#FFCCCC"]
    }

    subgraph cluster_control {
        label="Control Node Pool (Trusted Internal)"
        style="filled"
        color="#E6F2FF"

        jobmaster [label="Job Master\n• Valkey consumer\n• Orchestrates scans\n• Updates DB\n• Moves files", fillcolor="#CCE5FF"]
        valkey [label="Valkey\n(Stream + Consumer Groups)", fillcolor="#CCE5FF"]
        postgres [label="PostgreSQL\n• Files\n• Jobs\n• user_id ownership", fillcolor="#CCE5FF"]
        minio [label="MinIO Object Storage\nBuckets:\n• incoming/\n• clean/\n• quarantine/", fillcolor="#CCE5FF"]
    }

    subgraph cluster_scanner {
        label="Scanner Node Pool (Sandbox / Untrusted)"
        style="filled"
        color="#FDEBD0"

        scanner [label="ClamAV Workers\n• Stateless\n• Stream-based scan\n• No DB/Storage access", fillcolor="#FAD7A0"]
    }

    /* =======================
       USER FLOW
       ======================= */

    browser -> web [label="1. Upload file\n(POST /upload)"]
    web -> browser [label="2. Return file_id + JWT"]

    /* =======================
       FILE INGESTION
       ======================= */

    web -> minio [label="3. Stream upload → incoming/"]
    web -> postgres [label="4. Insert file row\nstatus=QUEUED\nuser_id"]
    web -> valkey [label="5. XADD scan job\n(file_id, user_id)"]

    /* =======================
       JOB ORCHESTRATION
       ======================= */

    valkey -> jobmaster [label="6. XREADGROUP\n(one master claims job)"]
    jobmaster -> postgres [label="7. UPDATE status=SCANNING\n(atomic claim)"]
    jobmaster -> minio [label="8. GET object\nfrom incoming/"]
    jobmaster -> scanner [label="9. Stream bytes\n(scan request)"]

    /* =======================
       SCANNING RESULTS
       ======================= */

    scanner -> jobmaster [label="10. Scan verdict\n(CLEAN / INFECTED)"]
    jobmaster -> postgres [label="11. UPDATE status\nCLEAN / INFECTED"]
    jobmaster -> minio [label="12a. Move to clean/\n(if CLEAN)"]
    jobmaster -> minio [label="12b. Move to quarantine/\n(if INFECTED)"]
    jobmaster -> valkey [label="13. XACK job\n(remove from stream)"]
}
```


## Requirements

- The system needs to integrate with different web applications without assuming a single framework or identity provider;
- Each file needs to have a defined treatment: reject, quarantine, sanitize or approved-for-use;
- Each file needs to be considered untrusted and must never execute in a trusted application environment;
- Each file needs to be processed in a sandboxed or separate ephemeral environment;
- Access to uploaded files needs to be controlled and limited by principal and state;
- The system needs to be configurable for different deployment models;
- The system needs to be denial-of-service resistant at upload, queue and processing boundaries.

## Security principles
- Principle of least privilege
- Separation of concerns
- Trust boundries
- Blast-radius containment (isolation)
- zero-trust (later stage, but prepared for)
- Minimal retention, store artefact/metadata instead of complete file
- Non-repudiation (for when user login is used)
- Immutable
- Defense in depth
- Store artefact/metadata


## Use Cases

Use this pattern when uploaded content must have an independent state before it is used:

* malware or untrusted-document screening;
* format conversion, image resizing or metadata extraction;
* archival intake for later review;
* tenant-specific processing with different quotas or retention;
* file exchange where availability and integrity are more important than immediate transformation.

Do not use an online malware or format check as the only data-handling control. Archive extraction,
parser bugs, path traversal and downstream format interpretation require their own boundaries.

## Components
### File storage
#### Requirements

* separate incoming, clean and quarantine content, preferably with incompatible credentials;
* create objects only with server-generated names and never with the original filename as a path;
* authenticate upload ownership separately from a public file identifier;
* set object size, total quota and lifetime limits before streaming to storage;
* encrypt content at rest and retain keys through the required lifecycle;
* prevent the web tier from directly overriding object state or bypassing the job record;
* keep original-content retention short and delete objects with their metadata according to policy.

Object storage does not establish a clean or infected state. The metadata and state transition must
record the authority that approved publication.

### Message queue
#### Requirements

* publish an immutable job reference containing no secrets or content;
* use explicit states and one-party atomic claiming where possible;
* support retries with bounded attempts and a delay that prevents retry storms;
* retain poison or abandoned jobs for forensic review;
* delete or expire acknowledgments and payload references according to retention;
* restrict producers, consumers and administrative actions by separate identities.

At-least-once delivery is likely; processors and state transitions must therefore be idempotent.
Exactly-once behavior should not be assumed for storage moves, database updates and queue
acknowledgment.

### File processors (Slave)
#### Requirements

* run with no database, management or inbound network access unless explicitly required;
* execute each job in a fresh or strongly isolated environment;
* enforce process, memory, CPU, output, disk and wall-time limits;
* use the smallest parser and library set necessary for the supported format;
* return a structured verdict and evidence, not an executable or untrusted script;
* delete temporary content even after crash or timeout;
* reject unsupported formats and never fall back to “execute with installed tools.”

Antivirus detection is an evidence signal and not proof of absolute safety. A sanitizer must have a
defined output format, parser, resource constraints and validation test. When the downstream use
cannot tolerate malformed or active content, prefer conservative format allowlisting and re-encoding
instead of attempting to repair every input.

### Job orchestrator
#### Requirements

* bind a job to an authenticated owner and approved tenant;
* make state transitions auditable and fail closed on inconsistent state;
* isolate content moves from queue acknowledgment so retries remain safe;
* coordinate scan timeout, retry, quarantine and administrative review;
* prevent a compromised processor from deciding ownership or publication credentials;
* limit status visibility to authorized principals;
* expose queue age, retry count, processing duration and failure signals.

The orchestrator should not stream content directly through a general-purpose application service
when the processor can pull a short-lived, scoped object reference.

### Job storage
#### Requirements

* separate metadata ownership from object storage authority;
* store only the minimum identifying fields and state history;
* make state transitions append-only or otherwise auditable;
* protect job and file identifiers from unauthorized enumeration;
* enforce retention and deletion, including orphaned object cleanup;
* keep the database free of raw file content unless that is an explicitly protected requirement.

## Threat-model decisions

| Threat | Preferred control | Residual risk |
|---|---|---|
| Anonymous upload abuse | Authentication, quotas, size limits and backpressure | Legitimate bursts may be rejected |
| File with malicious archive or parser structure | Ephemeral sandbox and format-aware validation | Unknown exploit or parser vulnerability |
| Known malware | Antivirus or reputation engine plus quarantine | Heuristic and signature coverage gaps |
| Cross-user object access | Scoped object token and resource authorization | Token or metadata leak |
| Scanning bypass | State machine requires verdict before clean publication | Operator or control-plane misconfiguration |
| Scanner compromise | No DB or management access and disposable workers | Shared-host or kernel escape |
| Queue replay or duplicate | Idempotent claim and state transitions | Retry may delay or duplicate audit evidence |
| Metadata versus object mismatch | Periodic reconciliation and digest verification | Reconciliation window |
| Resource exhaustion | Limits on bytes, counts, CPU and time | Distributed load or storage capacity loss |
| Quarantine retention misuse | Restricted access, deletion policy and audit | Insider or privileged administrator abuse |

## Component alternatives

| Need | Managed alternative | Self-hosted alternative | Design tradeoff |
|---|---|---|---|
| Object storage | Cloud object store | MinIO or clustered storage | Managed identity and lifecycle versus operational control |
| Queue | Managed stream or job broker | Valkey, Kafka or RabbitMQ | Delivery and retry semantics differ |
| File database | Managed SQL or document store | PostgreSQL | Consistency and metadata query model |
| Scanner | Managed malware/DFR service | ClamAV or specialized engine | Managed scale versus private-content exposure |
| Sanitizer | Commercial document/image sanitizer | Format-specific libraries | Compatibility versus implementation confidence |

Select formats and downstream capabilities before choosing a sanitizer. A generic parser can preserve
active content or reject ordinary files; a purpose-built transformation should define exactly what
is kept and what is dropped.

## State model

Recommended states include `queued`, `claimed`, `scanning`, `clean`, `infected`, `quarantined`,
`rejected`, `failed` and `expired`. Not every state needs an external value, but transitions should
be explicit:

* `queued` -> `claimed` -> `scanning` after the processor has opened the object;
* `scanning` -> `clean` or `infected` after a structured result;
* `clean` -> object is published to the clean zone;
* `infected`, unsafe or unsupported -> `quarantined` or `rejected`;
* timeout or infrastructure failure -> `failed` and bounded retry;
* retention expiry -> `expired` followed by object and metadata deletion.

The clean-zone credential should be granted only after the verdict and integrity checks succeed.
The original object should not be moved or rewritten between the scan and publication unless the
job record and digest prove what was processed.

## Failure modes and recovery

| Failure | Safe behavior | Recovery |
|---|---|---|
| Upload interrupted | Keep only partial object until timeout; do not enqueue | Abort and delete the object |
| Queue unavailable | Reject new jobs or accept with an explicitly recoverable state | Restore queue and reconcile accepted objects |
| Job database unavailable | Do not publish clean objects | Restore database and reconcile current object state |
| Scanner unavailable | Remain scanning or fail closed | Retry, quarantine or manual review under policy |
| Scanner times out | Terminate and quarantine the job | Increase one scoped limit only after evidence |
| Storage move fails | Keep source and mark state precisely | Reconcile by job ID and digest; never guess |
| Processor crashes | Job becomes retryable or abandoned | Idempotent claim and cleanup |
| Queue duplicate | Ignore completed job and avoid double move | Verify state, digest and evidence |
| Quarantine is compromised | Restrict access and revoke credentials | Rotate credentials and review audit evidence |

Run reconciliation against object existence, metadata state and queue state. A missing clean-object
record should not turn an orphaned object into an approved file.

## Testing and evidence

Minimum test coverage should include:

* valid and invalid MIME types independent of filename;
* size at, above and across configured limits;
* nested, malformed and password-protected archives;
* known antivirus test patterns in an isolated environment;
* parser exhaustion and timeout cases;
* cross-user ID, filename and object-name confusion;
* queue duplication, restart and lost acknowledgment;
* database or storage outage between state updates;
* clean, quarantine and deletion lifecycle;
* ephemeral-worker filesystem and network isolation;
* source, digest and state reconciliation after a crash.

Evidence is design-only until deployment-specific records exist. A complete report should include
sample file identities rather than raw content, scanner configuration and engine version, verdict,
processing time, object digest, queue event, state history and the identity that approved each
transition. A malware-signature hit is not the same as sanitizer validation or data-leak prevention.

## Common pitfalls

* trusting MIME or filename more than content;
* allowing a web server to move files to clean storage;
* giving scanner workers database or management credentials;
* assuming one antivirus result establishes file safety;
* processing the wrong object after queue retry;
* treating duplicate queue delivery as a two-file operation;
* deleting only the original but retaining metadata or orphaned clean/quarantine objects;
* returning public download URLs before authorization and state verification.

## Authoritative references

Useful references include the [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html),
[OWASP Application Security Verification Standard](https://owasp.org/www-project-application-security-verification-standard/)
and [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) for secure delivery and evidence.

