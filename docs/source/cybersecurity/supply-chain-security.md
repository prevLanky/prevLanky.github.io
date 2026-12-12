# Supply-chain security

Supply-chain security protects the sources, dependencies, build systems, artifacts and
promotion paths that produce a deployed service. It reduces the risk that an approved-looking
change contains a compromised or accidental component.

## Supply-chain boundaries

```text
source
  -> dependency acquisition
  -> build and test
  -> artifact repository
  -> approval and signature
  -> runtime deployment
  -> operation and retirement
```

Each boundary can introduce an independent security problem. A secure source repository does
not protect a compromised build runner, and a signed artifact does not prove safe application
behavior.

## Source authority

Protect:

* branch and tag modification;
* merge approval and bypass paths;
* repository administrative roles;
* signing and release identities;
* sensitive workflow variables;
* pull-request and deployment access;
* history and audit retention.

Use review, protected branches and traceable identity. An emergency bypass should expire and be
reviewed after use.

## Dependencies

Dependency security is broader than vulnerability scanning.

Consider:

* package origin and ownership;
* maintainer and namespace stability;
* package integrity and signature;
* transitive dependencies;
* lifecycle, support and known abandoned versions;
* license and data-handling implications;
* whether the dependency executes build code;
* whether it is included in a trusted or untrusted execution context.

Pinning reduces accidental version change, but a pinned compromised package remains vulnerable.
Both advisory scanning and trusted source policy are needed.

## Build integrity

A build should be reproducible enough to explain exactly what is in the output. Useful evidence
includes:

* source commit;
* build identity and runner;
* dependency versions;
* build parameters and environment;
* build log;
* SBOM;
* vulnerability result;
* artifact digest;
* signature or attestation;
* approval and promotion identity.

The build runner should be isolated from unrelated pipelines and secrets. Persistent runners
can retain credentials or manipulated build tools between jobs.

## Artifact repositories

Repository policy should prevent:

* arbitrary user upload;
* mutable production tags;
* public or unintended distribution;
* unsigned promotion;
* dependency confusion;
* unauthorized access to cached credentials;
* deletion of evidence needed for rollback or investigation.

Production promotion should add a decision that the artifact is approved. Deleting older
versions may improve storage cost but remove forensic and rollback options.

## Provenance

Provenance records who or what built an artifact, from which source and inputs. It is useful for
answering:

* did the approved source produce this artifact?
* did the artifact pass the declared checks?
* was the build identity expected?
* did a deployment use the reviewed artifact?
* can the artifact be rebuilt or verified?

Provenance does not prove that source code is correct or that an image contains no vulnerability.
It proves an attested relationship between stated inputs and a produced output.

## Signatures

A signature proves that an identity or key signed an artifact at a point in time. It does not
prove:

* that the signer reviewed the source;
* that dependencies are safe;
* that the certificate remains valid;
* that the runtime version matches the signed image;
* that the artifact was not malicious before signing.

Define:

* who owns the signing identity;
* where the key is generated and stored;
* when the signature is verified;
* whether signing failure blocks deployment;
* how a key or artifact is revoked;
* how trust anchors are rotated.

## Common supply-chain mistakes

* rebuilding in production after tests pass in another environment;
* using latest or floating package and image tags;
* granting package publishing rights to ordinary developers;
* accepting a signed artifact from an identity with too broad scope;
* scanning only the application and ignoring build tools or base images;
* using one registry credential for build and pull operations;
* storing secrets in an artifact, SBOM or build log;
* approving a dependency by file hash but not by source or license;
* deleting evidence for old versions immediately after a release;
* assuming a scanner absence means no exploitable dependency.

## Progressive control model

| Stage | Control | Additional evidence |
|---|---|---|
| Awareness | Inventory and advisory feeds | Package and asset ownership |
| Preventive | Pinned sources and prohibited packages | Policy and denial results |
| Build assurance | Isolated runner, SBOM and reproducible build | Build identity and artifact digest |
| Artifact trust | Signing and immutable repository | Signature and promotion record |
| Runtime | Admission, allowlist and drift detection | Deployed digest and runtime policy |
| Response | Revocation and replacement process | Affected versions and containment status |

Not every project needs hardware-backed signing or reproducible builds. The control depth should
match the impact of tampering and the feasibility of a compromised update.

## Recovery

A supply-chain incident should support:

* component and version inventory;
* source and build timeline;
* affected artifact and deployment list;
* revoked credentials or signing trust;
* replacement build and promotion;
* independent validation;
* rollback or forward-fix decision;
* customer or regulator notification if required.
