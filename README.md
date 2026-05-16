# studyscroll

An AI-powered short-form learning feed. Type or photograph a topic, get a swipeable deck of learning cards with AI-generated visuals and voiceover. Take a quiz to test retention. Drill deeper into subtopics.

**Status:** Active development. Backend-focused learning project.

## Stack
- **Backend:** Python 3.13, FastAPI, SQLAlchemy 2.0, PostgreSQL
- **AI:** AWS Bedrock (Claude, Nova Canvas), AWS Polly
- **Infra:** Docker, AWS (Lightsail, S3, CloudFront, IAM)
- **Frontend:** React + Vite PWA (Phase 5)

## Project phases
- [x] Phase 0: Design & local setup
- [ ] Phase 1: FastAPI + SQLite + CRUD
- [ ] Phase 2: Postgres + migrations
- [ ] Phase 3: Auth + Bedrock integration
- [ ] Phase 4: Image + voiceover pipeline
- [ ] Phase 5: Frontend (PWA)
- [ ] Phase 6: AWS deployment
- [ ] Phase 7: v2 — AI video exploration

## Docs
- [Data Model](docs/data-model.md)
- [Architecture Decisions](docs/decisions.md)
- [API Contract](docs/api-contract.md)
