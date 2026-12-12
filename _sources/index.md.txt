# mygithubpages documentation

Welcome to a technical knowledge wiki covering cybersecurity, software engineering,
architecture and Microsoft cloud security. The site is intended to be more than a product
summary or a collection of commands: it explains why designs are chosen, how security
boundaries behave and what evidence is required before a claim is accepted.

## About me
I'm someone who enjoys learning by going beyond the topics I work with professionally.

This site is a personal knowledge base where I document things I research, experiment with, and try to understand in depth.

## How I use this site

When I study a topic, I usually start with the fundamentals and gradually go deeper. I break larger subjects into smaller concepts and investigate individual technologies, terms, architectures, security considerations, and real-world scenarios.

I use AI as a research and writing assistant during this process. It helps me explore ideas, identify areas I need to investigate further, challenge my understanding, and organize information.

The content published here is not intended to be presented as purely human-written material. AI is part of my workflow, but the purpose of this site is to document my own learning and understanding.

Before information is added here, i review, combine, and work through the material myself. I use the site as a structured reference that I can return to, improve over time, and use as context for future learning.

## How to interpret the material

The wiki separates several kinds of knowledge:

* **Reference knowledge** describes established concepts and vendor behavior.
* **Architecture guidance** explains options and tradeoffs for a reusable design.
* **Proposed or exploratory design** records a considered direction that still requires validation.
* **Implementation evidence** shows what exists in source, configuration or test results.
* **Operational evidence** shows that a deployed system behaved as intended.

These categories should not be confused. A diagram is not an implementation, a passing unit test
does not prove a full native or cloud deployment, and a clean security scanner does not prove
that every resource or attack path is covered.

## What makes a useful page

The deeper sections use a consistent review pattern:

* state the protected objective or engineering problem;
* explain why the problem exists;
* identify alternatives and tradeoffs;
* describe pros, cons and common implementation mistakes;
* define security and operational boundaries;
* provide best practices and anti-patterns;
* distinguish design-time, implementation and runtime evidence;
* identify failure modes and recovery behavior;
* include authoritative references for technology-specific claims.

## What you'll find here

The documentation covers topics that I find interesting and want to understand beyond a surface level.

Depending on the subject, this can include:
- Technical concepts and architectures
- Cybersecurity and security engineering
- Vulnerability and CVE analysis
- System design and security considerations
- Notes from hands-on experiments and labs
- Lessons learned

Some pages are introductory, while others go much deeper. The goal is not to create a perfect reference library, but to show how I learn, investigate, structure information, and build technical understanding.

## Why I publish it
I find that documenting something forces me to understand it properly rather than simply recognizing the terminology.

```{toctree}
:maxdepth: 10
:caption: Table of Contents

cybersecurity/cybersecurity
programming/programming
projects/projects
```