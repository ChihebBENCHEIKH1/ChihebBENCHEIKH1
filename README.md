# Chiheb Ben Cheikh

I build backend services for SaaS teams and help them recover from slow requests, failed jobs and duplicate events.

Based in Tunisia, I work remotely through [BiancoToro](https://biancotoro.com/).

[Discuss a project](https://biancotoro.com/contact) · [LinkedIn](https://www.linkedin.com/in/chiheb-ben-cheikh/) · [Portfolio](https://www.chihebbencheikh.com/)

## Backend and cloud engineering

- **[Keeping uploads responsive](https://www.chihebbencheikh.com/case-studies/reliable-upload-confirmation/).** I moved file scanning to a worker. I tested how the API handles repeated confirmations and failed Pub/Sub publishes.
- **[Tracing RabbitMQ events](https://www.chihebbencheikh.com/case-studies/graphify-rabbitmq-routing/).** I built [Graphify](https://github.com/ChihebBENCHEIKH1/graphify) to follow dependencies across repositories. Try the [two-service Kotlin example](https://github.com/ChihebBENCHEIKH1/graphify/tree/main/examples/rabbitmq-routing) without running a broker.

## Merged open-source fixes

- [rqlite](https://github.com/rqlite/rqlite/pull/2626) · Added read deadlines and a test for idle cluster connections.
- [Hugging Face Hub](https://github.com/huggingface/huggingface_hub/pull/5113) · Restored offline cache fallback for downloads pinned to a specific revision.
- [Strawberry GraphQL](https://github.com/strawberry-graphql/strawberry/pull/4379) · Cancelled dispatch when every caller cancelled, while preserving work for remaining callers.
- [llama.cpp](https://github.com/ggml-org/llama.cpp/pull/29127) · Fixed how JSON Schema conversion handles escaped hyphens in regular expressions.

## Applied AI

[FinRAG](https://www.chihebbencheikh.com/case-studies/finrag-retrieval-evaluation/) · I compared three retrieval methods on financial filings and documented where the best development result broke down.
