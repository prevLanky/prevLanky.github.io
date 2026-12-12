# OS Image Builder

An OS image builder creates repeatable, verifiable boot images for virtual machines or
bare-metal servers. Images may be installed to disk or booted over the network with iPXE.

The intended pipeline is:

**build -> boot -> test -> certify -> publish -> verify**

A successful build should create more than a disk image. It should produce an SBOM,
vulnerability and provenance evidence, the exact tool and package versions used, test results
and a verifiable signature or attestation.

## Layer model

Using too many image layers creates hard-to-reconcile configuration. A practical model has:

| Layer | Responsibility | Example |
|---|---|---|
| Golden image | Baseline packages, kernel, firmware policy and hardening | Organization baseline |
| Role image | Role-specific packages and configuration | Database, web server or infrastructure |
| Instance configuration | Credentials, names and environment-specific values | Hostname, DNS, network zone or SSH policy |

The instance layer must remain separate from role and golden-image state. Secrets should be
delivered through bootstrap identity or a secrets service rather than baked into the image.

## Required pipeline evidence

* source commit and immutable build identifier;
* package and repository provenance;
* base-image identity and content digest;
* SBOM with package and language components;
* vulnerability scan result and exception record;
* boot, network, storage and service tests;
* configuration drift checks;
* signature or attestation for an accepted image;
* publication destination and revocation procedure.

## Candidate tools

| Tool | Typical strength | Evaluation focus |
|---|---|---|
| Mkosi | Reproducible Linux image composition | OS support, trust model, maintenance and extensibility |
| Packer | Automated multi-platform image creation | Idempotency, source validation, integration and artifact promotion |
| Nix | Reproducible system descriptions and derivations | Skill, debugging, package ecosystem and operational compatibility |
| Ansible | Instance and configuration automation | Drift control, secrets, retries and post-build validation |

Select tools based on maintainability and evidence, not the number of supported formats. The
review should compare auditability, reliability, community support, platform coverage,
configuration granularity and the cost of recovering from a broken build.

## Boot and verification architecture

```{graphviz}
:caption: OS image build, certification and enrollment
:align: center

digraph os_image {
    rankdir=LR
    fontname="Helvetica"

    node [shape=box style="rounded,filled" fontname="Helvetica"]
    edge [fontname="Helvetica"]

    source [label="Controlled source\nRepositories and base images", fillcolor="#CCE5FF"]
    build [label="Immutable build\nGolden, role and instance inputs", fillcolor="#D7BDE2"]
    evidence [label="SBOM, scan and test evidence", fillcolor="#F9E79F"]
    sign [label="Certificate or attestation\nAccepted image identity", fillcolor="#D9F2D9"]
    publish [label="Approved image store", fillcolor="#FAD7A0"]
    boot [label="VM or bare-metal boot\nDisk or iPXE", fillcolor="#FCE4EC"]
    verify [label="Runtime attestation\nEnrollment and security baseline", fillcolor="#F2F2F2"]

    source -> build
    build -> evidence
    evidence -> sign [label="certified"]
    sign -> publish
    publish -> boot
    boot -> verify
    verify -> publish [label="rebuild or revoke if invalid"]
}
```

An image that boots once in CI is not necessarily production-ready. Environments should test
firmware modes, network dependencies, disk encryption, first-boot identity, restart behavior,
remote management and the revocation path for a released artifact.

## Security objectives

An image pipeline should make three properties explicit:

* **Reproducibility:** the same approved inputs produce the same or provably equivalent artifact.
* **Provenance:** the artifact can be traced to a commit, base image, package sources and build service.
* **Authorization:** only an approved build and publication process can place an image in a
  production repository.

Reproducible builds reduce ambiguity, while signatures and attestations provide release identity.
Neither property alone proves that the source or package is safe.

## Supply-chain design

Pin and verify:

* source repository and immutable commit;
* base image or repository digest;
* package feeds and package metadata;
* build tool and compiler versions;
* kernel, firmware, initramfs and bootloader inputs;
* signing key and key-rotation identity;
* publication credentials and target repository.

Build in isolated, ephemeral environments and deny the builder access to production secrets,
production-management networks and reusable deployment credentials. The build service may need
signing authority, but signing should be separated from a general-purpose developer or package
upload role. Private signing keys should not be copied into builders or images.

## Alternatives and tradeoffs

| Approach | Strength | Limitation | Review focus |
|---|---|---|---|
| Declarative immutable image | Strong repeatability and rollback | Slower patch cycle and larger artifacts | Input pinning, rebuild rate and image size |
| Mutable configuration management | Fast changes and familiar operations | Drift and weak historical reconstruction | Convergence, privilege and audit evidence |
| Vendor appliance image | Fast start and support | Limited transparency and update control | Provenance, patch cadence and escape hatch |
| Reproducible OS description | Compact source of truth | Ecosystem and operator skill requirements | Rebuild verification and storage |
| DIY disk image scripts | Maximum control | Hidden dependencies and maintenance burden | Deterministic inputs and independent review |

Treat build-time configuration and runtime configuration differently. Runtime secrets and
infrastructure-specific values should be injected through a verified mechanism; baking them into
published artifacts invalidates both confidentiality and image reuse.

## Threat-model decisions

* **Source compromise:** use reviewed commits and protected branches, and retain independent
  provenance.
* **Dependency substitution:** resolve immutable digests or package hashes and isolate package feeds.
* **Builder compromise:** discard the environment after the build and separate publishing credentials.
* **Signing misuse:** require an authorized release identity and monitor signing events.
* **Artifact substitution:** require digest verification and authorization at deployment.
* **Rollback attack:** publish version or anti-rollback evidence when the platform can enforce it.
* **Installer or boot compromise:** verify bootloader, firmware and init configuration where
  hardware support exists.
* **Debug or secret residue:** scan for shell history, credentials, keys, caches and default passwords.

## Failure modes and recovery

| Failure | Safe behavior | Recovery |
|---|---|---|
| Build input unavailable | Fail the build and keep the last accepted image | Restore approved source or feed |
| Vulnerability scan fails or times out | Do not promote automatically | Triage, patch and rerun or record an expiring exception |
| Signature or attestation unavailable | Publish only to a non-production quarantined repository | Re-establish trust and publish by approved release |
| Runtime boot or security test fails | Block activation and revoke release | Rebuild or roll back to the last accepted image |
| Builder is compromised | Stop sign and publish operations | Rebuild in a clean environment and rotate affected credentials |
| Released image has critical defect | Disable or revoke the artifact where supported | Migrate devices to a patched image and audit exceptions |

A rollback is safe only if firmware, disk state and management credentials remain compatible. If the
last image is also a dependency or contains the defective component, treat rollback as a controlled
recovery test rather than an assumed capability.

## Verification evidence

For a release candidate, retain:

* source commit and build ID;
* package and SBOM identities;
* signed or attested base and output digests;
* scan reports and exceptions;
* boot and application test results;
* configuration baseline and drift result;
* publisher identity and publication time;
* deployment and revocation status.

NIST guidance on software supply-chain security and SLSA-style provenance can inform the evidence
model, but a local policy must define which guarantees are required for each image tier:
[NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final),
[SLSA](https://slsa.dev/) and [CISA SBOM guidance](https://www.cisa.gov/sbom).
