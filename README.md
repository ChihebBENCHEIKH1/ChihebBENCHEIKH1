# Chiheb Ben Cheikh

I build applied AI workflows, backend services, and cloud infrastructure.
My work also covers Android mobile apps, Shopify storefronts, and WordPress projects through [BiancoToro](https://biancotoro.com/).

Based in Tunisia, I work remotely.

[Discuss a project](https://biancotoro.com/contact) · [LinkedIn](https://www.linkedin.com/in/chiheb-ben-cheikh/) · [Portfolio](https://www.chihebbencheikh.com/)

## Applied AI

- **FinRAG.** I evaluated retrieval-augmented generation (RAG) on SEC filings. Run a cited hit and a failed table lookup locally without an API key. [Walkthrough](https://github.com/ChihebBENCHEIKH1/Finrag#run-a-bm25-hit-and-miss) · [Evaluation](https://www.chihebbencheikh.com/case-studies/finrag-retrieval-evaluation/)
- **AI automation.** At BiancoToro, we tested whether a model could route project enquiries and checked its decisions against our inbox rules. [Inputs, outputs, and results](https://biancotoro.com/insights/first-ai-workflow)

## Cloud engineering

- **FastAPI on Google Cloud.** I built a Terraform reference for Google Kubernetes Engine. The local lab breaks a readiness probe, keeps one replica available, and verifies recovery after rollback. [Rollback lab](https://github.com/ChihebBENCHEIKH1/DevSecOps-boilerplate#reproduce-a-rollout-failure-and-rollback) · [Passing GitHub Actions run](https://github.com/ChihebBENCHEIKH1/DevSecOps-boilerplate/actions/runs/50054661182)
- **Graphify CLI.** Follow a RabbitMQ routing key from its Kotlin publisher to its consumer. The two-service demo reports source locations and works without a broker. [Source and quickstart](https://github.com/ChihebBENCHEIKH1/graphify#trace-a-rabbitmq-event-in-two-example-services) · [Demo](https://www.chihebbencheikh.com/case-studies/graphify-rabbitmq-routing/)

## Mobile development

- **Mobile and Android.** I worked on an Android app at Offmon. In a separate mobile upload flow, I moved file scans to a worker using a transactional outbox. [Android experience](https://www.chihebbencheikh.com/#About) · [Upload case study](https://www.chihebbencheikh.com/case-studies/reliable-upload-confirmation/)

## Shopify and WordPress

- **Shopify.** I take on freelance Shopify development. I built HALDEN, a demo storefront on Dawn with custom Liquid sections and product metafields. [Shopify experience](https://www.chihebbencheikh.com/#About)
- **WordPress.** I’m available for WordPress website builds and improvements through BiancoToro. [Discuss a WordPress project](https://biancotoro.com/contact)

## Merged open-source fixes

- [rqlite](https://github.com/rqlite/rqlite/pull/2626) · Added read deadlines and a test for idle cluster connections.
- [Hugging Face Hub](https://github.com/huggingface/huggingface_hub/pull/5113) · Restored offline cache fallback for downloads pinned to a specific revision.
- [Strawberry GraphQL](https://github.com/strawberry-graphql/strawberry/pull/4379) · Cancelled dispatch when every caller cancelled, while preserving work for remaining callers.
- [llama.cpp](https://github.com/ggml-org/llama.cpp/pull/29127) · Fixed how JSON Schema conversion handles escaped hyphens in regular expressions.
