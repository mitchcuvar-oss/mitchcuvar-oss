# Hardening a containerized Python service

I used a local Git pre-commit hook to catch unsafe Dockerfile changes before they entered the commit history. The [starter service and checks](https://github.com/rita-mitra/is-3033-lab06-container) came from UTSA. My work covered the Dockerfile changes, hook setup, scanner interpretation and runtime tests.

**Stack:** Docker, Python, Git, Hadolint, Trivy and Docker Bench for Security on Ubuntu.

```mermaid
flowchart TD
    A[Staged Dockerfile] --> B[Git pre-commit hook]
    B --> C[Hadolint and Trivy]
    C -->|Failed rules| D[Block commit]
    D --> A
    C -->|Checks pass| E[Allow commit]
    E --> F[Build and test the service]
```

## What changed

| Check | Starter | After changes |
| --- | --- | --- |
| Base image | python:latest | python:3.12-slim |
| Listed image size | 1.63 GB | 177 MB |
| Effective user | root, UID 0 | app, UID 10001 |
| Sample AWS values stored in ENV | 2 | 0 |
| Fast Dockerfile checks | Commit blocked | Passed |

Trivy reported four configuration findings. DS-0001 covered the floating tag, DS-0002 flagged the root default and DS-0031 flagged each example credential. Hadolint also reported DL3007. The slimmer base cut the listed image size by about 89%. The release tag can still move between patch versions.

## Recheck a build

The commands below assume Docker on Linux and a local copy of the linked starter service's `app.py` in this folder. The [example Dockerfile](Dockerfile) reconstructs the changes for review. It excludes the original sample credentials and starter code.

```sh
hadolint Dockerfile
trivy config Dockerfile
docker build -t status-review .
docker run --rm -d --name status-review-test -p 127.0.0.1:8080:8080 \
  --read-only --cap-drop ALL --memory 128m --pids-limit 50 \
  --security-opt no-new-privileges status-review
curl -fsS http://127.0.0.1:8080/
docker exec status-review-test id -u
docker exec status-review-test grep CapEff /proc/1/status
docker exec status-review-test touch /app/write-check
docker stop status-review-test
```

The service should respond, the UID should be 10001 and the capability mask should be zero. The write should fail on the read-only filesystem. The commands use a dedicated test name. Scanner results and image sizes can change with newer builds.

## What still needed review

The final image scan reported zero critical vulnerabilities and one high. Docker Bench separately produced 24 warnings across 86 host checks. I flagged content trust and health checks for follow-up. A passing Dockerfile check only answers part of the deployment question.
