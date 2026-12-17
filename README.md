# Chiheb Ben Cheikh

I build backend services, cloud infrastructure, and developer tools for SaaS teams.

Based in Tunisia, I work remotely through [BiancoToro](https://biancotoro.com/).

[Discuss a project](https://biancotoro.com/contact) · [LinkedIn](https://www.linkedin.com/in/chiheb-ben-cheikh/) · [Portfolio](https://www.chihebbencheikh.com/)

## Projects you can run

- **Graphify CLI.** Follow a RabbitMQ routing key from its Kotlin publisher to its consumer. The two-service demo reports source locations and works without a broker. [Source and quickstart](https://github.com/ChihebBENCHEIKH1/graphify#trace-a-rabbitmq-event-in-two-example-services) · [Demo](https://www.chihebbencheikh.com/case-studies/graphify-rabbitmq-routing/)
- **FinRAG.** Compare BM25, dense, and hybrid retrieval on SEC filings. Run a cited hit and a failed table lookup locally without an API key. [Walkthrough](https://github.com/ChihebBENCHEIKH1/Finrag#run-a-bm25-hit-and-miss) · [Evaluation](https://www.chihebbencheikh.com/case-studies/finrag-retrieval-evaluation/)
- **FastAPI on GKE.** Read the Terraform reference and run a local Kubernetes failure and rollback. The lab verifies that one replica stays available and the rollback restores `/health`. [Rollback lab](https://github.com/ChihebBENCHEIKH1/DevSecOps-boilerplate#reproduce-a-rollout-failure-and-rollback)

## Backend reliability

I moved file scanning out of the upload request and into a background worker. The case study covers repeat confirmations, the transactional outbox, and failed Google Cloud Pub/Sub publishes. [Upload confirmation case study](https://www.chihebbencheikh.com/case-studies/reliable-upload-confirmation/)

## Merged open-source fixes

- [rqlite](https://github.com/rqlite/rqlite/pull/2626) · Added read deadlines and a test for idle cluster connections.
- [Hugging Face Hub](https://github.com/huggingface/huggingface_hub/pull/5113) · Restored offline cache fallback for downloads pinned to a specific revision.
- [Strawberry GraphQL](https://github.com/strawberry-graphql/strawberry/pull/4379) · Cancelled dispatch when every caller cancelled, while preserving work for remaining callers.
- [llama.cpp](https://github.com/ggml-org/llama.cpp/pull/29127) · Fixed how JSON Schema conversion handles escaped hyphens in regular expressions.
