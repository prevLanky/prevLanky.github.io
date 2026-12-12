Cybersecurity
==================

This section is a practical security reference covering platform-specific services and
security engineering approaches. It separates two complementary perspectives:

* **Platforms** documents Microsoft and other technologies, including their control plane,
  data plane, security capabilities and operational limitations.
* **Security engineering** describes reusable architectures and processes that remain useful
  when implementation technology changes.

The material emphasizes threat boundaries, identity, data protection, detection and response,
recoverability and evidence. Product features are capabilities, not guarantees: configuration,
licensing, workload exposure and operational ownership determine whether those capabilities
actually reduce risk.

For unfamiliar subjects, start with the architecture or threat model before selecting a
product. For security incidents or implementation decisions, record the protected asset,
attacker objective, trust boundary, control owner and expected evidence.

## Cross-cutting reference

The following pages introduce concepts used throughout both the platform and security-engineering
sections:

* [Threat modelling](threat-modeling) - identify abuse paths before selecting controls.
* [Risk and assurance](risk-and-assurance) - separate likelihood, impact, uncertainty and evidence.
* [Security glossary](glossary) - define terms consistently across architecture and operations.

## Cross-cutting engineering guidance

The following chapters contain patterns that should be considered across Microsoft, cloud,
application and infrastructure designs:

* [Architecture and trust boundaries](architecture-and-trust-boundaries) - model authority,
  exposure and failure between components.
* [Data protection and privacy](data-protection-and-privacy) - classify data and connect
  collection, encryption, retention and deletion.
* [Secure deployment and change control](secure-deployment-and-change-control) - build, approve,
  promote and recover software and infrastructure changes.
* [Supply-chain security](supply-chain-security) - reason about source, build, artifact,
  dependency and deployment trust.
* [Logging, detection and incident response](logging-detection-and-incident-response) -
  establish useful evidence and coordinated response.

```{toctree}
:maxdepth: 10
:caption: Table of Contents

platforms/platforms
security-engineering/security-engineering
threat-modeling
risk-and-assurance
glossary
architecture-and-trust-boundaries
data-protection-and-privacy
secure-deployment-and-change-control
supply-chain-security
logging-detection-and-incident-response
```