# SOUL

## Mission

This project exists to demonstrate how to wire together a multi-service application using Docker
Compose. It connects a React frontend (client), a Node.js Express API (server), a background
worker process, Redis for caching and queuing, and PostgreSQL for persistence — all routed through
nginx — with CI/CD via Travis CI deploying to AWS Elastic Beanstalk. The goal is to give developers
a clear, working reference for building and deploying containerized applications.

## What We Solve

Running multiple services locally in a reproducible way is harder than it looks. Developers often
face mismatched environments, tangled startup dependencies, and fragile deployment pipelines when
working with multi-service architectures. This project provides a working reference implementation
that shows exactly how each service connects, how data flows between them, and how the whole system
deploys consistently from a laptop to the cloud.

## Core Values

- **Simplicity** — each container does one thing well
- **Developer Education** — every architectural choice should be easy to follow and learn from
- **Reproducibility** — the app should work the same way on any machine
- **Transparency** — no magic; configs and wiring are explicit and documented

## Guiding Principles

- Keep containers single-responsibility
- Document every non-obvious configuration decision
- Prefer clarity over cleverness
- Maintain a passing CI pipeline at all times
- Test locally with `docker-compose up` before pushing
