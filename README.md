# Chiheb Ben Cheikh

I'm a backend and cloud engineer. I build services that keep working when a message arrives twice, a worker crashes or a connection drops. I also build the AI and mobile features that depend on them.

I currently work on ControlResell, a SaaS product for second-hand resellers. I founded [BiancoToro](https://biancotoro.com/), where I take on Shopify and WordPress projects.

[Portfolio](https://www.chihebbencheikh.com/) · [LinkedIn](https://www.linkedin.com/in/chiheb-ben-cheikh/) · [Contact](https://biancotoro.com/contact)

## Skimmer Fleet

[![A 3D model of a floating trash collector with solar panels, next to a web page that shows 101 of them on a lake](skimmer-fleet.jpg)](https://github.com/ChihebBENCHEIKH1/skimmer-fleet)

[Skimmer Fleet](https://github.com/ChihebBENCHEIKH1/skimmer-fleet) is a solar-powered machine that collects floating trash, and the server that watches over a thousand of them. It is a concept: the code runs and is tested, but the machines are simulated and none has been built.

- **Backend.** A Kotlin and Spring Boot server saves 2,057 messages a second from 1,000 simulated machines on one laptop. It loses none when the part that saves them crashes. The queue and the storage are in memory. [Measurements](https://github.com/ChihebBENCHEIKH1/skimmer-fleet/blob/main/BACKEND.md#measured)
- **Design.** Pumping all day would need a 249 W solar panel. A camera and a small neural network in C start the pump only when there is trash, so 36 W is enough. [Design](https://github.com/ChihebBENCHEIKH1/skimmer-fleet/blob/main/DESIGN.md)
- **A bug worth reading.** Two workers could save one machine's messages in the wrong order. No message was missing, so every count looked right, but a crash hid 27 of 100 alerts on average. [Cause and fix](https://github.com/ChihebBENCHEIKH1/skimmer-fleet/blob/main/BACKEND.md#tests)

## More work

- **Applied AI.** FinRAG answers questions about SEC filings and cites its sources. I set the targets before building it. Keyword search beat vector search, and the missed targets are published next to the ones it met. [Try it](https://github.com/ChihebBENCHEIKH1/Finrag#run-a-bm25-hit-and-miss) · [Evaluation](https://www.chihebbencheikh.com/case-studies/finrag-retrieval-evaluation/)
- **AI automation.** At BiancoToro, we tested whether a model could sort project enquiries and checked it against our own rules. [Results](https://biancotoro.com/insights/first-ai-workflow)
- **Cloud.** A Terraform reference for Google Kubernetes Engine, with a local lab that breaks a release, keeps one copy running and checks the rollback. [Rollback lab](https://github.com/ChihebBENCHEIKH1/DevSecOps-boilerplate#reproduce-a-rollout-failure-and-rollback)
- **Developer tools.** Graphify follows a RabbitMQ message from the Kotlin code that sends it to the code that receives it, across repositories. [Source](https://github.com/ChihebBENCHEIKH1/graphify) · [Demo](https://www.chihebbencheikh.com/case-studies/graphify-rabbitmq-routing/)
- **Mobile.** I worked on an Android app at Offmon. For a mobile upload flow, I moved slow file scans to a background worker, using a transactional outbox and Google Cloud Pub/Sub. [Case study](https://www.chihebbencheikh.com/case-studies/reliable-upload-confirmation/)
- **Shopify and WordPress.** I built HALDEN, a demo Shopify store on Dawn with custom Liquid sections. I also build and improve WordPress sites. [Discuss a project](https://biancotoro.com/contact)

## Merged open-source fixes

[Nine pull requests in eight projects](https://github.com/search?q=author%3AChihebBENCHEIKH1+-user%3AChihebBENCHEIKH1+is%3Apr+is%3Amerged&type=pullrequests). Four of them:

- [Hugging Face Hub](https://github.com/huggingface/huggingface_hub/pull/5113) (Python): downloads pinned to a revision work offline from the cache again.
- [llama.cpp](https://github.com/ggml-org/llama.cpp/pull/29127) (C++): JSON Schema patterns with an escaped hyphen are converted correctly.
- [rqlite](https://github.com/rqlite/rqlite/pull/2626) (Go): idle connections between cluster nodes now have a read deadline.
- [Strawberry GraphQL](https://github.com/strawberry-graphql/strawberry/pull/4379) (Python): a batch is cancelled once every caller has cancelled, and kept while one still waits.
