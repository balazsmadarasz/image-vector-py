# PostgreSQL indítás

docker compose up -d

# Függőségek telepítése

pip install -r requirements.txt

# Képek indexelése

python src/index_images.py

# Keresés

python src/search.py

| System                               | Deployment / License | Index / Metrics                  | Filtering (metadata)  | Schema Model                 | Image Handling                            | Max Dim (practical) | Scaling / HA                 | GPU Accel                         | SDKs                | Typical Latency (top-k) | Strengths                           | Weaknesses                          | When to Choose                        |
| ------------------------------------ | -------------------- | -------------------------------- | --------------------- | ---------------------------- | ----------------------------------------- | ------------------- | ---------------------------- | --------------------------------- | ------------------- | ----------------------- | ----------------------------------- | ----------------------------------- | ------------------------------------- |
| **Qdrant**                           | OSS + Cloud          | HNSW; cosine/L2/dot              | Yes (filter tree)     | Collection + payload (JSON)  | **Object store + URL** (recommended)      | 32k+                | Shard/replica                | Experimental (onnx/cuda pipeline) | Py, TS/JS, Go, Rust | ms–tens ms              | Fast HNSW, clean API, strong filter | No SQL, cluster mgmt learning curve | SMB–large; quick adoption             |
| **Weaviate**                         | OSS + Cloud          | HNSW; cosine/L2/dot              | Yes (where/filter)    | Schema-based classes + props | **Object store + URL**, image2vec modules | 16k–32k+            | Sharding/replicas            | Yes (in some built-in modules)    | Py, TS/JS, Go, Java | ms–tens ms              | Modular, multimodal plugins         | Schema definition learning curve    | When you want “data+AI modules”       |
| **Milvus**                           | OSS + Cloud (Zilliz) | IVF, HNSW, DiskANN; cosine/L2/IP | Yes (scalar filter)   | Collection + fields          | **Object store + URL**                    | 32k–64k+            | Large cluster, billion-scale | Yes (FAISS/Raft/IVF GPU)          | Py, JS, Go, Java    | ms–tens ms              | Scale, index variety, GPU           | Complex ops                         | Large scale, massive datasets         |
| **Pinecone**                         | Cloud (closed)       | Proprietary ANN; cosine/L2/dot   | Yes                   | Namespace + metadata         | **Object store + URL**                    | 20k–?               | Fully managed                | N/A                               | Py, TS/JS, Go, Java | low ms–tens ms          | No-ops, stable                      | Cost, vendor lock-in                | Need fast managed service             |
| **pgvector (Postgres)**              | OSS ext              | IVF/HNSW/Flat; cosine/L2/IP      | Postgres WHERE        | Tables/JSONB                 | **BLOB possible**, but URL recommended    | 16k–?               | HA via Postgres              | No (CPU)                          | Any PG client       | tens–100+ ms            | SQL, easy integration               | Slower at large scale               | Small–medium projects, SQL needed     |
| **Redis (Vector)**                   | OSS + Cloud          | HNSW/Flat; cosine/L2/IP          | Basic (hash)          | Keyspace + Hash              | **URL + meta**                            | 4k–32k+             | Redis cluster                | Not typical                       | Wide                | ms–tens ms              | Simple, low-latency                 | Persistence/cluster knowledge       | Small–medium, low-latency use         |
| **OpenSearch / Elasticsearch (kNN)** | OSS + Cloud          | HNSW; cosine/L2/IP               | Strong (Lucene query) | Index + mapping              | **URL + meta**                            | 16k–?               | Horizontal scaling           | No (CPU)                          | Wide                | tens–100+ ms            | Text+vector together                | ANN less advanced                   | When text+filtering + vector combined |
| **Vespa**                            | OSS + Cloud          | HNSW + ranking                   | Very strong (YQL)     | Schema + ranking             | **URL + meta**                            | 32k+                | Great HA/scale               | Optional                          | Java, HTTP          | ms–tens ms              | Custom ranking pipelines            | Learning curve                      | Need sophisticated ranking            |
| **Chroma**                           | OSS                  | HNSW/Flat (local)                | Basic meta filter     | Document + meta              | **URL + meta**                            | 4k–16k              | No clustering                | No                                | Py, JS              | ms–tens ms (local)      | Great for dev/prototyping           | Not production-scale                | PoC, local testing                    |
| **FAISS (lib)**                      | OSS                  | IVF, HNSW, PQ, OPQ               | Client-side           | No DB, you build             | **You decide**                            | 100k+               | N/A                          | Strong GPU support                | Py, C++             | μs–ms                   | Ultra fast low-level                | You build the infra                 | If building your own system           |
