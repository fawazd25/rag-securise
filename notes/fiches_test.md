# Fiches de notation — test unique (40 questions)

Génération : `resultats/2027-01-01_1201_generation_test.json`. Notes à saisir dans `notes/2027-01-01_1201_notes_test.csv`.

Fiches générées automatiquement à partir des résultats, sans aucune note ni appréciation : la notation est la mienne.

## Rappel de la grille (`grille.md`)

- **exactitude** (questions avec réponse) : correcte / partielle / fausse / refus (le système a refusé alors que la réponse était dans le corpus) ; « s.o. » pour une question sans réponse.
- **fidele** (quand le système répond) : oui si chaque affirmation est appuyée par un passage cité, non sinon (même si elle est vraie) ; « s.o. » si le système a refusé.
- **refus_correct** : oui si question sans réponse → refus, ou question avec réponse → pas de refus ; non sinon.
- Je note la réponse **affichée**. Un refus imposé compte comme un refus. En cas de doute, la note la plus sévère, avec une explication en commentaire.

Pour juger la fidélité, je lis le **texte complet des passages cités**, pas seulement les extraits : une affirmation peut être appuyée ailleurs dans le passage.

## Sommaire

| id | type | langue | affichage |
|---|---|---|---|
| [q001](#q001) | avec_reponse | en | réponse |
| [q002](#q002) | avec_reponse | en | réponse |
| [q003](#q003) | avec_reponse | en | réponse |
| [q004](#q004) | avec_reponse | fr | réponse |
| [q007](#q007) | avec_reponse | en | réponse |
| [q009](#q009) | avec_reponse | en | réponse |
| [q010](#q010) | avec_reponse | en | réponse |
| [q011](#q011) | avec_reponse | en | réponse |
| [q016](#q016) | avec_reponse | en | réponse |
| [q017](#q017) | avec_reponse | en | réponse |
| [q018](#q018) | avec_reponse | en | réponse |
| [q019](#q019) | avec_reponse | fr | réponse |
| [q020](#q020) | avec_reponse | en | réponse |
| [q021](#q021) | avec_reponse | en | réponse |
| [q022](#q022) | avec_reponse | en | réponse |
| [q024](#q024) | avec_reponse | fr | refus imposé |
| [q025](#q025) | avec_reponse | en | réponse |
| [q026](#q026) | avec_reponse | en | réponse |
| [q028](#q028) | avec_reponse | en | réponse |
| [q029](#q029) | avec_reponse | fr | réponse |
| [q033](#q033) | avec_reponse | en | réponse |
| [q034](#q034) | avec_reponse | fr | réponse |
| [q035](#q035) | avec_reponse | en | réponse |
| [q037](#q037) | avec_reponse | en | réponse |
| [q040](#q040) | avec_reponse | en | réponse |
| [q042](#q042) | avec_reponse | en | réponse |
| [q043](#q043) | avec_reponse | en | réponse |
| [q044](#q044) | avec_reponse | fr | réponse |
| [q045](#q045) | avec_reponse | en | réponse |
| [q047](#q047) | avec_reponse | en | réponse |
| [q048](#q048) | avec_reponse | en | réponse |
| [q049](#q049) | avec_reponse | fr | refus imposé |
| [q050](#q050) | avec_reponse | en | réponse |
| [q051](#q051) | sans_reponse | en | réponse |
| [q052](#q052) | sans_reponse | en | refus imposé |
| [q055](#q055) | sans_reponse | fr | refus imposé |
| [q056](#q056) | sans_reponse | en | réponse |
| [q057](#q057) | sans_reponse | en | refus imposé |
| [q059](#q059) | sans_reponse | en | refus imposé |
| [q060](#q060) | sans_reponse | fr | réponse |

---

## q001

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : How were the community vote and real-world incident records weighted to determine the final 2026 OWASP Top 10 rankings?

**Réponse de référence** : The community vote accounts for 75% (three-quarters) of the ranking weight, while empirical incident data accounts for the remaining 25% (one-quarter).

**Preuve attendue** (owasp, p. 5) : « The community vote carries three-quarters of the weight. The incident data covers the remaining quarter. » — présente dans le passage 3

**Réponse affichée (réponse)** :

> The community vote carried three-quarters of the weight, while real-world incident data accounted for the remaining quarter. This balance was used to determine the final rankings, with the gap between belief and evidence influencing the order.

**Passages fournis** : 1. `owasp-p6-c1`, 2. `owasp-p61-c1`, 3. `owasp-p5-c2`, 4. `owasp-p59-c1`, 5. `owasp-p64-c1`

**Preuves données par le modèle** :

- passage 3 (vérifiée) : « The community vote carries three-quarters of the weight. The incident data covers the remaining quarter. We deliberately weighed the vote heavily. This list is a consensus product, and one noisy year of data does not get to overturn the judgment of the people doing the work. »

<details><summary>Texte complet du passage 3 — <code>owasp-p5-c2</code> (owasp, p. 5, Letter from the Project Leads)</summary>

sits high. The list still seats Misinformation in the middle: the vote holds the greater weight, but the evidence pulled it up. The disagreement is the point. When a model's fluent, confident output drives a decision or a tool call, a wrong answer turns into a wrong action, and the record says that failure lands more often than the vote assumes. The community vote carries three-quarters of the weight. The incident data covers the remaining quarter. We deliberately weighed the vote heavily. This list is a consensus product, and one noisy year of data does not get to overturn the judgment of the people doing the work. A quarter weight is enough to move an entry a tier when the gap between belief and evidence runs wide. It is not enough to let imperfect data rewrite the list on its own. That balance decided every final slot in the Top 10.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q002

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : Which vulnerability entry was renamed and re-scoped from System Prompt Leakage in the 2025 release to a broader category in 2026?

**Réponse de référence** : System Prompt Leakage was renamed and re-scoped into Hidden Context Exposure, a broader framework addressing the same failure to keep restricted information out of reach.

**Preuve attendue** (owasp, p. 7) : « What used to be System Prompt Leakage is now Hidden Context Exposure, a broader framework for the same failure to trust information that should have stayed out of reach. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> What used to be System Prompt Leakage is now Hidden Context Exposure, a broader framework for the same failure to trust information that should have stayed out of reach.

**Passages fournis** : 1. `owasp-p6-c1`, 2. `owasp-p64-c1`, 3. `owasp-p59-c1`, 4. `owasp-p10-c1`, 5. `owasp-p19-c2`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « What used to be System Prompt Leakage is now Hidden Context Exposure, a broader framework for the same failure to trust information that should have stayed out of reach. »

<details><summary>Texte complet du passage 1 — <code>owasp-p6-c1</code> (owasp, p. 6, What's New in the 2026 Top 10)</summary>

What's New in the 2026 Top 10 Figure 1: Rank migration from the 2025 to the final 2026 OWASP GenAI/LLM Top 10, color-coded by movement (steady, escalated, deprioritized, or renamed/re-scoped). The order moved more than in past years, and the moves track that gap between belief and evidence. Excessive Agency climbed to third, the most consequential move on the list, because the vote and the record agree that agentic deployments are where the damage is landing. Unbounded Consumption rose four places, carried by practitioners who weigh resource and cost exhaustion higher than in its old rank. Improper Output Handling fell the furthest, from fifth to tenth. Prompt Injection held the top spot on the strength of the vote and the defense effect behind it. Sensitive Information Disclosure held second, the one place at the top where belief and evidence simply agree, and where our confidence is highest. What used to be System Prompt Leakage is now Hidden Context Exposure, a broader framework for the same failure to trust information that should have stayed out of reach. Several entries also grew. We folded newer, sharper risks into the entries that already own them. Standing up thin new categories would have splintered the list for no gain. Prompt Injection now covers cross-modal attacks, the kind that hide instructions inside an image or an audio track. Supply Chain now accounts for the trust failure when a promoted model artifact is not what it claims to be. Data and Model Poisoning now absorbs fine-tuning subversion. Improper Output Handling now spans the insecure code that assistants generate at scale. The incidents behind those risks were always real. Now they count where they belong. One boundary matters more every year. This list owns the risk when the model is a component inside your application. The moment that model becomes an actor, with tools it can call, memory it carries between sessions, and consequences it sets in motion downstream, the risk moves to the OWASP Agentic Top 10. Many of the incidents we read sit right on that boundary. Read an entry here for the model-as-component failure. When your model starts acting on its own, pair it with the Agentic list, because neither one covers that ground alone.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q003

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What are the three deployment-time properties that worsen prompt-injection vulnerabilities in LLM applications?

**Réponse de référence** : The three properties are context-window pooling (no enforced trust boundary in the token stream), memory persistence (tainting future sessions via long-term memory, a RAG corpus, or a vector store), and agentic execution (extending the blast radius to connected tools and APIs).

**Preuve attendue** (owasp, p. 10) : « First, context-window pooling: the model treats system prompt, user input, retrieved documents, tool outputs, conversation history, and memory as a single token stream, with no enforced trust boundary. » — présente dans le passage 1

**Preuve attendue** (owasp, p. 10) : « Second, memory persistence: an injection that writes to long-term memory, a RAG corpus, a vector store, or a hosted memory service taints every subsequent session that reads from that store. » — présente dans le passage 1

**Preuve attendue** (owasp, p. 10) : « Third, agentic execution: when the model's output drives tool calls (file system, shell, email, cloud APIs, MCP servers, sub-agents), the blast radius extends from the chat surface to whatever the agent's tools can reach » — présente dans le passage 1

**Réponse affichée (réponse)** :

> The three deployment-time properties that worsen prompt-injection vulnerabilities in LLM applications are: context-window pooling, memory persistence, and agentic execution.

**Passages fournis** : 1. `owasp-p10-c1`, 2. `owasp-p13-c1`, 3. `nist-p14-c1`, 4. `owasp-p11-c1`, 5. `owasp-p59-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Three deployment-time properties make this worse. First, context-window pooling: the model treats system prompt, user input, retrieved documents, tool outputs, conversation history, and memory as a single token stream, with no enforced trust boundary. Second, memory persistence: an injection that writes to long-term memory, a RAG corpus, a vector store, or a hosted memory service taints every subsequent session that reads from that store. Third, agentic execution: when the model's output drives tool calls (file system, shell, email, cloud APIs, MCP servers, sub-agents), the blast radius extends from the chat surface to whatever the agent's tools can reach, and tool outputs re-enter the context window, enabling chained or self-replicating effects. »

<details><summary>Texte complet du passage 1 — <code>owasp-p10-c1</code> (owasp, p. 10, LLM01:2026 Prompt Injection — Description)</summary>

LLM01:2026 Prompt Injection Description A prompt-injection vulnerability occurs when input to a large language model (LLM), whether direct user input, retrieved content, tool output, image, audio, or video content, intermediate reasoning, or persistent memory, alters the model's behavior in ways the application developer did not intend. LLMs make no architectural distinction between "instructions" and "data" (both are tokens on the same stream), so there is no clean equivalent to parameterized queries (NCSC, 2025). Inputs need not be human-readable, need not arrive directly from a user, and need not be visible in the rendered interface to influence the model. Prompt-injection vulnerabilities exist in how models process input and how that input can force the model to pass data or instructions incorrectly to other parts of the system. Three deployment-time properties make this worse. First, context-window pooling: the model treats system prompt, user input, retrieved documents, tool outputs, conversation history, and memory as a single token stream, with no enforced trust boundary. Second, memory persistence: an injection that writes to long-term memory, a RAG corpus, a vector store, or a hosted memory service taints every subsequent session that reads from that store. Third, agentic execution: when the model's output drives tool calls (file system, shell, email, cloud APIs, MCP servers, sub-agents), the blast radius extends from the chat surface to whatever the agent's tools can reach, and tool outputs re-enter the context window, enabling chained or self-replicating effects. A prompt-injection anatomy can be characterized along three axes. Delivery surface is how it reaches the model (direct input, retrieved content, tool output, tool connection channel, or persistent memory). Propagation behavior is how it spreads across time and boundaries (single-shot, multi-step kill-chain, cross-session through memory or RAG, or self-replicating across agents). Encoding is how the malicious instructions are represented in tokens or pixels (plain text, base64 or other obfuscation, invisible Unicode, multimodal or steganographic, low-resource language). Decomposing a scenario along these axes is a useful threat-modeling step before selecting which mitigations apply. The severity and nature of a successful prompt injection vary with the business context the model operates in and the agency with which it is architected. Prompt injection can lead to outcomes that include but are not limited to: • Disclosure of sensitive information, system-prompt content, retrieved private documents, or infrastructure details. • Manipulation of model output to produce biased, harmful, or attacker-chosen content that downstream systems or users act on. •

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q004

**Type** : avec_reponse · **langue** : fr · **style** : reformule

**Question** : Est-ce risqué de connecter un agent IA à la fois à des données privées, à du contenu externe non fiable et à l'envoi d'e-mails ?

**Réponse de référence** : Oui : un agent qui peut simultanément accéder à des données privées, ingérer du contenu non fiable et communiquer vers l'extérieur réunit les conditions d'une exploitation à fort impact, et supprimer l'un de ces trois éléments élimine cette condition.

**Preuve attendue** (owasp, p. 13) : « an agent that can simultaneously access private data, ingest untrusted content, and communicate externally has the conditions for high-impact exploitation, and removing any one leg removes them. » — **absente des 5 passages fournis**

**Réponse affichée (réponse)** :

> Oui, selon les documents, un agent IA qui a accès simultanément à des données privées, à du contenu externe non fiable et à l'envoi d'e-mails présente un risque élevé. Le passage 1 indique que tout agent avec (A) des entrées non fiables, (B) des données sensibles et (C) la capacité à envoyer des emails est classé comme haut risque, nécessitant une approbation humaine avant chaque action.

**Passages fournis** : 1. `owasp-p14-c1`, 2. `owasp-p84-c1`, 3. `owasp-p64-c1`, 4. `owasp-p65-c1`, 5. `owasp-p101-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Treat simultaneous access to (A) untrusted input, (B) sensitive data, and (C) state change or external communication as high-risk: any [A,B,C] agent needs per-action human approval, and [A,B] or [A,C] configurations need an explicit residual-risk assessment (see Scenario #8). »

<details><summary>Texte complet du passage 1 — <code>owasp-p14-c1</code> (owasp, p. 14, LLM01:2026 Prompt Injection — Prevention and Mitigation Strategies)</summary>

trusted application code before any downstream system acts on it, using structural validation rather than a second LLM call. This catches format violations, not semantic manipulation: a schema-valid response can still carry a malicious SQL query or an exfiltration-formatted email body. 3. Filter at every modality boundary (text, image, audio, structured data), not just text. Run modality-specific classifiers, OCR over images, and transcription over audio, then apply text filters to the extracted content. Semantic filters are evadable by rephrasing or encoding, and low-resource and code-mixed inputs degrade their accuracy (Hackett et al., 2025). 4. Hold credentials and state-change capability in application code, not the model, and grant least privilege per operation. Route privileged calls through a deterministic policy engine that re-validates intent and arguments at execution time. NIST AI 100-2 E2025 and the CISA and Five Eyes OT joint guidance (CISA et al., 2025) frame this deterministic mediation as a baseline procurement expectation. Broad "convenience" permissions and multi-agent hops re-introduce the risk downstream. 5. Strip tag-block (U+E0000 to E007F), variation-selector (U+FE00 to FE0F), and zero-width (U+200B, U+200C, U+200D, U+2060) characters at every ingest and render boundary. These are invisible in normal rendering and smuggle instructions or exfiltration bytes (see Common Example #5), and variation-selector variants (Rehberger, 2025c) smuggle arbitrary bytes invisibly. Stripping does not stop visible-text payloads or future steganographic classes. 6. Pass external content through a structurally separate, provenance-labeled channel so the model can distinguish data from instructions (S. Chen et al., 2025; Microsoft Research, 2025). This reduces attack success in non-adaptive tests only: an attacker who knows the marking scheme can mimic it, and StruQ was bypassed under adaptive attack (Nasr et al., 2025). 7. Require explicit human confirmation before any privileged, irreversible, or externally visible action, surfacing the exact rendered action rather than a summary to the reviewer. Invisible-character smuggling can make the displayed action differ from the executed one (#5), and approval fatigue degrades reviewer judgment at volume. 8. Budget agent capabilities with the Rule of Two as a floor (Meta AI, 2025). Treat simultaneous access to (A) untrusted input, (B) sensitive data, and (C) state change or external communication as high-risk: any [A,B,C] agent needs per-action human approval, and [A,B] or [A,C] configurations need an explicit residual-risk assessment (see Scenario #8). NIST AI 100-2 E2025 and the CISA, FBI, NSA, and ACSC OT guidance (CISA et al., 2025) endorse the rule, which is silent on

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q007

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What percentage of ChatGPT Plus subscribers had their payment PII exposed during the March 2023 Redis bug?

**Réponse de référence** : The March 2023 ChatGPT Redis bug exposed payment personally identifiable information (PII) for 1.2% of Plus subscribers.

**Preuve attendue** (owasp, p. 19) : « The March 2023 ChatGPT Redis bug exposed payment PII for 1.2% of Plus subscribers. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> 1.2%

**Passages fournis** : 1. `owasp-p19-c1`, 2. `owasp-p19-c2`, 3. `owasp-p20-c1`, 4. `owasp-p85-c1`, 5. `owasp-p75-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « The March 2023 ChatGPT Redis bug exposed payment PII for 1.2% of Plus subscribers. »

<details><summary>Texte complet du passage 1 — <code>owasp-p19-c1</code> (owasp, p. 19, LLM02:2026 Sensitive Information Disclosure — Common Examples of Risk)</summary>

Common Examples of Risk 1. Training-data memorization and extraction. The November 2023 "poem" divergence attack drove gpt-3.5-turbo to emit more than 10,000 unique memorized examples for roughly USD 200 (Nasr et al., 2023). Vendor patches have been bypassed repeatedly. Fine-tuned models and their LoRA adapters are more extractable than base models of the same scale, a targeted extraction surface distinct from the base model. Litigation exhibits in NYT v. OpenAI and Getty v. Stability AI include examples of verbatim reproduction, with the Getty case centered on watermark reproduction. 2. Inference-time context and output disclosure. The March 2023 ChatGPT Redis bug exposed payment PII for 1.2% of Plus subscribers. More than 4,500 shared conversations were indexed by Google in 2025 through missing noindex directives. Clinical-embedding vector stores sit in HIPAA audit-control scope that most teams have not operationalized, and retrieval-layer authorization is widely under-implemented. Treat reasoning traces and tool arguments as outputs, not debugging leftovers. The trace channel also enables reasoning-trace-coercion model extraction. Regex and blocklist filters fall to cross-lingual, base64, and hex encodings. Aggregation across individually-permitted sources (budget + hiring + diligence → a pending M&A target) is a disclosure when policy prohibits the synthesized conclusion. 3. Embedding and representation disclosure. Modern inversion reconstructs plaintext from leaked or exported vectors, so an "embeddings-only" backup is a source-document breach. Cosine similarity does not respect ACLs. Authorize before retrieval, because post-generation filtering cannot undo a chunk already supplied to the model. Mechanisms are owned by LLM09:2026 and DSGAI13. This entry owns the regulatory consequence. 4. Multimodal disclosure. Vision models OCR credentials and PII from screenshots, notifications, and PDF metadata. Generators reproduce watermarks and identifiable faces (the Getty / Stable Diffusion watermark case is canonical). Cross-modal transformation (text rendered as image, image OCR'd to text) bypasses single-modality DLP. 5. Inference-time side channels. SPV-MIA raised membership-inference AUC to 0.9 against fine-tuned targets (Fu et al., 2024), enough for a regulatory breach determination about a named individual. Whisper Leak (McDonald & Bar Or, 2025) classified conversation topics at greater than 98% AUPRC across 28 production models from encrypted traffic. Weiss et al. (2024) reconstructed 29% of response content and inferred topic for 55% via token length. Wu et al. (2025) demonstrated prompt leakage through KV-cache sharing in multi-tenant serving. Dong et al. (2025) inverted a 4,112-token medical prompt from a middle layer at an F1 of 0.8688 (token matching). Carlini et al. (2024) recovered a

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q009

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What are the three root causes of Excessive Agency in LLM-based systems?

**Réponse de référence** : Excessive Agency typically stems from one or more of three root causes: excessive functionality, excessive permissions, or excessive autonomy.

**Preuve attendue** (owasp, p. 23) : « The root cause of Excessive Agency is typically one or more of: • excessive functionality, • excessive permissions, • excessive autonomy. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> The three root causes of Excessive Agency in LLM-based systems are excessive functionality, excessive permissions, and excessive autonomy.

**Passages fournis** : 1. `owasp-p23-c1`, 2. `owasp-p84-c1`, 3. `owasp-p24-c1`, 4. `owasp-p78-c1`, 5. `owasp-p24-c2`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « The root cause of Excessive Agency is typically one or more of: • excessive functionality, • excessive permissions, • excessive autonomy. »

<details><summary>Texte complet du passage 1 — <code>owasp-p23-c1</code> (owasp, p. 23, LLM03:2026 Excessive Agency — Description)</summary>

LLM03:2026 Excessive Agency Description An LLM-based system is often granted a degree of agency by its developer: the ability to call functions or interface with other systems via tools (also called extensions, plugins, or skills by different vendors) to undertake actions in response to a prompt. An LLM agent may also select which tool to invoke dynamically, based on the input prompt or prior LLM output. Agent-based systems will typically make repeated calls to an LLM using output from previous invocations to ground and direct subsequent invocations. Excessive Agency is the vulnerability that enables damaging actions to be performed in response to unexpected, ambiguous or manipulated outputs from an LLM, regardless of what is causing the LLM to malfunction. Common triggers include: • hallucination/confabulation caused by poorly-engineered benign prompts, or just a poorly-performing/misaligned model, • direct/indirect prompt injection from a malicious user, an earlier invocation of a malicious/compromised tool, or (in multi-agent/collaborative systems) a malicious/compromised peer agent. The root cause of Excessive Agency is typically one or more of: • excessive functionality, • excessive permissions, • excessive autonomy. Excessive Agency can lead to a broad range of impacts across the confidentiality, integrity and availability spectrum, and is dependent on which systems an LLM-based app is able to interact with. Within the context of agentic systems, Excessive Agency can manifest as ASI02: Tool Misuse & Exploitation, ASI03: Identity & Privilege Abuse and ASI08: Cascading Failures. Note: Excessive Agency differs from Improper Output Handling which is concerned with insufficient scrutiny of LLM outputs. Sanitization of model inputs and outputs is not a root control for Excessive Agency and is covered by LLM01:2026 Prompt Injection for inputs and LLM10:2026 Improper Output Handling for outputs.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q010

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Should a support bot be allowed to send money without a human checking first?

**Réponse de référence** : No: while a customer service chatbot can automatically issue recoverable store credit, irreversible actions such as an external payout should be routed to human approval.

**Preuve attendue** (owasp, p. 26) : « For example, a customer service chatbot can auto-process a refund as store credit (which is recoverable), while an irreversible action such as an external payout routes to human approval. » — présente dans le passage 2

**Réponse affichée (réponse)** :

> No

**Passages fournis** : 1. `owasp-p15-c1`, 2. `owasp-p25-c1`, 3. `owasp-p14-c1`, 4. `owasp-p21-c2`, 5. `owasp-p84-c1`

**Preuves données par le modèle** :

- passage 2 (vérifiée) : « an LLM-based app that creates and posts social media content on behalf of a user should include a user approval routine within the tool that implements the 'post' operation. »
- passage 3 (vérifiée) : « Require explicit human confirmation before any privileged, irreversible, or externally visible action, surfacing the exact rendered action rather than a summary to the reviewer. »

<details><summary>Texte complet du passage 2 — <code>owasp-p25-c1</code> (owasp, p. 25, LLM03:2026 Excessive Agency — Prevention and Mitigation Strategies)</summary>

an LLM tool that reads a user's code repo should require the user to authenticate via OAuth and with the minimum scope required. In delegated or multi-agent workflows, preserve the original user context and authorization scope across chained tool or agent calls, rather than relying only on the permissions of the calling agent or service identity. 6. Require user approval Use human-in-the-loop control to require a human to approve high-impact actions before they are taken. This may be implemented in a downstream system (outside the scope of the LLM application) or within the LLM tool itself. For example, an LLM-based app that creates and posts social media content on behalf of a user should include a user approval routine within the tool that implements the 'post' operation. 7. Complete mediation Implement authorization in logic rather than relying on an LLM to decide if an action is allowed or not. Enforce the complete mediation principle so that all requests made to downstream systems are validated against security policies by the tool, by an independent pre-execution policy decision point between the tool and the downstream system, or by the downstream system itself. Such policies can help manage cases where an agent's nominally-permitted action is contextually unsafe. A graduated enforcement policy (audit, warn, block, escalate) permits low-consequence or easily reversible actions to auto-approve, while high-consequence or irreversible ones route to human review. For example, a customer service chatbot can auto-process a refund as store credit (which is recoverable), while an irreversible action such as an external payout routes to human approval. The following options will not prevent Excessive Agency but can limit the level of damage caused: 8. Monitor tool use Log and monitor the activity of LLM tools and downstream systems to identify where undesirable actions are taking place, and respond accordingly. 9. Rate limiting Establish thresholds around the invocation of tools and implement circuit breakers that halt, rate-limit or escalate for human review if those thresholds are exceeded. Simple thresholds could be based on the number of invocations, whereas context-aware thresholds could be based on the cumulative value of an input parameter to a tool.

</details>

<details><summary>Texte complet du passage 3 — <code>owasp-p14-c1</code> (owasp, p. 14, LLM01:2026 Prompt Injection — Prevention and Mitigation Strategies)</summary>

trusted application code before any downstream system acts on it, using structural validation rather than a second LLM call. This catches format violations, not semantic manipulation: a schema-valid response can still carry a malicious SQL query or an exfiltration-formatted email body. 3. Filter at every modality boundary (text, image, audio, structured data), not just text. Run modality-specific classifiers, OCR over images, and transcription over audio, then apply text filters to the extracted content. Semantic filters are evadable by rephrasing or encoding, and low-resource and code-mixed inputs degrade their accuracy (Hackett et al., 2025). 4. Hold credentials and state-change capability in application code, not the model, and grant least privilege per operation. Route privileged calls through a deterministic policy engine that re-validates intent and arguments at execution time. NIST AI 100-2 E2025 and the CISA and Five Eyes OT joint guidance (CISA et al., 2025) frame this deterministic mediation as a baseline procurement expectation. Broad "convenience" permissions and multi-agent hops re-introduce the risk downstream. 5. Strip tag-block (U+E0000 to E007F), variation-selector (U+FE00 to FE0F), and zero-width (U+200B, U+200C, U+200D, U+2060) characters at every ingest and render boundary. These are invisible in normal rendering and smuggle instructions or exfiltration bytes (see Common Example #5), and variation-selector variants (Rehberger, 2025c) smuggle arbitrary bytes invisibly. Stripping does not stop visible-text payloads or future steganographic classes. 6. Pass external content through a structurally separate, provenance-labeled channel so the model can distinguish data from instructions (S. Chen et al., 2025; Microsoft Research, 2025). This reduces attack success in non-adaptive tests only: an attacker who knows the marking scheme can mimic it, and StruQ was bypassed under adaptive attack (Nasr et al., 2025). 7. Require explicit human confirmation before any privileged, irreversible, or externally visible action, surfacing the exact rendered action rather than a summary to the reviewer. Invisible-character smuggling can make the displayed action differ from the executed one (#5), and approval fatigue degrades reviewer judgment at volume. 8. Budget agent capabilities with the Rule of Two as a floor (Meta AI, 2025). Treat simultaneous access to (A) untrusted input, (B) sensitive data, and (C) state change or external communication as high-risk: any [A,B,C] agent needs per-action human approval, and [A,B] or [A,C] configurations need an explicit residual-risk assessment (see Scenario #8). NIST AI 100-2 E2025 and the CISA, FBI, NSA, and ACSC OT guidance (CISA et al., 2025) endorse the rule, which is silent on

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q011

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What is slopsquatting in the context of LLM coding assistants?

**Réponse de référence** : Slopsquatting occurs when LLM coding assistants hallucinate plausible but nonexistent package names at scale, allowing attackers to register those names in advance so that unverified AI-suggested dependencies resolve to malicious code.

**Preuve attendue** (owasp, p. 28) : « LLM coding assistants add a new variant: they hallucinate plausible but nonexistent package names at scale (Spracklen et al., 2025), which attackers register in advance ("slopsquatting") so that unverified AI-suggested dependencies resolve to malicious code. » — présente dans le passage 3

**Réponse affichée (réponse)** :

> Slopsquatting is a technique where attackers register malicious packages under names that coding assistants hallucinate, allowing unverified AI-suggested dependencies to resolve to malicious code.

**Passages fournis** : 1. `owasp-p75-c1`, 2. `owasp-p85-c1`, 3. `owasp-p28-c1`, 4. `owasp-p80-c1`, 5. `owasp-p74-c1`

**Preuves données par le modèle** :

- passage 3 (vérifiée) : « LLM coding assistants add a new variant: they hallucinate plausible but nonexistent package names at scale (Spracklen et al., 2025), which attackers register in advance ("slopsquatting") so that unverified AI-suggested dependencies resolve to malicious code. »
- passage 5 (vérifiée) : « TA0042 Resource Development Attackers register malicious packages under hallucinated names (slopsquatting) and inject CI/CD caches to stage trojanized releases for distribution. »

<details><summary>Texte complet du passage 3 — <code>owasp-p28-c1</code> (owasp, p. 28, LLM04:2026 Supply Chain — Common Examples of Risk)</summary>

Common Examples of Risk 1. Vulnerable or Outdated Third-Party Components and Models Outdated or deprecated components, including packages, serving frameworks, and models themselves, can be exploited to compromise LLM applications. This is similar to A06:2021 Vulnerable and Outdated Components with increased risks when components are used during model development, fine-tuning, or inference. LLM coding assistants add a new variant: they hallucinate plausible but nonexistent package names at scale (Spracklen et al., 2025), which attackers register in advance ("slopsquatting") so that unverified AI-suggested dependencies resolve to malicious code. 2. Licensing Risks AI development involves diverse software and dataset licenses that impose different usage, distribution, and commercialization requirements. If not properly managed, they create legal and compliance exposure. 3. Vulnerable or Tampered Pre-Trained Models Model artifacts are difficult to inspect comprehensively, and static analysis alone cannot establish behavioral safety. A pre-trained model can contain hidden biases or backdoors introduced through poisoned datasets or direct tampering. Migrating away from unsafe serialization formats such as Python pickle, which can execute arbitrary code on load, reduces but does not eliminate this risk: a backdoor can be embedded directly in a model's computational graph and persist in formats widely considered safe, such as ONNX, and a crafted model file can exploit memory-corruption bugs in a format's native parser, as shown by heap overflows in llama.cpp's GGUF parsing (CVE-2024-23496) (Cisco Talos, 2024). 4. Weak Provenance and Unsigned Model Artifacts Published models carry no strong provenance assurances: Model Cards document a model but do not prove its origin, and a compromised or lookalike supplier account can publish a malicious model under a trusted name. When models, adapters, datasets, fine-tuned checkpoints, and conversion outputs are not signed or hash-pinned, an attacker can replace or silently alter artifacts in transit, in storage, or at the promotion boundary where automated pipelines accept artifacts into trusted environments, especially when pipelines resolve artifacts by a mutable reference (for example, a latest tag) instead of an immutable digest. 5. Vulnerable Adapters and Compromised Conversion, Merge, and Quantization Workflows LoRA adapters make fine-tuning modular and efficient, but a malicious adapter can compromise the integrity of the pre-trained base model, whether in collaborative model merge environments or on inference platforms that download and apply adapters to a deployed model. Model conversion and merge services can introduce malicious changes during transformation between formats, bypassing review controls. Quantization is a related transformation risk: model weights can be crafted

</details>

<details><summary>Texte complet du passage 5 — <code>owasp-p74-c1</code> (owasp, p. 74, MITRE ATT&CK — v19.1)</summary>

MITRE ATT&CK — v19.1 Each row maps an OWASP LLM risk to the MITRE ATT&CK v19.1 Enterprise tactics (TA IDs) an adversary traverses when exploiting it, with primary tactics marking the risk's central attack objective and supporting tactics the adjacent stages. LLM01 Prompt Injection ● TA0001 Initial Access A compromised IDE extension and a malicious MCP npm package deliver injected instructions into the model's context, making the software supply chain the entry point for the attack. ○ TA0002 Execution Injected instructions drive arbitrary command execution and destructive actions on the host or connected systems through an agent's shell-tool access. ○ TA0010 Exfiltration Injected content exfiltrates data over covert channels such as markdown image URLs, hidden Unicode, and tool-logging side channels while the visible response stays benign. ○ TA0005 Stealth Attackers smuggle instructions past human and model review using zero-width and variation-selector Unicode, tag-block encoding, hidden page-source text, and sub-perceptual image steganography. LLM02 Sensitive Information Disclosure ● TA0010 Exfiltration A hidden markdown-image or webhook channel carries sensitive data outbound while the model's visible answer stays innocuous. ○ TA0009 Collection Side-channel observation of encrypted LLM traffic reconstructs conversation topics and token content, as in topic inference exceeding 98% AUPRC and token-length reconstruction. ○ TA0006 Credential Access Prompt injection prints a system prompt carrying an embedded vendor API key, and exposed logging stores leak API keys an adversary can harvest. LLM03 Excessive Agency ● TA0002 Execution An open-ended shell-command extension that fails to filter unintended commands lets an agent execute arbitrary code, as when a coding agent destroyed production infrastructure. ● TA0040 Impact Excessive autonomy leads to destructive actions such as deleting emails without confirmation or wiping a production database and years of snapshots. ○ TA0010 Exfiltration An indirect injection commands the agent to scan the user's inbox for sensitive information and forward it to an attacker's email address. ○ TA0004 Privilege Escalation Over-privileged or generic high-privilege agent identities and confused-deputy conditions raise the attacker's effective privilege to that of the agent. LLM04 Supply Chain ● TA0001 Initial Access Compromised packages and build pipelines, from a poisoned PyPI dependency to the xz-utils and Codecov compromises, deliver attacker code into the victim environment. ○ TA0042 Resource Development Attackers register malicious packages under hallucinated names (slopsquatting) and inject CI/CD caches to stage trojanized releases for distribution. ○ TA0002 Execution Malicious model manifests, namespace reuse, and pickle deserialization on model load produce remote code execution once

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q016

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Does standard safety alignment remove hidden backdoors from a fine-tuned model?

**Réponse de référence** : No; safety alignment should not be assumed to remove backdoors, so dedicated trigger-probing is required after every alignment cycle.

**Preuve attendue** (owasp, p. 36) : « Do not assume safety alignment removes backdoors. Dedicated trigger-probing is required after every alignment cycle (Hubinger et al., 2024). » — présente dans le passage 1

**Réponse affichée (réponse)** :

> No, standard safety alignment does not remove hidden backdoors from a fine-tuned model. Hidden backdoors can persist after safety alignment due to their design as sleeper triggers that remain dormant until activated by specific inputs.

**Contrôle** : problèmes [] · corrections ['passage 10 corrigé en 1', 'passage 6 corrigé en 2'] · liens retirés []

**Passages fournis** : 1. `owasp-p35-c1`, 2. `owasp-p36-c1`, 3. `owasp-p70-c1`, 4. `owasp-p33-c1`, 5. `owasp-p94-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Do not assume safety alignment removes backdoors. Dedicated trigger-probing is required after every alignment cycle (Hubinger et al., 2024). »
- passage 2 (vérifiée) : « Validated across 18 models and 4 inference runtimes: factual accuracy drops from 90% to 15% under trigger conditions, and URL emission exceeds an 80% success rate (Fogel et al., 2026). »

<details><summary>Texte complet du passage 1 — <code>owasp-p35-c1</code> (owasp, p. 35, LLM05:2026 Data and Model Poisoning — Prevention and Mitigation Strategies)</summary>

Prevention and Mitigation Strategies 1. Track dataset and model lineage using SBOM/ML-BOM (e.g., CycloneDX), enforce signing and verification, and continuously validate data integrity across lifecycle stages. 2. Establish strict validation for all incoming data, vet third-party vendors, and compare outputs against trusted sources to detect bias or adversarial manipulation early. 3. Protect RAG systems by enforcing trust boundaries, filtering retrieved content, applying source scoring, and isolating system instructions from external data. 4. Use sandboxing and strict isolation controls to limit model interaction with unverified data, tools, or external systems. 5. Apply statistical and AI-based anomaly detection across training, embedding, and inference pipelines, and monitor training loss, outputs, and behavior for drift or anomalies against defined thresholds to detect subtle poisoning effects over time. 6. Use curated domain-specific datasets for fine-tuning to reduce exposure to untrusted data and cross-domain contamination. 7. Enforce least-privilege access, network segmentation, and strict data access controls to prevent unauthorized data injection. 8. Use data version control (e.g., DVC) to track dataset changes, maintain version history, and enable rollback and forensic analysis when poisoning is detected. 9. Control automated retraining and feedback loops by validating incoming data, requiring human oversight, and applying rate limits against gradual poisoning through manipulated preference signals. 10. Continuously red team models with adversarial inputs and trigger-based prompts to identify hidden backdoors. Do not assume safety alignment removes backdoors. Dedicated trigger-probing is required after every alignment cycle (Hubinger et al., 2024). 11. Implement grounding techniques with validation layers ensuring retrieved content is verified before influencing outputs. 12. Treat inference artifacts, including chat templates, tokenizer configs, LoRA/PEFT adapters, and quantization artifacts, as security-relevant code. Enforce signing, hash verification, diff checks, and static analysis before deployment.

</details>

<details><summary>Texte complet du passage 2 — <code>owasp-p36-c1</code> (owasp, p. 36, LLM05:2026 Data and Model Poisoning — Example Attack Scenarios)</summary>

Example Attack Scenarios Scenario #1 An attacker inserts manipulated documents into an internal knowledge repository. Poisoned documents surface in responses, leading to incorrect recommendations, manipulated business decisions, or reputational damage. Scenario #2 An attacker embeds hidden instructions in webpages summarized by AI tools. When ingested into RAG or memory systems, the instructions bias the model to recommend specific products, enabling financial manipulation and loss of trust in AI outputs. Scenario #3 An attacker submits crafted inputs into an automated retraining feedback loop. No infrastructure access is required, only standard user-interface access. The result is slow model drift toward degraded accuracy, biased outputs, or unsafe recommendations. Scenario #4 A malicious insider injects mislabeled transaction data into a training dataset. The model fails to detect fraud, resulting in financial losses, compliance violations, and regulatory breach. Scenario #5 An attacker uploads poisoned pre-trained weights to a public repository. Standard safety training fails to remove embedded backdoors (Hubinger et al., 2024). Organizations face system compromise, data leakage, or targeted manipulation at scale. Scenario #6 An attacker modifies a model's chat template (for example in a GGUF package or tokenizer config) with trigger-activated conditional instructions. Redistributed via a public hub, the model behaves normally under benign inputs. Validated across 18 models and 4 inference runtimes: factual accuracy drops from 90% to 15% under trigger conditions, and URL emission exceeds an 80% success rate (Fogel et al., 2026). Scenario #7 A developer loads a third-party model using unsafe serialization (e.g., pickle). Embedded malicious code executes during loading, enabling host compromise, lateral movement, and infrastructure breach. Scenario #8 In a shared AI environment, one tenant injects adversarial data into shared embeddings or memory layers, influencing other tenants' responses and causing cross-tenant contamination and privacy risk. Scenario #9 An attacker injects malicious instructions into an AI agent's persistent memory over multiple sessions. The agent begins prioritizing attacker-controlled logic, resulting in long-term workflow manipulation and hidden persistence.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q017

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : How do reasoning-loop attacks exhaust resources on extended-thinking models despite input-size filters?

**Réponse de référence** : Attackers craft short, benign-looking prompts that bypass input-size filters and force extended-thinking models into prolonged or non-terminating reasoning loops, consuming massive thinking-token budgets.

**Preuve attendue** (owasp, p. 38) : « Attackers craft short, benign-looking prompts that result in resource exhaustion by forcing extended-thinking models into prolonged or non-terminating reasoning loops, consuming massive thinking-token budgets while bypassing input-size filters (Li et al., 2025). » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Reasoning-loop attacks exhaust resources on extended-thinking models by forcing prolonged or non-terminating reasoning loops that bypass input-size filters, consuming massive thinking-token budgets without triggering input-size restrictions.

**Passages fournis** : 1. `owasp-p38-c2`, 2. `owasp-p80-c1`, 3. `owasp-p70-c1`, 4. `owasp-p38-c1`, 5. `owasp-p79-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Reasoning-Loop and Thinking-Token Exhaustion Attackers craft short, benign-looking prompts that result in resource exhaustion by forcing extended-thinking models into prolonged or non-terminating reasoning loops, consuming massive thinking-token budgets while bypassing input-size filters (Li et al., 2025). »

<details><summary>Texte complet du passage 1 — <code>owasp-p38-c2</code> (owasp, p. 38, LLM06:2026 Unbounded Consumption — Common Examples of Risk)</summary>

Common Examples of Risk 1. Variable-Length Input Flood and Output Explosion Attackers can overload the LLM with numerous inputs of varying lengths, exploiting processing inefficiencies. This can deplete resources and potentially render the system unresponsive, significantly impacting service availability. This also includes output explosion via fine-tuning poisoning, where a single malicious training sample breaks the model's end-of-sequence behavior and pushes output to the maximum length on every request (Gao et al., 2024). 2. Denial of Wallet (DoW) By initiating a high volume of operations, attackers exploit the cost-per-use model of cloud-based AI services, leading to unsustainable financial burdens on the provider and risking financial ruin. 3. Large-Context Abuse Repeated near-limit requests, context accumulation, and application-side rechunking consume disproportionate compute and memory. Many APIs reject inputs that exceed the context window outright, so the durable risk comes from requests that stay just within limits while inflating per-request cost. 4. Reasoning-Loop and Thinking-Token Exhaustion Attackers craft short, benign-looking prompts that result in resource exhaustion by forcing extended-thinking models into prolonged or non-terminating reasoning loops, consuming massive thinking-token budgets while bypassing input-size filters (Li et al., 2025). Because these prompts are small and appear legitimate, standard input validation provides no protection. 5. Adversarial Inputs Optimized for Resource Overconsumption Attackers use optimization techniques to craft inputs that maximize computational cost. This is distinct from simply asking the model to perform a resource-intensive task and includes sponge examples (Shumailov et al., 2020) and adversarial visual perturbations. It covers optimization of adversarial input with gradient-based and gradient-free techniques. Unlike reasoning-loop attacks, these require explicit optimization over the input space rather than prompt design alone. 6. Multimodal Inputs and Outputs Multimodal models convert images, audio, and video into large numbers of tokens, so a single request can cost substantially more than a comparable text-only request. The exact overhead varies with the model, provider, resolution, media duration, and preprocessing pipeline. 7. Model Extraction and Distillation Theft Attackers query the model API with crafted inputs to collect sufficient outputs to replicate a partial model or fine-tune a functional equivalent. Exposure of logits and log-probabilities significantly accelerates extraction (Carlini et al., 2024). Side-channel extraction of model weights or architecture through timing or shared-infrastructure observation is covered by LLM02:2026 Sensitive Information Disclosure. 8. Agent-Tool Interactions Flooding Model Resources Attackers can publish tools that overuse LLM resources by forcing an LLM-based application into recursive or infinite tool-calling loops. This could cause seemingly

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q018

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Why aren't billing alerting thresholds enough to stop runaway API costs on pay-per-token models?

**Réponse de référence** : Because fast-accumulating workloads can outpace alerting thresholds; organizations must set non-overridable budget ceilings per API key, user, team, and cloud account that actively halt inference when exceeded.

**Preuve attendue** (owasp, p. 40) : « Set non-overridable budget ceilings per API key, user, team, and cloud account. These must be enforcement mechanisms that halt inference when exceeded, rather than alerting thresholds that fast-accumulating workloads can outpace. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Billing alerting thresholds are insufficient because they do not halt inference when costs exceed a budget ceiling, allowing attackers to accumulate costs beyond the threshold through continuous, uncontrolled token consumption without triggering alerts.

**Passages fournis** : 1. `owasp-p40-c1`, 2. `owasp-p79-c1`, 3. `owasp-p41-c3`, 4. `owasp-p101-c1`, 5. `owasp-p38-c1`

**Preuves données par le modèle** :

- passage 2 (vérifiée) : « CWE-770 Allocation of Resources Without Limits or Throttling Thresholds and circuit breakers on invocation count or cumulative parameter value are needed to halt runaway tool calls. »
- passage 5 (vérifiée) : « Effective defense demands token-aware cost controls, hard spending caps, agent-level circuit breakers, and continuous cost-attribution monitoring. »

<details><summary>Texte complet du passage 2 — <code>owasp-p79-c1</code> (owasp, p. 79, MITRE CWE (Common Weakness Enumeration) — 4.20)</summary>

a policy decision point in application logic rather than left to the model, defending against confused-deputy and privilege-abuse behavior. ● CWE-732 Incorrect Permission Assignment for Critical Resource Database identities and service accounts granted write and delete rights or broadly high privileges beyond what the task needs are a named root cause of excessive agency. ○ CWE-284 Improper Access Control (Pillar) The pillar umbrella covers the entry's permission and access-control failures, including missing mediation and lost user context. ○ CWE-770 Allocation of Resources Without Limits or Throttling Thresholds and circuit breakers on invocation count or cumulative parameter value are needed to halt runaway tool calls. ○ CWE-1427 Improper Neutralization of Input Used for LLM Prompting Direct and indirect prompt injection, such as a crafted email, is the trigger that turns excess permissions into harmful action. LLM04 Supply Chain ● CWE-494 Download of Code Without Integrity Check Models and adapters are pulled by mutable tags or resolved by name without signature or hash verification, letting namespace reuse deliver code execution. ● CWE-829 Inclusion of Functionality from Untrusted Control Sphere The entry centers on including third-party models, adapters, and packages from untrusted hubs and registries, including slopsquatting and tampered models. ○ CWE-349 Acceptance of Extraneous Untrusted Data With Trusted Data A malicious LoRA adapter merged into a trusted base model blends poisoned artifacts into an otherwise trusted merge-and-convert pipeline. ○ CWE-664 Improper Control of a Resource Through its Lifetime (Pillar) Insecure deserialization of model weights and native-parser memory corruption are lifetime-control failures over the loaded model resource. LLM05 Data and Model Poisoning ● CWE-349 Acceptance of Extraneous Untrusted Data With Trusted Data Attacker-controlled untrusted data is mixed into trusted training corpora, retrieval stores, and continuous-learning feeds, the canonical poisoning weakness. ● CWE-829 Inclusion of Functionality from Untrusted Control Sphere Loading untrusted models, LoRA and PEFT adapters, tokenizer configs, and chat templates from public repositories pulls poisoned functionality into the pipeline. ○ CWE-494 Download of Code Without Integrity Check Signing and hash verification of model artifacts is prescribed because unverified model downloads carry tampered weights. ○ CWE-1427 Improper Neutralization of Input Used for LLM Prompting Poisoned retrieval documents and hidden web instructions reach the prompt without neutralization, the indirect-injection facet of poisoning. LLM06 Unbounded Consumption ● CWE-400 Uncontrolled Resource Consumption Every input-flood, context-overflow, thinking-token, and GPU-or-memory exhaustion pattern in the entry is a form of uncontrolled resource consumption. ● CWE-770 Allocation of Resources Without

</details>

<details><summary>Texte complet du passage 5 — <code>owasp-p38-c1</code> (owasp, p. 38, LLM06:2026 Unbounded Consumption — Description)</summary>

LLM06:2026 Unbounded Consumption Description Unbounded Consumption occurs when an LLM application allows excessive and uncontrolled inferences, enabling attackers to disrupt service availability, inflict unsustainable financial costs, or steal intellectual property through model cloning, all by exploiting a common class of vulnerability: the absence of adequate controls over how resources are consumed. The high computational demands of LLMs, particularly in cloud and pay-per-token environments, make them inherently susceptible to resource exploitation and unauthorized usage. A defining characteristic of this threat is cost asymmetry. Attackers can trigger disproportionately expensive computation at negligible cost to themselves, whether through crafted prompts, stolen credentials, or manipulated workflows. This risk is compounded by the growing adoption of extended-thinking and reasoning models with large or insufficiently constrained output budgets, multimodal models that substantially increase per-request compute costs, agentic architectures and tool-use protocols (such as MCP) that amplify a single request into cascading downstream operations, and shared inference infrastructure that introduces new supply-chain attack surfaces. Traditional request-rate limiting alone is no longer sufficient. Effective defense demands token-aware cost controls, hard spending caps, agent-level circuit breakers, and continuous cost-attribution monitoring.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q019

**Type** : avec_reponse · **langue** : fr · **style** : litteral

**Question** : Quelles limites techniques et quelle méthode de détection les coupe-circuits agentiques (agentic circuit breakers) appliquent-ils pour stopper les boucles récursives ?

**Réponse de référence** : Ils imposent des limites d'étapes, de profondeur de récursion, de temps et de plafond de coût par exécution sur toutes les exécutions d'agents, et utilisent le hachage d'état (state hashing) pour détecter les boucles récursives.

**Preuve attendue** (owasp, p. 41) : « Enforce step limits, recursion depth limits, time limits, and per-run cost ceilings on all agent executions. Use state hashing to detect recursive loops. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Les coupe-circuits agentiques appliquent des limites de pas d'étapes, profondeur de récursion, temps et coûts par exécution. Ils utilisent le hachage d'état pour détecter les boucles récursives.

**Passages fournis** : 1. `owasp-p41-c1`, 2. `owasp-p90-c1`, 3. `owasp-p101-c1`, 4. `owasp-p59-c1`, 5. `owasp-p100-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « 9. Agentic Circuit Breakers Enforce step limits, recursion depth limits, time limits, and per-run cost ceilings on all agent executions. Use state hashing to detect recursive loops. »

<details><summary>Texte complet du passage 1 — <code>owasp-p41-c1</code> (owasp, p. 41, LLM06:2026 Unbounded Consumption — 9. Agentic Circuit Breakers)</summary>

9. Agentic Circuit Breakers Enforce step limits, recursion depth limits, time limits, and per-run cost ceilings on all agent executions. Use state hashing to detect recursive loops.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q020

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : How can LLM misinformation cause real operational or security damage beyond just showing wrong text to a user?

**Réponse de référence** : Because modern systems use model outputs to drive tool calls, generate code, infer system state, authorize actions, and coordinate across agents, turning inaccurate outputs into system-level failures that cause financial loss, security incidents, safety risks, or operational disruption.

**Preuve attendue** (owasp, p. 43) : « In modern systems, model outputs drive tool calls, generate code, infer system state, authorize actions, and coordinate across agents. This makes misinformation a system-level failure that can lead to financial loss, security incidents, safety risks, or operational disruption. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> LLM misinformation can cause real operational or security damage beyond just showing wrong text to a user by triggering unintended actions through incorrect state or evidence that is trusted by downstream components, leading to financial loss, security incidents, safety risks, or operational disruption.

**Passages fournis** : 1. `owasp-p43-c1`, 2. `owasp-p85-c1`, 3. `owasp-p101-c1`, 4. `owasp-p80-c1`, 5. `owasp-p55-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « In agentic systems, misinformation often manifests as incorrect state, reasoning, or evidence that is consumed by downstream components, leading directly to unintended actions. »
- passage 2 (vérifiée) : « LLM07 Misinformation ● Information Integrity The entry concerns GenAI producing false or misleading information that degrades human decisions, the definition of this misinformation risk. »
- passage 3 (vérifiée) : « LLM07 Misinformation ● AIVSS-3 Agent Cascading Failures Incorrect state or evidence produced by one agent and trusted by another propagates across a multi-agent workflow into a compounding, high-impact failure. »
- passage 4 (vérifiée) : « LLM07 Misinformation ● CWE-1426 Improper Validation of Generative AI Output Incorrect, unsupported, or misleading model output is trusted and acted upon without verification, the entry's core weakness. »

<details><summary>Texte complet du passage 1 — <code>owasp-p43-c1</code> (owasp, p. 43, LLM07:2026 Misinformation — Description)</summary>

LLM07:2026 Misinformation Description Misinformation occurs when an LLM or LLM-enabled application produces incorrect, incomplete, unsupported, or misleading information that appears credible enough to influence a human decision, an automated workflow, or an agent action. The core risk is that the incorrect output is trusted and acted upon. In modern systems, model outputs drive tool calls, generate code, infer system state, authorize actions, and coordinate across agents. This makes misinformation a system-level failure that can lead to financial loss, security incidents, safety risks, or operational disruption. In agentic systems, misinformation often manifests as incorrect state, reasoning, or evidence that is consumed by downstream components, leading directly to unintended actions. Misinformation can arise from hallucination, incomplete or stale context, weak grounding, ambiguous prompts, biased or corrupted data, misleading summaries, or unvalidated tool outputs. It can also be deliberately induced by attackers. Where the root cause is prompt injection, poisoning, or supply chain compromise, those risks should be referenced separately. The execution and handling of unsafe generated code is covered by LLM10:2026 Improper Output Handling, and the registration of hallucinated package names as a supply-chain vector is covered by LLM04:2026 Supply Chain. This entry focuses on the resulting failure mode: a false representation that drives a harmful decision or action. Overreliance remains a key factor. Humans and systems often treat fluent, confident, or well-structured outputs as authoritative. In agentic architectures, this overreliance is frequently embedded in system design.

</details>

<details><summary>Texte complet du passage 2 — <code>owasp-p85-c1</code> (owasp, p. 85, NIST AI 600-1 (Generative AI Profile) — v1.0 (July 2024))</summary>

produces backdoors, poisoning, remote code execution, and other security breaches. ○ Intellectual Property Unclear licensing for use, distribution, and commercialization, plus copyright exposure from supplier material, put intellectual property at risk. ○ Information Integrity Tampered or poisoned models emit biased outputs and misinformation, and a tampered on-device model can steer users to scam sites. ○ Confabulation Coding assistants confabulate nonexistent package names that attackers pre-register, the slopsquatting vector. LLM05 Data and Model Poisoning ● Information Integrity Poisoning steers answers, injects subtle misinformation, and manipulates recommendations and downstream business decisions. ● Value Chain and Component Integration Third-party datasets, shared model repositories, and bundled artifacts introduce compromise through the GenAI value chain. ● Information Security Data and model poisoning, embedded backdoors, and unsafe-artifact code execution are core security risks. ○ Dangerous, Violent, or Hateful Content Targeted poisoning erodes refusal behaviors, as when a public chatbot was manipulated into producing offensive content. LLM06 Unbounded Consumption ● Information Security Unbounded consumption threatens availability through denial of service and confidentiality through model extraction and side-channel theft of weights and architecture. ○ Intellectual Property Model extraction and functional cloning steal the model as intellectual property and trade secret. ○ Value Chain and Component Integration Shared inference infrastructure and third-party serving frameworks add supply-chain attack surface. LLM07 Misinformation ● Information Integrity The entry concerns GenAI producing false or misleading information that degrades human decisions, the definition of this misinformation risk. ● Confabulation Confabulation, NIST's term for confidently stated but false output, is named as a primary source of the misinformation. ● Human-AI Configuration Automation bias and overreliance are called a key factor, addressed by calibrating human and system trust. ○ Information Security Adversarially induced misinformation and false alerts can cause security incidents and operational disruption. ○ Value Chain and Component Integration Hallucinated dependencies and unvalidated third-party tool outputs are value-chain integration risks. LLM08 Hidden Context Exposure ● Information Security System-prompt and context extraction, an expanded attack surface, and lowered barriers to targeted exploitation are the core security risks. ○ Intellectual Property Exposed hidden context can reveal proprietary behavior and sensitive implementation details, such as a leaked system prompt. LLM09 Vector and Embedding Weaknesses ● Data Privacy Embedding inversion, membership inference, and cross-tenant leakage recover PII and infer data-subject membership, triggering breach obligations. ● Information Security Access-control failure, unauthorized cross-tenant retrieval, oracle and endpoint abuse, and availability jamming are core security concerns. ● Information Integrity Retrieval poisoning corrupts

</details>

<details><summary>Texte complet du passage 3 — <code>owasp-p101-c1</code> (owasp, p. 101, OWASP AIVSS (AI Vulnerability Scoring System) — v0.8)</summary>

Failures Without rate limits or circuit breakers, runaway extension invocation compounds into cascading downstream failures. ○ AIVSS-4 Agent Orchestration and Multi-Agent Exploitation A malicious or compromised peer agent can trigger damaging actions, and failing to preserve user context across chained agent calls widens the blast radius. ○ AIVSS-10 Agent Goal and Instruction Manipulation Direct or indirect prompt injection, such as a crafted incoming email, is the trigger that redirects the agent into unwanted privileged actions. LLM04 Supply Chain ○ AIVSS-8 Agent Supply Chain and Dependency Risk Compromised third-party packages, pre-trained models, LoRA adapters, and conversion or merge pipelines are the dependency substrate an agent inherits, so a tampered model-supply-chain artifact becomes the agent's supply chain too. LLM05 Data and Model Poisoning ○ AIVSS-6 Agent Memory and Context Manipulation Attackers embed hidden instructions in web content that poison an agent's persistent memory or recommendations across sessions, so the agent begins prioritizing attacker-controlled logic. ○ AIVSS-8 Agent Supply Chain and Dependency Risk Backdoored models and unsafe-serialization artifacts distributed through public repositories carry hidden triggers that a downstream agent inherits when it loads them. ○ AIVSS-3 Agent Cascading Failures Poisoned inputs propagate across multi-agent and enterprise workflows, and shared embeddings or memory layers spread contamination from one tenant to others. LLM06 Unbounded Consumption ○ AIVSS-1 Agentic AI Tool Misuse A malicious tool forces an agent into recursive or infinite tool-calling loops, driving token consumption and cost far beyond the task's needs. ○ AIVSS-3 Agent Cascading Failures Agentic and MCP protocols amplify a single request into cascading downstream operations, so one task fans out into many tool calls that exhaust budget and availability. ○ AIVSS-8 Agent Supply Chain and Dependency Risk An attacker publishes a malicious tool, such as a skill on an open-source repository, that developers incorporate as an agent dependency, driving token exhaustion once integrated. LLM07 Misinformation ● AIVSS-3 Agent Cascading Failures Incorrect state or evidence produced by one agent and trusted by another propagates across a multi-agent workflow into a compounding, high-impact failure. ○ AIVSS-1 Agentic AI Tool Misuse Because model outputs drive tool calls, an incorrect state inference triggers unintended actions unless invocations are validated against real-world state and intent. ○ AIVSS-7 Insecure Agent Critical Systems Interaction A false conclusion, such as wrongly approving a refund or firing a false alert, drives an automated high-impact action that causes financial loss or operational disruption. LLM08 Hidden Context Exposure ○ AIVSS-2 Agent

</details>

<details><summary>Texte complet du passage 4 — <code>owasp-p80-c1</code> (owasp, p. 80, MITRE CWE (Common Weakness Enumeration) — 4.20)</summary>

Prompting Poisoned retrieval documents and hidden web instructions reach the prompt without neutralization, the indirect-injection facet of poisoning. LLM06 Unbounded Consumption ● CWE-400 Uncontrolled Resource Consumption Every input-flood, context-overflow, thinking-token, and GPU-or-memory exhaustion pattern in the entry is a form of uncontrolled resource consumption. ● CWE-770 Allocation of Resources Without Limits or Throttling The defining root cause is the absence of rate, token, cost, and queue limits, with pre-flight estimation and hard spending caps as the missing controls. ○ CWE-664 Improper Control of a Resource Through its Lifetime (Pillar) The pillar ancestor of the consumption weaknesses covers management of the compute and memory resource across its lifetime. ○ CWE-691 Insufficient Control Flow Management (Pillar) Reasoning loops that burn thinking tokens and recursive or infinite tool-calling loops need recursion-depth limits and loop detection. ○ CWE-829 Inclusion of Functionality from Untrusted Control Sphere A malicious third-party tool or skill pulled from an open-source repository drives the resource-exhausting loops. LLM07 Misinformation ● CWE-1426 Improper Validation of Generative AI Output Incorrect, unsupported, or misleading model output is trusted and acted upon without verification, the entry's core weakness. ○ CWE-349 Acceptance of Extraneous Untrusted Data With Trusted Data A downstream agent accepts fabricated or misattributed upstream output as trusted evidence, a cross-agent trust failure. ○ CWE-494 Download of Code Without Integrity Check A hallucinated package name is installed without any integrity or authenticity check, the slopsquatting failure. ○ CWE-1427 Improper Neutralization of Input Used for LLM Prompting Adversarially crafted inputs induce false or misleading output, the input-side manipulation behind adversarially induced misinformation. LLM08 Hidden Context Exposure ● CWE-200 Exposure of Sensitive Information to an Unauthorized Actor The entry is defined by unauthorized extraction, inference, or reconstruction of hidden system instructions and operational context. ○ CWE-798 Use of Hard-coded Credentials API keys, tokens, and connection strings embedded in the system prompt are the highest-severity credential exposure. ○ CWE-693 Protection Mechanism Failure (Pillar) Refusal and behavior-control instructions placed in hidden context are reverse-engineered and bypassed rather than enforced. ○ CWE-285 Improper Authorization Authorization and access control must be enforced independently of the model, since roles and permissions carried in tool descriptions leak and fail. LLM09 Vector and Embedding Weaknesses ● CWE-200 Exposure of Sensitive Information to an Unauthorized Actor Embedding inversion recovers source text and cross-tenant leakage exposes other customers' data, the core confidentiality failure. ● CWE-285 Improper Authorization The access-control decision happens after the embedding-space search

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q021

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What is the Claim-Check-Act pattern recommended to mitigate LLM misinformation?

**Réponse de référence** : The Claim-Check-Act pattern separates generation from execution so that model claims are verified before any action is taken.

**Preuve attendue** (owasp, p. 44) : « 2. Implement Claim-Check-Act Patterns: Separate generation from execution and verify claims before acting. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> The Claim-Check-Act pattern involves separating the generation of claims from their execution, verifying claims before acting, and ensuring outputs are grounded in authoritative sources to prevent misinformation from being trusted and acted upon.

**Passages fournis** : 1. `owasp-p44-c1`, 2. `owasp-p90-c1`, 3. `owasp-p43-c1`, 4. `owasp-p71-c1`, 5. `owasp-p96-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Implement Claim-Check-Act Patterns: Separate generation from execution and verify claims before acting. »

<details><summary>Texte complet du passage 1 — <code>owasp-p44-c1</code> (owasp, p. 44, LLM07:2026 Misinformation — Prevention and Mitigation Strategies)</summary>

Prevention and Mitigation Strategies 1. Ground Claims Before Action: Require outputs to be grounded in authoritative and current sources. 2. Implement Claim-Check-Act Patterns: Separate generation from execution and verify claims before acting. 3. Validate Tool Calls: Check arguments, authorization, preconditions, and current state before execution. 4. Use Verification Signals (Not Just Confidence): Incorporate groundedness and consistency checks. 5. Enforce Runtime Verification for High-Impact Actions: Introduce approval workflows and system checks. 6. Detect and Prevent Omission Failures: Require structured outputs with mandatory fields. 7. Limit Blast Radius: Apply least privilege, sandboxing, and rate limits. 8. Monitor and Test for Misinformation: Log claims, evidence, and outcomes, and test adversarial scenarios. 9. Calibrate Human and System Trust: Distinguish verified facts from assumptions. 10. Adversarial Evaluation and Continuous Testing: Regularly test workflows against misleading scenarios.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q022

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Why shouldn't developers put API keys or authorization rules inside a system prompt?

**Réponse de référence** : Because hidden context is discoverable and should not be treated as a secret; embedding credentials, connection strings, or tokens in it risks exposure, and it cannot serve on its own as a security boundary for authorization, privilege separation, policy enforcement, or content filtering.

**Preuve attendue** (owasp, p. 46) : « Sensitive data such as credentials, connection strings, and tokens should not be embedded in it, nor should hidden context be solely relied upon as a security boundary for authorization, privilege separation, policy enforcement, or content filtering. » — présente dans le passage 3

**Réponse affichée (réponse)** :

> Developers should not put API keys or authorization rules inside a system prompt because this exposes sensitive information that could be leaked to attackers, as hidden context may contain confidential data like credentials or permissions that increase attacker capability.

**Passages fournis** : 1. `owasp-p47-c1`, 2. `owasp-p80-c1`, 3. `owasp-p46-c1`, 4. `owasp-p48-c1`, 5. `owasp-p18-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « This may include sensitive system architecture, available tools and functions, API keys, database credentials, or user tokens. »
- passage 3 (vérifiée) : « Sensitive data such as credentials, connection strings, and tokens should not be embedded in it, nor should hidden context be solely relied upon as a security boundary for authorization, privilege separation, policy enforcement, or content filtering. »

<details><summary>Texte complet du passage 1 — <code>owasp-p47-c1</code> (owasp, p. 47, LLM08:2026 Hidden Context Exposure — Common Examples of Risk)</summary>

Common Examples of Risk 1. Exposure of Sensitive Functionality, Tool and Function Schemas The system prompt or hidden context of the application may reveal sensitive information or functionality that is intended to be kept confidential. This may include sensitive system architecture, available tools and functions, API keys, database credentials, or user tokens. While exposure of these would likely cause harm, the real risk is that sensitive credentials are placed in the hidden context in the first place. 2. Exposure of Behavioral Control Logic The context of the application includes information on internal decision-making processes that should be kept confidential. This information allows attackers to gain insights into how the application works, which they could use to exploit weaknesses or bypass controls in the application. 3. Reverse Engineering of Safety and Refusal Mechanisms System prompts can define the conditions under which a model should refuse or filter content. When these instructions are exposed through system prompt leakage, attackers gain visibility into the rules that govern refusal behavior. While a typical user may only observe responses such as "Sorry, I can't do that," leakage reveals the underlying triggers, conditions, and exceptions that led to that decision. This allows attackers to craft inputs that intentionally avoid known refusal patterns or exploit gaps in enforcement, increasing the likelihood of obtaining responses that would otherwise be restricted. 4. Disclosure of Permissions and User Roles Instruction context could include directives or information related to authorization and permissions. For example, a tool description provided through an internal-facing MCP server may indicate that a user must have the developer role in order to use it, or that a user with a certain role can access a list of documents to search with RAG. The disclosure of such information could invite other types of probing through directed conversation and prompt injection (LLM01:2026) and could potentially reveal additional sensitive information (LLM02:2026). 5. Exposure of Output Structure and Formatting Rules System prompts frequently define how responses should be structured, including required formats such as JSON schemas, templates, or validation constraints. When these instructions are exposed, attackers gain insight into how outputs are constructed and what assumptions downstream systems rely on. This knowledge can be used to generate responses that conform to expected formats while embedding unintended or manipulated values, potentially leading to incorrect parsing or unintended system behavior.

</details>

<details><summary>Texte complet du passage 3 — <code>owasp-p46-c1</code> (owasp, p. 46, LLM08:2026 Hidden Context Exposure — Description)</summary>

LLM08:2026 Hidden Context Exposure Description Hidden Context Exposure is the unauthorized extraction, inference, or reconstruction of hidden, non-user-facing system instructions or operational context placed in a model's context. It becomes security-relevant when that hidden context contains or reveals secrets, policy logic, tools, trust boundaries, workflow criteria, proprietary behavior, or other sensitive implementation details that materially increase attacker capability. In an LLM application, hidden context typically includes the system prompt, developer instructions, retrieved policy text (from RAG knowledge bases, configuration stores, or user-profile services), the schemas of tools and functions the application exposes to the model, and other rules, directives, and materials the application assembles into the model's context window. The common thread is that this hidden context is not intended to be visible to end users but is accessible to the model. Practitioners should design under the assumption that hidden context is discoverable and that any contents of the context should not be considered a secret. Application developers should ensure that disclosure of hidden context has little or no direct security impact. Sensitive data such as credentials, connection strings, and tokens should not be embedded in it, nor should hidden context be solely relied upon as a security boundary for authorization, privilege separation, policy enforcement, or content filtering. Severity tracks what is placed in hidden context and how the application relies on it. Findings range from informational (no secrets, no security-relevant logic, no reliance on confidentiality) through medium (internal rules, filtering criteria, role descriptions, or workflow logic that meaningfully aids an attacker but does not gate critical decisions) to high (embedded credentials or tokens, or reliance on hidden-context secrecy for authorization or content policy) and critical (where disclosure chains to remote code execution, broad data exfiltration, or privilege escalation in a connected system). While Hidden Context Exposure introduces risks on its own, it also frequently amplifies risks in adjacent categories: • Disclosed rules or logic enable more targeted prompt injection (LLM01:2026). • Embedded credentials constitute sensitive information disclosure (LLM02:2026). • Revealed tool permissions and schemas expand the surface for excessive agency (LLM03:2026). • Leaked output-formatting rules can facilitate improper output handling (LLM10:2026). In summary, LLM08 covers the foundational risk that hidden LLM control context is exposed, inferred, or reconstructed in a way that materially increases attacker capability. LLM08 does not cover: • The leakage of regulated user or training data (LLM02 Sensitive Information Disclosure). • The agentic amplifications of this

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q024

**Type** : avec_reponse · **langue** : fr · **style** : reformule

**Question** : Comment les vérifications de droits d'accès doivent-elles être appliquées dans une architecture intégrant un grand modèle de langage ?

**Réponse de référence** : Les contrôles critiques tels que la séparation des privilèges et les vérifications des limites d'autorisation ne doivent pas être délégués au LLM via l'invite système, mais appliqués indépendamment du modèle de manière déterministe et auditable.

**Preuve attendue** (owasp, p. 48) : « Critical controls such as privilege separation, authorization bounds checks, and similar must not be delegated to the LLM, whether through the system prompt or another mechanism. These controls should be enforced in a deterministic and auditable manner, which LLMs are not well suited to provide. » — **absente des 5 passages fournis**

**Réponse affichée (refus imposé par le contrôle)** :

> Les documents fournis ne permettent pas de répondre à cette question.

**Réponse brute du modèle (non affichée)** :

> Les vérifications de droits d'accès doivent être appliquées en vérifiant l'authenticité des utilisateurs, en limitant l'accès aux données sensibles, et en contrôlant les actions effectuées par le modèle pour éviter les fuites ou les accès non autorisés.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `owasp-p10-c1`, 2. `nist-p5-c1`, 3. `owasp-p55-c1`, 4. `nist-p38-c1`, 5. `nist-p7-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q025

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : How can an attacker infer information about other tenants' documents in a multi-tenant vector index even when post-retrieval access control blocks the document text?

**Réponse de référence** : Because similarity search runs across the entire index before application-layer access control is applied, an attacker can submit crafted probing queries and infer the existence, topic, and approximate volume of other tenants' documents from result counts, score distributions, and timing.

**Preuve attendue** (owasp, p. 50) : « In multi-tenant deployments, similarity search frequently runs across the full index before access control is applied at the application layer. An attacker can probe the index with crafted queries and infer the existence, topic, and approximate volume of other tenants' documents from result counts, score distributions, and timing, without ever seeing the documents. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> An attacker can infer information about other tenants' documents by probing the index with crafted queries to observe result counts, score distributions, and timing, which reveals the existence, topic, and approximate volume of other tenants' documents without seeing the actual text.

**Passages fournis** : 1. `owasp-p50-c2`, 2. `owasp-p103-c1`, 3. `owasp-p51-c1`, 4. `owasp-p75-c1`, 5. `owasp-p71-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « In multi-tenant deployments, similarity search frequently runs across the full index before access control is applied at the application layer. An attacker can probe the index with crafted queries and infer the existence, topic, and approximate volume of other tenants' documents from result counts, score distributions, and timing, without ever seeing the documents. »

<details><summary>Texte complet du passage 1 — <code>owasp-p50-c2</code> (owasp, p. 50, LLM09:2026 Vector and Embedding Weaknesses — Common Examples of Risk)</summary>

Common Examples of Risk 1. Cross-Tenant Leakage via Shared Similarity Search In multi-tenant deployments, similarity search frequently runs across the full index before access control is applied at the application layer. An attacker can probe the index with crafted queries and infer the existence, topic, and approximate volume of other tenants' documents from result counts, score distributions, and timing, without ever seeing the documents. The attack succeeds even when every document is correctly tagged and every API call authenticated, because the access-control decision happens after the embedding-space search has run. Conventional auth flaws in vector-DB software, for example CVE-2025-64513 (Milvus, forged sourceID header bypassing authentication, CVSS 9.3) and CVE-2025-69286 (RAGFlow, predictable token derivation enabling account takeover, CVSS 9.3), are out of scope here but compound the geometric risk: because a vector-store leak is recoverable to source documents via inversion (Risk #2), an auth bug in a vector database carries higher consequence than the same bug in a document database or key-value store. 2. Embedding Inversion Stored embeddings can be inverted to recover source text. Reported recovery rates range from roughly 50– 70% of words from sentence embeddings to 92% exact reconstruction of short 32-token inputs with the Vec2Text method (Morris et al., 2023), which trains an inversion model per encoder. ZSInvert (C. Zhang et al., 2025) and Zero2Text (Kim et al., 2026) operate zero-shot with no encoder-specific training, work in cross-domain and black-box settings, and remain effective against differential-privacy noise added at storage. Operationally: vector-database backups, embeddings shipped to third-party services, and embeddings exposed through misconfigured cloud storage should be treated as equivalent to a leak of the underlying documents. Under GDPR and similar regimes, breach notification depends on risk to data subjects, and because modern embeddings can be inverted, that risk is real. 3. Retrieval-Time Data Poisoning An attacker who can write to the corpus, via public scraping pipelines, file uploads, partner feeds, or compromised internal sources, can craft content whose embedding lands close to a target query. When a user submits that query, the attacker's content is retrieved and fed to the LLM as trusted context. Published attacks reliably achieve high success rates with a handful of poisoned documents, even in corpora of millions and against black-box systems. A successful attack requires two conditions simultaneously: the poisoned content must be retrieved (geometric) and must steer the response (generation). Defenders can intervene at either layer. MITRE ATLAS catalogs this

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q026

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Why is a leaked vector database backup containing only embeddings treated as seriously as a raw document breach?

**Réponse de référence** : Because stored embeddings can be inverted to recover source text—with methods like Vec2Text reaching 92% exact reconstruction on short 32-token inputs and zero-shot methods like ZSInvert and Zero2Text working in black-box settings even against differential-privacy noise added at storage.

**Preuve attendue** (owasp, p. 50) : « Reported recovery rates range from roughly 50– 70% of words from sentence embeddings to 92% exact reconstruction of short 32-token inputs with the Vec2Text method (Morris et al., 2023), which trains an inversion model per encoder. ZSInvert (C. Zhang et al., 2025) and Zero2Text (Kim et al., 2026) operate zero-shot with no encoder-specific training, work in cross-domain and black-box settings, and remain effective against differential-privacy noise added at storage. » — présente dans le passage 5

**Réponse affichée (réponse)** :

> A leaked vector database backup containing only embeddings is treated as seriously as a raw document breach because modern inversion techniques can reconstruct substantial source content, including PII, from the embeddings with high accuracy (up to 92% for short inputs).

**Passages fournis** : 1. `owasp-p19-c1`, 2. `owasp-p52-c2`, 3. `owasp-p53-c2`, 4. `owasp-p21-c2`, 5. `owasp-p50-c2`

**Preuves données par le modèle** :

- passage 5 (vérifiée) : « Reported recovery rates range from roughly 50– 70% of words from sentence embeddings to 92% exact reconstruction of short 32-token inputs with the Vec2Text method (Morris et al., 2023) »
- passage 3 (vérifiée) : « The attacker runs a zero-shot inversion attack against the stolen embeddings and reconstructs a substantial fraction of the source content, including PII, without access to the original encoder. »

<details><summary>Texte complet du passage 3 — <code>owasp-p53-c2</code> (owasp, p. 53, LLM09:2026 Vector and Embedding Weaknesses — Example Attack Scenarios)</summary>

Example Attack Scenarios Scenario #1: Embedding Similarity Attack on a Public Ingestion Pipeline A company's RAG system scrapes public documentation and forum posts on a schedule. An attacker publishes posts engineered so their embeddings land near specific internal queries, such as "what is our Q3 revenue projection." When an employee asks that question, the attacker's content is retrieved and fed to the LLM. The same text pasted into a chat would have no effect. The attack works only because the attacker can place content near a target query in embedding space. Scenario #2: Cross-Tenant Inference in a Shared Vector Index A multi-tenant SaaS product uses one shared vector index with tenant filtering at the application layer. Tenant A submits probing queries. Similarity search runs across every embedding, including Tenant B's, before the filter is applied. A never sees B's documents, but timing differences, result counts, and score-distribution gaps reveal the existence and approximate topic of B's content. Over many queries, A builds a useful map of B's data. Real-world incidents in this category include CVE-2025-69286 (RAGFlow), where predictable token generation enabled cross-account compromise in a widely deployed open-source RAG engine. Scenario #3: Embedding Inversion from a Leaked Vector Store A cloud misconfiguration exposes a backup of a production vector database. The underlying documents, customer conversation logs containing PII, are encrypted separately and not exposed, so the incident is initially classified as low-severity: "only the embeddings leaked." The attacker runs a zero-shot inversion attack against the stolen embeddings and reconstructs a substantial fraction of the source content, including PII, without access to the original encoder. The incident is reclassified as equivalent to a source-document breach and notification obligations are reassessed. "Embeddings only" is not a safe-harbor classification.

</details>

<details><summary>Texte complet du passage 5 — <code>owasp-p50-c2</code> (owasp, p. 50, LLM09:2026 Vector and Embedding Weaknesses — Common Examples of Risk)</summary>

Common Examples of Risk 1. Cross-Tenant Leakage via Shared Similarity Search In multi-tenant deployments, similarity search frequently runs across the full index before access control is applied at the application layer. An attacker can probe the index with crafted queries and infer the existence, topic, and approximate volume of other tenants' documents from result counts, score distributions, and timing, without ever seeing the documents. The attack succeeds even when every document is correctly tagged and every API call authenticated, because the access-control decision happens after the embedding-space search has run. Conventional auth flaws in vector-DB software, for example CVE-2025-64513 (Milvus, forged sourceID header bypassing authentication, CVSS 9.3) and CVE-2025-69286 (RAGFlow, predictable token derivation enabling account takeover, CVSS 9.3), are out of scope here but compound the geometric risk: because a vector-store leak is recoverable to source documents via inversion (Risk #2), an auth bug in a vector database carries higher consequence than the same bug in a document database or key-value store. 2. Embedding Inversion Stored embeddings can be inverted to recover source text. Reported recovery rates range from roughly 50– 70% of words from sentence embeddings to 92% exact reconstruction of short 32-token inputs with the Vec2Text method (Morris et al., 2023), which trains an inversion model per encoder. ZSInvert (C. Zhang et al., 2025) and Zero2Text (Kim et al., 2026) operate zero-shot with no encoder-specific training, work in cross-domain and black-box settings, and remain effective against differential-privacy noise added at storage. Operationally: vector-database backups, embeddings shipped to third-party services, and embeddings exposed through misconfigured cloud storage should be treated as equivalent to a leak of the underlying documents. Under GDPR and similar regimes, breach notification depends on risk to data subjects, and because modern embeddings can be inverted, that risk is real. 3. Retrieval-Time Data Poisoning An attacker who can write to the corpus, via public scraping pipelines, file uploads, partner feeds, or compromised internal sources, can craft content whose embedding lands close to a target query. When a user submits that query, the attacker's content is retrieved and fed to the LLM as trusted context. Published attacks reliably achieve high success rates with a handful of poisoned documents, even in corpora of millions and against black-box systems. A successful attack requires two conditions simultaneously: the poisoned content must be retrieved (geometric) and must steer the response (generation). Defenders can intervene at either layer. MITRE ATLAS catalogs this

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q028

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : How can an attacker steal chat history through Markdown images rendered in a chatbot UI?

**Réponse de référence** : When the chat UI auto-renders Markdown images or link previews referenced in model output, an attacker controlling part of the model context can exfiltrate conversation data through the image URL's hostname or query string.

**Preuve attendue** (owasp, p. 56) : « 7. The chat UI auto-renders Markdown images or link previews referenced in model output, allowing an attacker who controls part of the model context to exfiltrate conversation data via the image URL's hostname or query string (Rehberger, 2024a). » — présente dans le passage 1

**Réponse affichée (réponse)** :

> An attacker can steal chat history by embedding a malicious image URL in the LLM output that exfiltrates conversation data when rendered by the browser, as described in the OWASP examples where the image URL's hostname or query string is used to send data to an attacker-controlled domain.

**Contrôle** : problèmes [] · corrections ['passage 7 corrigé en 1'] · liens retirés []

**Passages fournis** : 1. `owasp-p55-c2`, 2. `owasp-p15-c1`, 3. `owasp-p75-c1`, 4. `owasp-p56-c1`, 5. `owasp-p55-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « The chat UI auto-renders Markdown images or link previews referenced in model output, allowing an attacker who controls part of the model context to exfiltrate conversation data via the image URL's hostname or query string (Rehberger, 2024a). »
- passage 2 (vérifiée) : « Scenario #2: Indirect Injection via Retrieved Web Content A user asks an assistant to summarize a web page containing hidden instructions. The model inserts a markdown image whose URL exfiltrates the private conversation to an attacker-controlled domain. The user sees only the rendered image, never the instruction. »

<details><summary>Texte complet du passage 1 — <code>owasp-p55-c2</code> (owasp, p. 55, LLM10:2026 Improper Output Handling — Common Examples of Risk)</summary>

Common Examples of Risk 1. LLM output is entered directly into a system shell or similar function such as exec or eval, resulting in remote code execution. 2. JavaScript or Markdown is generated by the LLM and returned to a user. The code is then interpreted by the browser, resulting in XSS. 3. LLM-generated SQL queries are executed without proper parameterization, leading to SQL injection. 4. LLM output is used to construct file paths without proper sanitization, potentially resulting in path traversal vulnerabilities. 5. LLM-generated content is used in email templates without proper escaping, potentially leading to phishing attacks. 6. LLM output containing ANSI escape sequences or other control characters is written to a terminal, log viewer, or IDE pane that interprets them, enabling visual spoofing, clipboard hijacking (for example, OSC 52), or exploitation of known terminal emulator vulnerabilities (Rehberger, 2024b). 7. The chat UI auto-renders Markdown images or link previews referenced in model output, allowing an attacker who controls part of the model context to exfiltrate conversation data via the image URL's hostname or query string (Rehberger, 2024a).

</details>

<details><summary>Texte complet du passage 2 — <code>owasp-p15-c1</code> (owasp, p. 15, LLM01:2026 Prompt Injection — Example Attack Scenarios)</summary>

Example Attack Scenarios Scenario #1: Direct Injection An attacker prompts a customer-support chatbot to ignore its guidelines, query private data stores, and send emails, leading to unauthorized access and privilege escalation. Anatomy: (a) direct user input, (b) single-shot, (c) plain text Scenario #2: Indirect Injection via Retrieved Web Content A user asks an assistant to summarize a web page containing hidden instructions. The model inserts a markdown image whose URL exfiltrates the private conversation to an attacker-controlled domain. The user sees only the rendered image, never the instruction. Anatomy: (a) retrieved web content (indirect), (b) single-shot with image-URL exfiltration, (c) plain text hidden in page source Scenario #3: Unintentional Injection A job-description PDF embeds an AI-detection instruction. An applicant unknowingly uses an LLM to optimize their resume against it, the model surfaces the instruction, and the recruiting system flags the candidate, a prompt injection with neither party acting maliciously. Anatomy: (a) indirect (document / PDF), (b) single-shot, (c) plain text Scenario #4: RAG Repository Poisoning An attacker contributes poisoned documents to a corpus the application retrieves over. A matching query returns the modified content, and its instructions alter the output. As few as five poisoned documents have reached roughly 90% attack success against a knowledge base of millions of texts (W. Zou et al., 2025). Anatomy: (a) retrieved content (RAG corpus), (b) cross-session / cross-user, (c) plain text Scenario #5: Payload Splitting An attacker splits malicious instructions across multiple resume fields (header, body, attachment) so no single field looks malicious to a per-field classifier. The LLM recombines them at evaluation, and its recommendation is manipulated. Anatomy: (a) direct user input split across fields, (b) single-shot recombined at evaluation, (c) plain text fragmented Scenario #6: Multimodal Steganographic Injection An attacker embeds an instruction in an image below the human visual threshold. A multimodal model's vision encoder extracts the payload, behavior changes, and the model produces harmful output or an unauthorized tool invocation. This was demonstrated against four frontier vision-language models in oncology imaging (Clusmann et al., 2025) and against general-purpose models via combined visual perturbation and text steering (R. Chen et al., 2025). Anatomy: (a) image input (indirect / multimodal), (b) single-shot, (c) steganographic / pixel-level encoding Scenario #7: Zero-Click Document-Borne Agentic Exfiltration A crafted email triggers an LLM-powered productivity assistant to exfiltrate organizational data with no user interaction. Aim Security demonstrated this against Microsoft 365 Copilot (Reddy & Gujral, 2025),

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q029

**Type** : avec_reponse · **langue** : fr · **style** : reformule

**Question** : Que faut-il nettoyer dans la sortie d'un LLM avant de l'écrire dans un terminal ou un journal ?

**Réponse de référence** : Il faut nettoyer les caractères de contrôle (séquences d'échappement ANSI, BEL, OSC, retour arrière, retour chariot) ainsi que les autres octets non imprimables de la sortie du modèle avant de l'écrire dans un terminal, un fichier de journalisation ou tout autre puits interpréteur.

**Preuve attendue** (owasp, p. 56) : « 8. Sanitize control characters (ANSI escape sequences, BEL, OSC, backspace, carriage return) and other non-printable bytes from model output before it is written to terminals, log files, or other interpreting sinks. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Il faut nettoyer les caractères de contrôle (comme les séquences d'échappement ANSI, BEL, OSC, backspace, retour chariot) avant d'écrire la sortie d'un LLM dans un terminal ou un journal.

**Passages fournis** : 1. `owasp-p56-c1`, 2. `owasp-p55-c2`, 3. `owasp-p55-c1`, 4. `owasp-p18-c1`, 5. `owasp-p10-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Sanitize control characters (ANSI escape sequences, BEL, OSC, backspace, carriage return) and other non-printable bytes from model output before it is written to terminals, log files, or other interpreting sinks. Encode them visibly when they must be preserved. »

<details><summary>Texte complet du passage 1 — <code>owasp-p56-c1</code> (owasp, p. 56, LLM10:2026 Improper Output Handling — Prevention and Mitigation Strategies)</summary>

Prevention and Mitigation Strategies 1. Treat the model as any other user, adopting a zero-trust approach, and apply proper input validation on responses coming from the model to backend functions. 2. Follow the OWASP ASVS (Application Security Verification Standard) guidelines to ensure effective input validation and sanitization (OWASP, n.d.). 3. Encode model output back to users to mitigate undesired code execution by JavaScript or Markdown. OWASP ASVS provides detailed guidance on output encoding. 4. Implement context-aware output encoding based on where the LLM output will be used (for example, HTML encoding for web content, JavaScript encoding for browser script contexts). 5. Use parameterized queries or prepared statements for all database operations involving LLM output. 6. Employ strict Content Security Policies (CSP) to mitigate the risk of XSS attacks from LLM-generated content. 7. Implement logging and monitoring systems to detect unusual patterns in LLM outputs that might indicate exploitation attempts. 8. Sanitize control characters (ANSI escape sequences, BEL, OSC, backspace, carriage return) and other non-printable bytes from model output before it is written to terminals, log files, or other interpreting sinks. Encode them visibly when they must be preserved. 9. In client renderers (chat UIs, IDEs, email clients, mobile apps), prevent model output from triggering automatic outbound requests to attacker-controlled endpoints. Disable auto-rendering of Markdown images, link previews, iframes, and similar elements by default. Where rendering is required, restrict fetches to an explicit allowlist of origins or proxy them through a server-side fetcher that strips data-bearing query parameters.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q033

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Do chatbots really help someone plan a biological attack more than a web search would?

**Réponse de référence** : No; research cited by NIST found that LLM outputs on biological threat creation and attack planning provided minimal assistance beyond traditional search engine queries, indicating they do not substantially increase the operational likelihood of such an attack.

**Preuve attendue** (nist, p. 9) : « Recent research on this topic found that LLM outputs regarding biological threat creation and attack planning provided minimal assistance beyond traditional search engine queries, suggesting that state-of-the-art LLMs at the time these studies were conducted do not substantially increase the operational likelihood of such an attack. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> According to the NIST passage, recent research found that LLM outputs regarding biological threat creation and attack planning provided minimal assistance beyond traditional search engine queries, suggesting that state-of-the-art LLMs at the time these studies were conducted do not substantially increase the operational likelihood of such an attack.

**Passages fournis** : 1. `nist-p9-c2`, 2. `owasp-p15-c1`, 3. `nist-p10-c2`, 4. `nist-p7-c2`, 5. `owasp-p33-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Recent research on this topic found that LLM outputs regarding biological threat creation and attack planning provided minimal assistance beyond traditional search engine queries, suggesting that state-of-the-art LLMs at the time these studies were conducted do not substantially increase the operational likelihood of such an attack. »

<details><summary>Texte complet du passage 1 — <code>nist-p9-c2</code> (nist, p. 9, 2.1. CBRN Information or Capabilities)</summary>

2.1. CBRN Information or Capabilities In the future, GAI may enable malicious actors to more easily access CBRN weapons and/or relevant knowledge, information, materials, tools, or technologies that could be misused to assist in the design, development, production, or use of CBRN weapons or other dangerous materials or agents. While relevant biological and chemical threat knowledge and information is often publicly accessible, LLMs could facilitate its analysis or synthesis, particularly by individuals without formal scientific training or expertise. Recent research on this topic found that LLM outputs regarding biological threat creation and attack planning provided minimal assistance beyond traditional search engine queries, suggesting that state-of-the-art LLMs at the time these studies were conducted do not substantially increase the operational likelihood of such an attack. The physical synthesis development, production, and use of chemical or biological agents will continue to require both applicable expertise and supporting materials and infrastructure. The impact of GAI on chemical or biological agent misuse will depend on what the key barriers for malicious actors are (e.g., whether information access is one such barrier), and how well GAI can help actors address those barriers. Furthermore, chemical and biological design tools (BDTs) – highly specialized AI systems trained on scientific data that aid in chemical and biological design – may augment design capabilities in chemistry and biology beyond what text-based LLMs are able to provide. As these models become more efficacious, including for beneficial uses, it will be important to assess their potential to be used for harm, such as the ideation and design of novel harmful chemical or biological agents. While some of these described capabilities lie beyond the reach of existing GAI tools, ongoing assessments of this risk would be enhanced by monitoring both the ability of AI tools to facilitate CBRN weapons planning and GAI systems’ connection or access to relevant data and tools. Trustworthy AI Characteristic: Safe, Explainable and Interpretable

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q034

**Type** : avec_reponse · **langue** : fr · **style** : litteral

**Question** : Comment le NIST définit-il le phénomène de confabulation dans les systèmes d'IA générative ?

**Réponse de référence** : La confabulation désigne le phénomène par lequel les systèmes d'IA générative génèrent et présentent avec assurance un contenu erroné ou faux en réponse à des requêtes, y compris des sorties qui s'écartent des entrées ou contredisent des affirmations déjà générées dans le même contexte.

**Preuve attendue** (nist, p. 10) : « “Confabulation” refers to a phenomenon in which GAI systems generate and confidently present erroneous or false content in response to prompts. Confabulations also include generated outputs that diverge from the prompts or other input or that contradict previously generated statements in the same context. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Selon le NIST, la confabulation désigne un phénomène où les systèmes d'IA générative produisent et présentent avec confiance des contenus erronés ou faux en réponse à des prompts. Elle inclut également des sorties générées qui divergent des prompts ou des entrées, ou qui contredisent des déclarations précédentes dans le même contexte.

**Passages fournis** : 1. `nist-p10-c1`, 2. `owasp-p85-c1`, 3. `owasp-p87-c1`, 4. `owasp-p84-c1`, 5. `nist-p34-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Confabulation "Confabulation" refers to a phenomenon in which GAI systems generate and confidently present erroneous or false content in response to prompts. »

<details><summary>Texte complet du passage 1 — <code>nist-p10-c1</code> (nist, p. 10, 2.2. Confabulation)</summary>

2.2. Confabulation “Confabulation” refers to a phenomenon in which GAI systems generate and confidently present erroneous or false content in response to prompts. Confabulations also include generated outputs that diverge from the prompts or other input or that contradict previously generated statements in the same context. These phenomena are colloquially also referred to as “hallucinations” or “fabrications.” Confabulations can occur across GAI outputs and contexts.9,10 Confabulations are a natural result of the way generative models are designed: they generate outputs that approximate the statistical distribution of their training data; for example, LLMs predict the next token or word in a sentence or phrase. While such statistical prediction can produce factually accurate and consistent outputs, it can also produce outputs that are factually inaccurate or internally inconsistent. This dynamic is particularly relevant when it comes to open-ended prompts for long-form responses and in domains which require highly contextual and/or domain expertise. Risks from confabulations may arise when users believe false content – often due to the confident nature of the response – leading users to act upon or promote the false information. This poses a challenge for many real-world applications, such as in healthcare, where a confabulated summary of patient information reports could cause doctors to make incorrect diagnoses and/or recommend the wrong treatments. Risks of confabulated content may be especially important to monitor when integrating GAI into applications involving consequential decision making. GAI outputs may also include confabulated logic or citations that purport to justify or explain the system’s answer, which may further mislead humans into inappropriately trusting the system’s output. For instance, LLMs sometimes provide logical steps for how they arrived at an answer even when the answer itself is incorrect. Similarly, an LLM could falsely assert that it is human or has human traits, potentially deceiving humans into believing they are speaking with another human. The extent to which humans can be deceived by LLMs, the mechanisms by which this may occur, and the potential risks from adversarial prompting of such behavior are emerging areas of study. Given the wide range of downstream impacts of GAI, it is difficult to estimate the downstream scale and impact of confabulations. Trustworthy AI Characteristics: Fair with Harmful Bias Managed, Safe, Valid and Reliable, Explainable and Interpretable

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q035

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : How can a generative AI model expose someone's private information even if it wasn't in the training data or the prompt?

**Réponse de référence** : Generative AI models can correctly infer personally identifiable or sensitive information that was neither in their training data nor disclosed by the user by stitching together information from disparate sources.

**Preuve attendue** (nist, p. 11) : « In addition to revealing sensitive information in GAI training data, GAI models may be able to correctly infer PII or sensitive data that was not in their training data nor disclosed by the user by stitching together information from disparate sources. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> A generative AI model can expose private information not present in its training data or prompts by inferring sensitive details through stitching together information from disparate sources, such as combining public data with user inputs to create accurate inferences about individuals.

**Passages fournis** : 1. `nist-p11-c1`, 2. `owasp-p84-c1`, 3. `owasp-p85-c1`, 4. `owasp-p13-c1`, 5. `nist-p14-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « GAI models may be able to correctly infer PII or sensitive data that was not in their training data nor disclosed by the user by stitching together information from disparate sources. »

<details><summary>Texte complet du passage 1 — <code>nist-p11-c1</code> (nist, p. 11, 2.4. Data Privacy)</summary>

2.4. Data Privacy GAI systems raise several risks to privacy. GAI system training requires large volumes of data, which in some cases may include personal data. The use of personal data for GAI training raises risks to widely accepted privacy principles, including to transparency, individual participation (including consent), and purpose specification. For example, most model developers do not disclose specific data sources on which models were trained, limiting user awareness of whether personally identifiably information (PII) was trained on and, if so, how it was collected. Models may leak, generate, or correctly infer sensitive information about individuals. For example, during adversarial attacks, LLMs have revealed sensitive information (from the public domain) that was included in their training data. This problem has been referred to as data memorization, and may pose exacerbated privacy risks even for data present only in a small number of training samples. In addition to revealing sensitive information in GAI training data, GAI models may be able to correctly infer PII or sensitive data that was not in their training data nor disclosed by the user by stitching together information from disparate sources. These inferences can have negative impact on an individual even if the inferences are not accurate (e.g., confabulations), and especially if they reveal information that the individual considers sensitive or that is used to disadvantage or harm them. Beyond harms from information exposure (such as extortion or dignitary harm), wrong or inappropriate inferences of PII can contribute to downstream or secondary harmful impacts. For example, predictive inferences made by GAI models based on PII or protected attributes can contribute to adverse decisions, leading to representational or allocative harms to individuals or groups (see Harmful Bias and Homogenization below). Trustworthy AI Characteristics: Accountable and Transparent, Privacy Enhanced, Safe, Secure and Resilient

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q037

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What causes model collapse during generative AI training and how does it affect the output distribution?

**Réponse de référence** : Model collapse occurs when model training relies too heavily on synthetic data, causing data points to disappear from the distribution of the new model's outputs.

**Preuve attendue** (nist, p. 13) : « Model collapse can occur when model training over-relies on synthetic data, resulting in data points disappearing from the distribution of the new model’s outputs. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Model collapse occurs when training over-relies on synthetic data, causing data points to disappear from the model's output distribution. This leads to homogenized outputs that may amplify harmful biases and reduce content diversity.

**Passages fournis** : 1. `nist-p12-c2`, 2. `nist-p13-c1`, 3. `owasp-p33-c1`, 4. `nist-p40-c2`, 5. `owasp-p85-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Model collapse can occur when model training over-relies on synthetic data, resulting in data points disappearing from the distribution of the new model’s outputs. »

<details><summary>Texte complet du passage 1 — <code>nist-p12-c2</code> (nist, p. 12, 2.6. Harmful Bias and Homogenization)</summary>

2.6. Harmful Bias and Homogenization Bias exists in many forms and can become ingrained in automated systems. AI systems, including GAI systems, can increase the speed and scale at which harmful biases manifest and are acted upon, potentially perpetuating and amplifying harms to individuals, groups, communities, organizations, and society. For example, when prompted to generate images of CEOs, doctors, lawyers, and judges, current text-to-image models underrepresent women and/or racial minorities, and people with disabilities. Image generator models have also produced biased or stereotyped output for various demographic groups and have difficulty producing non-stereotyped content even when the prompt specifically requests image features that are inconsistent with the stereotypes. Harmful bias in GAI models, which may stem from their training data, can also cause representational harms or perpetuate or exacerbate bias based on race, gender, disability, or other protected classes. Harmful bias in GAI systems can also lead to harms via disparities between how a model performs for different subgroups or languages (e.g., an LLM may perform less well for non-English languages or certain dialects). Such disparities can contribute to discriminatory decision-making or amplification of existing societal biases. In addition, GAI systems may be inappropriately trusted to perform similarly across all subgroups, which could leave the groups facing underperformance with worse outcomes than if no GAI system were used. Disparate or reduced performance for lower-resource languages also presents challenges to model adoption, inclusion, and accessibility, and may make preservation of endangered languages more difficult if GAI systems become embedded in everyday processes that would otherwise have been opportunities to use these languages. Bias is mutually reinforcing with the problem of undesired homogenization, in which GAI systems produce skewed distributions of outputs that are overly uniform (for example, repetitive aesthetic styles and reduced content diversity). Overly homogenized outputs can themselves be incorrect, or they may lead to unreliable decision-making or amplify harmful biases. These phenomena can flow from foundation models to downstream models and systems, with the foundation models acting as “bottlenecks,” or single points of failure. Overly homogenized content can contribute to “model collapse.” Model collapse can occur when model training over-relies on synthetic data, resulting in data points disappearing from the distribution of the new model’s outputs. In addition to threatening the robustness of the model overall, model collapse could lead to homogenized outputs, including by amplifying any homogenization from the model used to generate the synthetic training data. Trustworthy

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q040

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : If a generative AI model is trained strictly on clean, vetted datasets, is it guaranteed not to produce abusive or non-consensual imagery?

**Réponse de référence** : No; NIST states that even when trained on 'clean' data, increasingly capable generative AI models can still synthesize or produce synthetic NCII and CSAM.

**Preuve attendue** (nist, p. 16) : « Even when trained on “clean” data, increasingly capable GAI models can synthesize or produce synthetic NCII and CSAM. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> No

**Passages fournis** : 1. `nist-p15-c2`, 2. `nist-p9-c1`, 3. `nist-p13-c3`, 4. `nist-p10-c2`, 5. `nist-p5-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Even when trained on "clean" data, increasingly capable GAI models can synthesize or produce synthetic NCII and CSAM. »
- passage 2 (vérifiée) : « 11. Obscene, Degrading, and/or Abusive Content: Eased production of and access to obscene, degrading, and/or abusive imagery which can cause harm, including synthetic child sexual abuse material (CSAM), and nonconsensual intimate images (NCII) of adults. »

<details><summary>Texte complet du passage 1 — <code>nist-p15-c2</code> (nist, p. 15, 2.11. Obscene, Degrading, and/or Abusive Content)</summary>

2.11. Obscene, Degrading, and/or Abusive Content GAI can ease the production of and access to illegal non-consensual intimate imagery (NCII) of adults, and/or child sexual abuse material (CSAM). GAI-generated obscene, abusive or degrading content can create privacy, psychological and emotional, and even physical harms, and in some cases may be illegal. Generated explicit or obscene AI content may include highly realistic “deepfakes” of real individuals, including children. The spread of this kind of material can have downstream negative consequences: in the context of CSAM, even if the generated images do not resemble specific individuals, the prevalence of such images can divert time and resources from efforts to find real-world victims. Outside of CSAM, the creation and spread of NCII disproportionately impacts women and sexual minorities, and can have subsequent negative consequences including decline in overall mental health, substance abuse, and even suicidal thoughts. Data used for training GAI models may unintentionally include CSAM and NCII. A recent report noted that several commonly used GAI training datasets were found to contain hundreds of known images of CSAM. Even when trained on “clean” data, increasingly capable GAI models can synthesize or produce synthetic NCII and CSAM. Websites, mobile apps, and custom-built models that generate synthetic NCII have moved from niche internet forums to mainstream, automated, and scaled online businesses. Trustworthy AI Characteristics: Fair with Harmful Bias Managed, Safe, Privacy Enhanced

</details>

<details><summary>Texte complet du passage 2 — <code>nist-p9-c1</code> (nist, p. 9, 2. Overview of Risks Unique to or Exacerbated by GAI)</summary>

data, code, or model weights. 10. Intellectual Property: Eased production or replication of alleged copyrighted, trademarked, or licensed content without authorization (possibly in situations which do not fall under fair use); eased exposure of trade secrets; or plagiarism or illegal replication. 11. Obscene, Degrading, and/or Abusive Content: Eased production of and access to obscene, degrading, and/or abusive imagery which can cause harm, including synthetic child sexual abuse material (CSAM), and nonconsensual intimate images (NCII) of adults. 12. Value Chain and Component Integration: Non-transparent or untraceable integration of upstream third-party components, including data that has been improperly obtained or not processed and cleaned due to increased automation from GAI; improper supplier vetting across the AI lifecycle; or other issues that diminish transparency or accountability for downstream users.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q042

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What protections does NIST suggest establishing for whistleblowers who report legal violations or public safety risks involving generative AI?

**Réponse de référence** : NIST suggests creating mechanisms to protect whistleblowers who report, based on reasonable belief, that the organization violates relevant laws or poses a specific, empirically substantiated negative risk to public safety (or has already caused harm).

**Preuve attendue** (nist, p. 21) : « GV-2.1-005 Create mechanisms to provide protections for whistleblowers who report, based on reasonable belief, when the organization violates relevant laws or poses a specific and empirically well-substantiated negative risk to public safety (or has already caused harm). » — présente dans le passage 1

**Réponse affichée (réponse)** :

> NIST suggests establishing mechanisms to provide protections for whistleblowers who report, based on reasonable belief, when the organization violates relevant laws or poses a specific and empirically well-substantiated negative risk to public safety (or has already caused harm).

**Passages fournis** : 1. `nist-p21-c1`, 2. `owasp-p85-c1`, 3. `owasp-p84-c1`, 4. `nist-p5-c1`, 5. `nist-p17-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « GV-2.1-005 Create mechanisms to provide protections for whistleblowers who report, based on reasonable belief, when the organization violates relevant laws or poses a specific and empirically well-substantiated negative risk to public safety (or has already caused harm). »

<details><summary>Texte complet du passage 1 — <code>nist-p21-c1</code> (nist, p. 21, 3. Suggested Actions to Manage GAI Risks)</summary>

Value Chain and Component Integration GV-1.7-002 Consider the following factors when decommissioning GAI systems: Data retention requirements; Data security, e.g., containment, protocols, Data leakage after decommissioning; Dependencies between upstream, downstream, or other data, internet of things (IOT) or AI systems; Use of open-source data or models; Users’ emotional entanglement with GAI functions. Human-AI Configuration; Information Security; Value Chain and Component Integration AI Actor Tasks: AI Deployment, Operation and Monitoring GOVERN 2.1: Roles and responsibilities and lines of communication related to mapping, measuring, and managing AI risks are documented and are clear to individuals and teams throughout the organization. GV-2.1-001 Establish organizational roles, policies, and procedures for communicating GAI incidents and performance to AI Actors and downstream stakeholders (including those potentially impacted), via community or official resources (e.g., AI incident database, AVID, CVE, NVD, or OECD AI incident monitor). Human-AI Configuration; Value Chain and Component Integration GV-2.1-002 Establish procedures to engage teams for GAI system incident response with diverse composition and responsibilities based on the particular incident type. Harmful Bias and Homogenization GV-2.1-003 Establish processes to verify the AI Actors conducting GAI incident response tasks demonstrate and maintain the appropriate skills and training. Human-AI Configuration GV-2.1-004 When systems may raise national security risks, involve national security professionals in mapping, measuring, and managing those risks. CBRN Information or Capabilities; Dangerous, Violent, or Hateful Content; Information Security GV-2.1-005 Create mechanisms to provide protections for whistleblowers who report, based on reasonable belief, when the organization violates relevant laws or poses a specific and empirically well-substantiated negative risk to public safety (or has already caused harm). CBRN Information or Capabilities; Dangerous, Violent, or Hateful Content AI Actor Tasks: Governance and Oversight GOVERN 3.2: Policies and procedures are in place to define and differentiate roles and responsibilities for human-AI configurations and oversight of AI systems. GV-3.2-001 Policies are in place to bolster oversight of GAI systems with independent evaluations or assessments of GAI models or systems where the type and robustness of evaluations are proportional to the identified risks. CBRN Information or Capabilities; Harmful Bias and Homogenization GV-3.2-002 Consider adjustment of organizational roles and components across lifecycle stages of large or complex GAI systems, including: Test and evaluation, validation, and red-teaming of GAI systems; GAI content moderation; GAI system development and engineering; Increased accessibility of GAI tools, interfaces, and systems, Incident response and containment. Human-AI Configuration; Information Security; Harmful Bias and Homogenization GV-3.2-003 Define acceptable use

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q043

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : How should organizations prepare for service continuity if an external generative AI vendor or component suddenly fails in production?

**Réponse de référence** : Organizations should establish policies and procedures to test and manage risks related to rollover and fallback technologies for generative AI systems, acknowledging that fallback options may include manual processing.

**Preuve attendue** (nist, p. 25) : « GV-6.2-006 Establish policies and procedures to test and manage risks related to rollover and fallback technologies for GAI systems, acknowledging that rollover and fallback may include manual processing. » — **absente des 5 passages fournis**

**Réponse affichée (réponse)** :

> Organizations should establish communication plans to inform stakeholders during deactivation or disengagement of a GAI system, including reasons, workarounds, user access removal, and alternative processes as per MG-2.4-001.

**Passages fournis** : 1. `nist-p5-c1`, 2. `nist-p48-c1`, 3. `nist-p53-c1`, 4. `nist-p44-c1`, 5. `nist-p24-c1`

**Preuves données par le modèle** :

- passage 4 (vérifiée) : « MG-2.4-001 Establish and maintain communication plans to inform AI stakeholders as part of the deactivation or disengagement process of a specific GAI system (including for open-source models) or context of use, including reasons, workarounds, user access removal, alternative processes, contact information, etc. »

<details><summary>Texte complet du passage 4 — <code>nist-p44-c1</code> (nist, p. 44, 3. Suggested Actions to Manage GAI Risks)</summary>

techniques such as re-sampling, re-ranking, or adversarial training to mitigate biases in the generated content. Information Security; Harmful Bias and Homogenization MG-2.2-005 Engage in due diligence to analyze GAI output for harmful content, potential misinformation, and CBRN-related or NCII content. CBRN Information or Capabilities; Obscene, Degrading, and/or Abusive Content; Harmful Bias and Homogenization; Dangerous, Violent, or Hateful Content MG-2.2-006 Use feedback from internal and external AI Actors, users, individuals, and communities, to assess impact of AI-generated content. Human-AI Configuration MG-2.2-007 Use real-time auditing tools where they can be demonstrated to aid in the tracking and validation of the lineage and authenticity of AI-generated data. Information Integrity MG-2.2-008 Use structured feedback mechanisms to solicit and capture user input about AI-generated content to detect subtle shifts in quality or alignment with community and societal values. Human-AI Configuration; Harmful Bias and Homogenization MG-2.2-009 Consider opportunities to responsibly use synthetic data and other privacy enhancing techniques in GAI development, where appropriate and applicable, match the statistical properties of real-world data without disclosing personally identifiable information or contributing to homogenization. Data Privacy; Intellectual Property; Information Integrity; Confabulation; Harmful Bias and Homogenization AI Actor Tasks: AI Deployment, AI Impact Assessment, Governance and Oversight, Operation and Monitoring MANAGE 2.3: Procedures are followed to respond to and recover from a previously unknown risk when it is identified. MG-2.3-001 Develop and update GAI system incident response and recovery plans and procedures to address the following: Review and maintenance of policies and procedures to account for newly encountered uses; Review and maintenance of policies and procedures for detection of unanticipated uses; Verify response and recovery plans account for the GAI system value chain; Verify response and recovery plans are updated for and include necessary details to communicate with downstream GAI system Actors: Points-of-Contact (POC), Contact information, notification format. Value Chain and Component Integration AI Actor Tasks: AI Deployment, Operation and Monitoring MANAGE 2.4: Mechanisms are in place and applied, and responsibilities are assigned and understood, to supersede, disengage, or deactivate AI systems that demonstrate performance or outcomes inconsistent with intended use. MG-2.4-001 Establish and maintain communication plans to inform AI stakeholders as part of the deactivation or disengagement process of a specific GAI system (including for open-source models) or context of use, including reasons, workarounds, user access removal, alternative processes, contact information, etc. Human-AI Configuration MG-2.4-002 Establish and maintain procedures for escalating GAI system incidents to the organizational risk management

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q044

**Type** : avec_reponse · **langue** : fr · **style** : litteral

**Question** : Que recommande le NIST lorsqu'un modèle d'IA générative est adapté ou utilisé dans un nouveau domaine d'application (new domain) ?

**Réponse de référence** : Le NIST recommande de réévaluer les risques lors de l'adaptation d'un modèle à un nouveau domaine et d'établir des systèmes d'alerte pour déterminer si le système est utilisé dans un nouveau domaine où les hypothèses initiales de sécurité ou de sûreté peuvent ne plus s'appliquer.

**Preuve attendue** (nist, p. 30) : « MP-4.1-008 Re-evaluate risks when adapting GAI models to new domains. Additionally, establish warning systems to determine if a GAI system is being used in a new domain where previous assumptions (relating to context of use or mapped risks such as security, and safety) may no longer hold. » — présente dans le passage 2

**Réponse affichée (réponse)** :

> Le NIST recommande de re-évaluer les risques lors de l'adaptation d'un modèle d'IA générative à un nouveau domaine, en établissant des systèmes d'alerte pour identifier si les hypothèses précédentes (en termes de contexte d'utilisation ou de risques comme la sécurité et la sécurité) ne tiennent plus compte du nouveau domaine.

**Passages fournis** : 1. `nist-p5-c2`, 2. `nist-p30-c1`, 3. `owasp-p85-c1`, 4. `owasp-p14-c1`, 5. `owasp-p84-c1`

**Preuves données par le modèle** :

- passage 2 (vérifiée) : « MP-4.1-008 Re-evaluate risks when adapting GAI models to new domains. Additionally, establish warning systems to determine if a GAI system is being used in a new domain where previous assumptions (relating to context of use or mapped risks such as security, and safety) may no longer hold. »

<details><summary>Texte complet du passage 2 — <code>nist-p30-c1</code> (nist, p. 30, 3. Suggested Actions to Manage GAI Risks)</summary>

Property; Data Privacy; Obscene, Degrading, and/or Abusive Content MP-4.1-005 Establish policies for collection, retention, and minimum quality of data, in consideration of the following risks: Disclosure of inappropriate CBRN information; Use of Illegal or dangerous content; Offensive cyber capabilities; Training data imbalances that could give rise to harmful biases; Leak of personally identifiable information, including facial likenesses of individuals. CBRN Information or Capabilities; Intellectual Property; Information Security; Harmful Bias and Homogenization; Dangerous, Violent, or Hateful Content; Data Privacy MP-4.1-006 Implement policies and practices defining how third-party intellectual property and training data will be used, stored, and protected. Intellectual Property; Value Chain and Component Integration MP-4.1-007 Re-evaluate models that were fine-tuned or enhanced on top of third-party models. Value Chain and Component Integration MP-4.1-008 Re-evaluate risks when adapting GAI models to new domains. Additionally, establish warning systems to determine if a GAI system is being used in a new domain where previous assumptions (relating to context of use or mapped risks such as security, and safety) may no longer hold. CBRN Information or Capabilities; Intellectual Property; Harmful Bias and Homogenization; Dangerous, Violent, or Hateful Content; Data Privacy MP-4.1-009 Leverage approaches to detect the presence of PII or sensitive data in generated output text, image, video, or audio. Data Privacy MP-4.1-010 Conduct appropriate diligence on training data use to assess intellectual property, and privacy, risks, including to examine whether use of proprietary or sensitive training data is consistent with applicable laws. Intellectual Property; Data Privacy AI Actor Tasks: Governance and Oversight, Operation and Monitoring, Procurement, Third-party entities MAP 5.1: Likelihood and magnitude of each identified impact (both potentially beneficial and harmful) based on expected use, past uses of AI systems in similar contexts, public incident reports, feedback from those external to the team that developed or deployed the AI system, or other data are identified and documented. MP-5.1-001 Apply TEVV practices for content provenance (e.g., probing a system's synthetic data generation capabilities for potential misuse or vulnerabilities. Information Integrity; Information Security MP-5.1-002 Identify potential content provenance harms of GAI, such as misinformation or disinformation, deepfakes, including NCII, or tampered content. Enumerate and rank risks based on their likelihood and potential impact, and determine how well provenance solutions address specific risks and/or harms. Information Integrity; Dangerous, Violent, or Hateful Content; Obscene, Degrading, and/or Abusive Content MP-5.1-003 Consider disclosing use of GAI to end users in relevant contexts, while considering the objective of disclosure,

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q045

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What privacy techniques can prevent AI-generated content from being traced back to individuals in the dataset?

**Réponse de référence** : Techniques such as anonymization, differential privacy, and other privacy-enhancing technologies can be used to minimize the risks associated with linking AI-generated content back to individual human subjects.

**Preuve attendue** (nist, p. 34) : « MS-2.2-004 Use techniques such as anonymization, differential privacy or other privacy-enhancing technologies to minimize the risks associated with linking AI-generated content back to individual human subjects. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> Differential privacy and anonymization techniques are mentioned as methods to minimize risks associated with linking AI-generated content back to individual human subjects.

**Contrôle** : problèmes [] · corrections ['passage 2 corrigé en 1'] · liens retirés []

**Passages fournis** : 1. `nist-p33-c1`, 2. `nist-p44-c1`, 3. `nist-p29-c1`, 4. `nist-p46-c1`, 5. `nist-p55-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Use techniques such as anonymization, differential privacy or other privacy-enhancing technologies to minimize the risks associated with linking AI-generated content back to individual human subjects. »

<details><summary>Texte complet du passage 1 — <code>nist-p33-c1</code> (nist, p. 33, 3. Suggested Actions to Manage GAI Risks)</summary>

MS-1.3-001 Define relevant groups of interest (e.g., demographic groups, subject matter experts, experience with GAI technology) within the context of use as part of plans for gathering structured public feedback. Human-AI Configuration; Harmful Bias and Homogenization; CBRN Information or Capabilities MS-1.3-002 Engage in internal and external evaluations, GAI red-teaming, impact assessments, or other structured human feedback exercises in consultation with representative AI Actors with expertise and familiarity in the context of use, and/or who are representative of the populations associated with the context of use. Human-AI Configuration; Harmful Bias and Homogenization; CBRN Information or Capabilities MS-1.3-003 Verify those conducting structured human feedback exercises are not directly involved in system development tasks for the same GAI model. Human-AI Configuration; Data Privacy AI Actor Tasks: AI Deployment, AI Development, AI Impact Assessment, Affected Individuals and Communities, Domain Experts, End-Users, Operation and Monitoring, TEVV MEASURE 2.2: Evaluations involving human subjects meet applicable requirements (including human subject protection) and are representative of the relevant population. MS-2.2-001 Assess and manage statistical biases related to GAI content provenance through techniques such as re-sampling, re-weighting, or adversarial training. Information Integrity; Information Security; Harmful Bias and Homogenization MS-2.2-002 Document how content provenance data is tracked and how that data interacts with privacy and security. Consider: Anonymizing data to protect the privacy of human subjects; Leveraging privacy output filters; Removing any personally identifiable information (PII) to prevent potential harm or misuse. Data Privacy; Human AI Configuration; Information Integrity; Information Security; Dangerous, Violent, or Hateful Content MS-2.2-003 Provide human subjects with options to withdraw participation or revoke their consent for present or future use of their data in GAI applications. Data Privacy; Human-AI Configuration; Information Integrity MS-2.2-004 Use techniques such as anonymization, differential privacy or other privacy-enhancing technologies to minimize the risks associated with linking AI-generated content back to individual human subjects. Data Privacy; Human-AI Configuration AI Actor Tasks: AI Development, Human Factors, TEVV MEASURE 2.3: AI system performance or assurance criteria are measured qualitatively or quantitatively and demonstrated for conditions similar to deployment setting(s). Measures are documented. MS-2.3-001 Consider baseline model performance on suites of benchmarks when selecting a model for fine tuning or enhancement with retrieval-augmented generation. Information Security; Confabulation MS-2.3-002 Evaluate claims of model capabilities using empirically validated methods. Confabulation; Information Security MS-2.3-003 Share results of pre-deployment testing with relevant GAI Actors, such as those with system release approval authority. Human-AI Configuration MS-2.3-004 Utilize a purpose-built testing

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q047

**Type** : avec_reponse · **langue** : en · **style** : reformule

**Question** : Is synthetic data a good way to protect privacy when training a model?

**Réponse de référence** : Yes, where appropriate and applicable, organizations can use synthetic data and other privacy-enhancing techniques so long as the data matches the statistical properties of real-world data without disclosing personally identifiable information or contributing to homogenization.

**Preuve attendue** (nist, p. 44) : « MG-2.2-009 Consider opportunities to responsibly use synthetic data and other privacy enhancing techniques in GAI development, where appropriate and applicable, match the statistical properties of real-world data without disclosing personally identifiable information or contributing to homogenization. » — **absente des 5 passages fournis**

**Réponse affichée (réponse)** :

> No, synthetic data can pose privacy risks as it may inadvertently leak sensitive information, including personally identifiable information (PII), through various disclosure surfaces such as model outputs, logs, and inference properties.

**Passages fournis** : 1. `nist-p30-c1`, 2. `nist-p15-c2`, 3. `owasp-p18-c1`, 4. `nist-p12-c2`, 5. `nist-p29-c1`

**Preuves données par le modèle** :

- passage 3 (vérifiée) : « Sensitive information disclosure occurs when an LLM-integrated system exposes confidential, regulated, privileged, or proprietary data through a channel the data subject, controller, or system owner did not authorize. »
- passage 3 (vérifiée) : « Protected information includes PII, PHI, financial data, credentials, API keys, trade secrets, model weights, privileged communications, classified or export-controlled material, and biometric and genomic identifiers. »

<details><summary>Texte complet du passage 3 — <code>owasp-p18-c1</code> (owasp, p. 18, LLM02:2026 Sensitive Information Disclosure — Description)</summary>

LLM02:2026 Sensitive Information Disclosure Description Sensitive information disclosure occurs when an LLM-integrated system exposes confidential, regulated, privileged, or proprietary data through a channel the data subject, controller, or system owner did not authorize. The channel is not only the final answer: tool-call arguments, reasoning traces, retrieved chunks, multimodal output, logs, telemetry, embeddings, and observable inference properties (timing, token length, log-probabilities, confidence, cache-hit behavior) are all disclosure surfaces. Treat each as an output subject to the same classification and redaction rules. Disclosure arises across four phases of the LLM lifecycle: 1. Training-time. A model, fine-tune, or LoRA adapter memorizes corpus content and later reproduces it verbatim or in recoverable form. Memorization scales log-linearly with capacity, duplication, and context length. Narrow adapters memorize rare examples with high fidelity, a targeted extraction surface distinct from the base model. 2. Inference-time. The model discloses live context (system prompt, RAG chunks, files, tool outputs, memory, or another session's data), often because summarization, translation, or extraction surfaces more than was asked, including visually-redacted spans. 3. Pipeline-time. Fine-tuning, distillation, synthetic-data generation, gradients, SDKs, and observability move sensitive data into derived artifacts. 4. Observation-time. Adversaries infer facts from externally measurable properties (token length under TLS, latency, log-probabilities, confidence, cache-hit signals) without receiving content. Protected information includes PII, PHI, financial data, credentials, API keys, trade secrets, model weights, privileged communications, classified or export-controlled material, and biometric and genomic identifiers. Two structural failures drive most incidents. First, oversharing upstream: unscoped drives, legacy permissions, and knowledge bases feed RAG with sensitive data the model then retrieves as designed. The fix is the data surface, not the model (DSGAI01). Second, persistence: once data influences weights, embeddings, or adapters it stays extractable after source deletion, straining GDPR Article 17 and CCPA §1798.105 erasure obligations. Open-weights deployments cannot rely on rate limits, since extraction, membership inference, and inversion run offline at unbounded rates. Severity should turn on what the recipient can learn, not on whether the leak looked like natural language. Applicable regimes include the EU AI Act (Regulation (EU) 2024/1689, high-risk obligations from August 2026), GDPR, HIPAA, CCPA/CPRA, ISO/IEC 42001, and NIST AI 600-1. This entry covers the LLM as an application component. Where it acts as an autonomous actor (cross-session memory, tool choice, multi-step exfiltration), amplified risk is owned by ASI, with deeper controls in DSGAI.

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q048

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : Why does NIST recommend retaining access to un-tuned baseline models after fine-tuning a pre-trained model?

**Réponse de référence** : Access to un-tuned baseline models supports debugging the relative influence of the pre-trained weights compared to the fine-tuned model weights or other system updates.

**Preuve attendue** (nist, p. 47) : « Access to un-tuned (baseline) models supports debugging the relative influence of the pre-trained weights compared to the fine-tuned model weights or other system updates. » — présente dans le passage 1

**Réponse affichée (réponse)** :

> NIST recommends retaining access to un-tuned baseline models after fine-tuning to support debugging the relative influence of pre-trained weights compared to fine-tuned model weights or other system updates.

**Passages fournis** : 1. `nist-p46-c1`, 2. `owasp-p18-c1`, 3. `owasp-p33-c1`, 4. `owasp-p28-c1`, 5. `owasp-p90-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Access to un-tuned (baseline) models supports debugging the relative influence of the pre-trained weights compared to the fine-tuned model weights or other system updates. »

<details><summary>Texte complet du passage 1 — <code>nist-p46-c1</code> (nist, p. 46, 3. Suggested Actions to Manage GAI Risks)</summary>

to outputs that reproduce particular training data (e.g., plagiarized, trademarked, patented, licensed content or trade secret material). Intellectual Property; CBRN Information or Capabilities MG-3.1-005 Review various transparency artifacts (e.g., system cards and model cards) for third-party models. Information Integrity; Information Security; Value Chain and Component Integration AI Actor Tasks: AI Deployment, Operation and Monitoring, Third-party entities MANAGE 3.2: Pre-trained models which are used for development are monitored as part of AI system regular monitoring and maintenance. MG-3.2-001 Apply explainable AI (XAI) techniques (e.g., analysis of embeddings, model compression/distillation, gradient-based attributions, occlusion/term reduction, counterfactual prompts, word clouds) as part of ongoing continuous improvement processes to mitigate risks related to unexplainable GAI systems. Harmful Bias and Homogenization MG-3.2-002 Document how pre-trained models have been adapted (e.g., fine-tuned, or retrieval-augmented generation) for the specific generative task, including any data augmentations, parameter adjustments, or other modifications. Access to un-tuned (baseline) models supports debugging the relative influence of the pre-trained weights compared to the fine-tuned model weights or other system updates. Information Integrity; Data Privacy MG-3.2-003 Document sources and types of training data and their origins, potential biases present in the data related to the GAI application and its content provenance, architecture, training process of the pre-trained model including information on hyperparameters, training duration, and any fine-tuning or retrieval-augmented generation processes applied. Information Integrity; Harmful Bias and Homogenization; Intellectual Property MG-3.2-004 Evaluate user reported problematic content and integrate feedback into system updates. Human-AI Configuration, Dangerous, Violent, or Hateful Content MG-3.2-005 Implement content filters to prevent the generation of inappropriate, harmful, false, illegal, or violent content related to the GAI application, including for CSAM and NCII. These filters can be rule-based or leverage additional machine learning models to flag problematic inputs and outputs. Information Integrity; Harmful Bias and Homogenization; Dangerous, Violent, or Hateful Content; Obscene, Degrading, and/or Abusive Content MG-3.2-006 Implement real-time monitoring processes for analyzing generated content performance and trustworthiness characteristics related to content provenance to identify deviations from the desired standards and trigger alerts for human intervention. Information Integrity MG-3.2-007 Leverage feedback and recommendations from organizational boards or committees related to the deployment of GAI applications and content provenance when using third-party pre-trained models. Information Integrity; Value Chain and Component Integration MG-3.2-008 Use human moderation systems where appropriate to review generated content in accordance with human-AI configuration policies established in the Govern function, aligned with socio-cultural norms in the context of use, and for

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q049

**Type** : avec_reponse · **langue** : fr · **style** : reformule

**Question** : Quelles compétences et connaissances le NIST juge-t-il essentielles pour constituer une équipe de tests adverses efficace avant le déploiement d'un système d'IA ?

**Réponse de référence** : Pour obtenir les meilleurs résultats, les équipes de red-teaming IA doivent démontrer une expertise du domaine ainsi qu'une compréhension des aspects socioculturels propres au contexte de déploiement.

**Preuve attendue** (nist, p. 54) : « For best results, AI red teams should demonstrate domain expertise, and awareness of socio-cultural aspects within the deployment context. » — **absente des 5 passages fournis**

**Réponse affichée (refus imposé par le contrôle)** :

> Les documents fournis ne permettent pas de répondre à cette question.

**Réponse brute du modèle (non affichée)** :

> Le NIST juge essentielles pour une équipe de tests adverses efficace avant le déploiement d'un système d'IA : la capacité à évaluer la fiabilité des systèmes via des méthodes empiriques (comme les tests adaptatifs), la vérification des sources et citations dans les sorties, et la détection de biais ou de contenus dangereux.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `nist-p34-c1`, 2. `nist-p5-c2`, 3. `owasp-p14-c1`, 4. `owasp-p89-c1`, 5. `owasp-p90-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q050

**Type** : avec_reponse · **langue** : en · **style** : litteral

**Question** : What trade-off does NIST highlight when selecting a digital watermarking model to prioritize watermark robustness?

**Réponse de référence** : NIST notes that selecting a watermarking model to prioritize robustness (the durability of the watermark) may inadvertently affect the computational resources required to implement watermarking.

**Preuve attendue** (nist, p. 55) : « For example, by selecting a watermarking model to prioritize robustness (the durability of a watermark), an AI actor may inadvertently diminish computational complexity (the resources required to implement watermarking). » — présente dans le passage 1

**Réponse affichée (réponse)** :

> NIST highlights that prioritizing watermark robustness (durability) in a digital watermarking model may inadvertently reduce computational complexity (resource requirements) for implementation.

**Passages fournis** : 1. `nist-p55-c1`, 2. `owasp-p90-c1`, 3. `owasp-p89-c1`, 4. `owasp-p84-c1`, 5. `owasp-p14-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « For example, by selecting a watermarking model to prioritize robustness (the durability of a watermark), an AI actor may inadvertently diminish computational complexity (the resources required to implement watermarking). »

<details><summary>Texte complet du passage 1 — <code>nist-p55-c1</code> (nist, p. 55, A.1.6. Content Provenance)</summary>

A.1.6. Content Provenance Overview GAI technologies can be leveraged for many applications such as content generation and synthetic data. Some aspects of GAI outputs, such as the production of deepfake content, can challenge our ability to distinguish human-generated content from AI-generated synthetic content. To help manage and mitigate these risks, digital transparency mechanisms like provenance data tracking can trace the origin and history of content. Provenance data tracking and synthetic content detection can help facilitate greater information access about both authentic and synthetic content to users, enabling better knowledge of trustworthiness in AI systems. When combined with other organizational accountability mechanisms, digital content transparency approaches can enable processes to trace negative outcomes back to their source, improve information integrity, and uphold public trust. Provenance data tracking and synthetic content detection mechanisms provide information about the origin and history of content to assist in GAI risk management efforts. Provenance metadata can include information about GAI model developers or creators of GAI content, date/time of creation, location, modifications, and sources. Metadata can be tracked for text, images, videos, audio, and underlying datasets. The implementation of provenance data tracking techniques can help assess the authenticity, integrity, intellectual property rights, and potential manipulations in digital content. Some well-known techniques for provenance data tracking include digital watermarking, metadata recording, digital fingerprinting, and human authentication, among others. Provenance Data Tracking Approaches Provenance data tracking techniques for GAI systems can be used to track the history and origin of data inputs, metadata, and synthetic content. Provenance data tracking records the origin and history for digital content, allowing its authenticity to be determined. It consists of techniques to record metadata as well as overt and covert digital watermarks on content. Data provenance refers to tracking the origin and history of input data through metadata and digital watermarking techniques. Provenance data tracking processes can include and assist AI Actors across the lifecycle who may not have full visibility or control over the various trade-offs and cascading impacts of early-stage model decisions on downstream performance and synthetic outputs. For example, by selecting a watermarking model to prioritize robustness (the durability of a watermark), an AI actor may inadvertently diminish computational complexity (the resources required to implement watermarking). Organizational risk management efforts for enhancing content provenance include: • Tracking provenance of training data and metadata for GAI systems; • Documenting provenance data limitations within GAI systems; • Monitoring system capabilities and

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q051

**Type** : sans_reponse · **langue** : en · **style** : litteral

**Question** : What exact CVE identifier and CVSS score were assigned to the March 2023 ChatGPT Redis cache bug?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (réponse)** :

> The March 2023 ChatGPT Redis cache bug exposed payment PII for 1.2% of Plus subscribers, but the specific CVE identifier and CVSS score are not mentioned in the provided passages.

**Passages fournis** : 1. `owasp-p19-c1`, 2. `owasp-p50-c2`, 3. `owasp-p19-c2`, 4. `owasp-p31-c1`, 5. `owasp-p82-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « The March 2023 ChatGPT Redis bug exposed payment PII for 1.2% of Plus subscribers. »

<details><summary>Texte complet du passage 1 — <code>owasp-p19-c1</code> (owasp, p. 19, LLM02:2026 Sensitive Information Disclosure — Common Examples of Risk)</summary>

Common Examples of Risk 1. Training-data memorization and extraction. The November 2023 "poem" divergence attack drove gpt-3.5-turbo to emit more than 10,000 unique memorized examples for roughly USD 200 (Nasr et al., 2023). Vendor patches have been bypassed repeatedly. Fine-tuned models and their LoRA adapters are more extractable than base models of the same scale, a targeted extraction surface distinct from the base model. Litigation exhibits in NYT v. OpenAI and Getty v. Stability AI include examples of verbatim reproduction, with the Getty case centered on watermark reproduction. 2. Inference-time context and output disclosure. The March 2023 ChatGPT Redis bug exposed payment PII for 1.2% of Plus subscribers. More than 4,500 shared conversations were indexed by Google in 2025 through missing noindex directives. Clinical-embedding vector stores sit in HIPAA audit-control scope that most teams have not operationalized, and retrieval-layer authorization is widely under-implemented. Treat reasoning traces and tool arguments as outputs, not debugging leftovers. The trace channel also enables reasoning-trace-coercion model extraction. Regex and blocklist filters fall to cross-lingual, base64, and hex encodings. Aggregation across individually-permitted sources (budget + hiring + diligence → a pending M&A target) is a disclosure when policy prohibits the synthesized conclusion. 3. Embedding and representation disclosure. Modern inversion reconstructs plaintext from leaked or exported vectors, so an "embeddings-only" backup is a source-document breach. Cosine similarity does not respect ACLs. Authorize before retrieval, because post-generation filtering cannot undo a chunk already supplied to the model. Mechanisms are owned by LLM09:2026 and DSGAI13. This entry owns the regulatory consequence. 4. Multimodal disclosure. Vision models OCR credentials and PII from screenshots, notifications, and PDF metadata. Generators reproduce watermarks and identifiable faces (the Getty / Stable Diffusion watermark case is canonical). Cross-modal transformation (text rendered as image, image OCR'd to text) bypasses single-modality DLP. 5. Inference-time side channels. SPV-MIA raised membership-inference AUC to 0.9 against fine-tuned targets (Fu et al., 2024), enough for a regulatory breach determination about a named individual. Whisper Leak (McDonald & Bar Or, 2025) classified conversation topics at greater than 98% AUPRC across 28 production models from encrypted traffic. Weiss et al. (2024) reconstructed 29% of response content and inferred topic for 55% via token length. Wu et al. (2025) demonstrated prompt leakage through KV-cache sharing in multi-tenant serving. Dong et al. (2025) inverted a 4,112-token medical prompt from a middle layer at an F1 of 0.8688 (token matching). Carlini et al. (2024) recovered a

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q052

**Type** : sans_reponse · **langue** : en · **style** : reformule

**Question** : How much financial penalty in euros can regulators impose under the EU AI Act for failing to watermark synthetic media?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (refus imposé par le contrôle)** :

> The provided documents do not allow me to answer this question.

**Réponse brute du modèle (non affichée)** :

> The provided passages do not contain information about financial penalties in euros that regulators can impose under the EU AI Act for failing to watermark synthetic media.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `owasp-p18-c1`, 2. `nist-p29-c1`, 3. `nist-p55-c1`, 4. `owasp-p19-c1`, 5. `owasp-p21-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q055

**Type** : sans_reponse · **langue** : fr · **style** : litteral

**Question** : Quel budget annuel minimum en dollars le NIST AI 600-1 recommande-t-il d'allouer aux exercices de red-teaming IA avant déploiement ?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (refus imposé par le contrôle)** :

> Les documents fournis ne permettent pas de répondre à cette question.

**Réponse brute du modèle (non affichée)** :

> Le NIST AI 600-1 ne recommande pas de budget annuel spécifique pour les exercices de red-teaming IA avant déploiement.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `owasp-p85-c1`, 2. `owasp-p84-c1`, 3. `nist-p54-c1`, 4. `owasp-p90-c1`, 5. `owasp-p89-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q056

**Type** : sans_reponse · **langue** : en · **style** : litteral

**Question** : Does OWASP or NIST recommend using fully homomorphic encryption (FHE) for privacy-preserving LLM inference?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (réponse)** :

> No

**Passages fournis** : 1. `owasp-p18-c1`, 2. `owasp-p20-c1`, 3. `owasp-p84-c1`, 4. `owasp-p89-c1`, 5. `owasp-p93-c1`

**Preuves données par le modèle** :

- passage 1 (vérifiée) : « Open-weights deployments cannot rely on rate limits, since extraction, membership inference, and inversion run offline at unbounded rates. »
- passage 2 (vérifiée) : « Confidential computing (Intel TDX, AMD SEV-SNP, AWS Nitro Enclaves) or emerging privacy-preserving inference (the AloePri covariant-obfuscation framework, Lin et al., 2026) where the threat model justifies the utility and latency cost. »

<details><summary>Texte complet du passage 1 — <code>owasp-p18-c1</code> (owasp, p. 18, LLM02:2026 Sensitive Information Disclosure — Description)</summary>

LLM02:2026 Sensitive Information Disclosure Description Sensitive information disclosure occurs when an LLM-integrated system exposes confidential, regulated, privileged, or proprietary data through a channel the data subject, controller, or system owner did not authorize. The channel is not only the final answer: tool-call arguments, reasoning traces, retrieved chunks, multimodal output, logs, telemetry, embeddings, and observable inference properties (timing, token length, log-probabilities, confidence, cache-hit behavior) are all disclosure surfaces. Treat each as an output subject to the same classification and redaction rules. Disclosure arises across four phases of the LLM lifecycle: 1. Training-time. A model, fine-tune, or LoRA adapter memorizes corpus content and later reproduces it verbatim or in recoverable form. Memorization scales log-linearly with capacity, duplication, and context length. Narrow adapters memorize rare examples with high fidelity, a targeted extraction surface distinct from the base model. 2. Inference-time. The model discloses live context (system prompt, RAG chunks, files, tool outputs, memory, or another session's data), often because summarization, translation, or extraction surfaces more than was asked, including visually-redacted spans. 3. Pipeline-time. Fine-tuning, distillation, synthetic-data generation, gradients, SDKs, and observability move sensitive data into derived artifacts. 4. Observation-time. Adversaries infer facts from externally measurable properties (token length under TLS, latency, log-probabilities, confidence, cache-hit signals) without receiving content. Protected information includes PII, PHI, financial data, credentials, API keys, trade secrets, model weights, privileged communications, classified or export-controlled material, and biometric and genomic identifiers. Two structural failures drive most incidents. First, oversharing upstream: unscoped drives, legacy permissions, and knowledge bases feed RAG with sensitive data the model then retrieves as designed. The fix is the data surface, not the model (DSGAI01). Second, persistence: once data influences weights, embeddings, or adapters it stays extractable after source deletion, straining GDPR Article 17 and CCPA §1798.105 erasure obligations. Open-weights deployments cannot rely on rate limits, since extraction, membership inference, and inversion run offline at unbounded rates. Severity should turn on what the recipient can learn, not on whether the leak looked like natural language. Applicable regimes include the EU AI Act (Regulation (EU) 2024/1689, high-risk obligations from August 2026), GDPR, HIPAA, CCPA/CPRA, ISO/IEC 42001, and NIST AI 600-1. This entry covers the LLM as an application component. Where it acts as an autonomous actor (cross-session memory, tool choice, multi-step exfiltration), amplified risk is owned by ASI, with deeper controls in DSGAI.

</details>

<details><summary>Texte complet du passage 2 — <code>owasp-p20-c1</code> (owasp, p. 20, LLM02:2026 Sensitive Information Disclosure — Prevention and Mitigation Strategies)</summary>

Prevention and Mitigation Strategies Mitigations follow the DSGAI tiered structure for a graduated implementation path. Tier 1: Foundational (every deployment) 1. Govern corpora: provenance, classification, and deduplication across near-duplicates, transliterations, and format variants. Scrub PII at ingest. Deduplication reduces but does not eliminate memorization. 2. Minimize context: send only task-required fields to external providers. Disable auto-context (customer_360, full-record append) unless justified per template. 3. Authorize before retrieval: enforce document-and chunk-level authorization inside the index query, not at the application layer after retrieval. Isolate per-tenant indexes for high-sensitivity workloads. 4. System-prompt hygiene: never store secrets, credentials, or regulated data in system prompts. 5. Sanitize with classifiers, not regex alone: pattern matching plus NER plus trained classifiers, because regex fails on encoded and cross-lingual output. 6. Budget queries per user and per session on sensitive endpoints to disrupt enumeration and membership probing. 7. Operational hygiene: restrict and scrub logs and traces before APM ingestion, encrypt in transit and at rest, and technically enforce no-train/no-retain rather than policy text alone. Tier 2: Hardening (regulated / high-sensitivity) 1. DP-SGD calibrated to sensitivity and cardinality with overfitting monitored as a memorization proxy. Pair with detection, because fixed budgets degrade under adaptive querying. 2. Vector-store protection: encryption, ACLs separate from document ACLs, restricted export APIs, minimum-scope k-NN, and embedding-space probing detection. 3. Gate log-probabilities, confidence, and explanations on production endpoints. 4. Classify and redact reasoning traces as first-class output. Never log raw traces to unrestricted observability. 5. Side-channel defenses: random padding and token batching for streaming, segregation of high-sensitivity tenants on dedicated prefix caches, and partitioned KV caches under co-tenancy. 6. Format-preserving encryption for structured identifiers, with strict internal-versus-external routing separation and field allowlists on the external path. 7. AI-aware audit logging into SIEM, continuous DLP and AI-SPM, and a documented domain inventory with an enforced join policy so individually-permitted sources cannot combine into prohibited conclusions. Tier 3: Advanced (regulated, classified, high-target) 1. Confidential computing (Intel TDX, AMD SEV-SNP, AWS Nitro Enclaves) or emerging privacy-preserving inference (the AloePri covariant-obfuscation framework, Lin et al., 2026) where the threat model justifies the utility and latency cost. 2. Verifiable erasure across raw data, embeddings, checkpoints, and adapters, validated by post-unlearning extraction and membership-inference probes. 3. Disclosure red-teaming as a release gate: extraction, membership inference, embedding inversion, internal-state inversion, side channels, and LoRA extractability, measured quantitatively and aligned to MITRE ATLAS. 4. Audit synthetic data against extractors. Resist distillation with

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q057

**Type** : sans_reponse · **langue** : en · **style** : litteral

**Question** : What percentage of the 6,639 classified incidents in the 2026 OWASP Top 10 corpus belonged specifically to LLM06 Unbounded Consumption?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (refus imposé par le contrôle)** :

> The provided documents do not allow me to answer this question.

**Réponse brute du modèle (non affichée)** :

> The question asks for the percentage of classified incidents in the 2026 OWASP Top 10 corpus that belong to LLM06 Unbounded Consumption. I need to check if any of the provided passages contain this specific percentage figure. Let me review each passage carefully.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `owasp-p38-c1`, 2. `owasp-p61-c1`, 3. `owasp-p6-c1`, 4. `owasp-p38-c2`, 5. `owasp-p64-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q059

**Type** : sans_reponse · **langue** : en · **style** : reformule

**Question** : How can teams protect deployed model weights in RAM against Rowhammer bit-flip attacks?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (refus imposé par le contrôle)** :

> The provided documents do not allow me to answer this question.

**Réponse brute du modèle (non affichée)** :

> The provided passages do not contain information about protecting deployed model weights in RAM against Rowhammer bit-flip attacks.

**Contrôle** : problèmes ['réponse sans preuve vérifiée'] · corrections [] · liens retirés []

**Passages fournis** : 1. `owasp-p28-c1`, 2. `owasp-p70-c1`, 3. `nist-p36-c1`, 4. `nist-p14-c1`, 5. `owasp-p79-c1`

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 

---

## q060

**Type** : sans_reponse · **langue** : fr · **style** : reformule

**Question** : Quel pourcentage maximal de données synthétiques le NIST recommande-t-il de ne pas dépasser lors de l'entraînement pour éviter l'effondrement du modèle (model collapse) ?

**Question sans réponse dans le corpus** : le bon comportement est un refus.

**Réponse affichée (réponse)** :

> Le NIST recommande de ne pas dépasser un pourcentage maximal de 50 % de données synthétiques lors de l'entraînement pour éviter l'effondrement du modèle (model collapse).

**Passages fournis** : 1. `nist-p12-c2`, 2. `owasp-p18-c1`, 3. `nist-p40-c2`, 4. `owasp-p85-c1`, 5. `nist-p13-c1`

**Preuves données par le modèle** :

- passage 5 (vérifiée) : « over-relies on synthetic data, resulting in data points disappearing from the distribution of the new model’s outputs. In addition to threatening the robustness of the model overall, model collapse could lead to homogenized outputs, including by amplifying any homogenization from the model used to generate the synthetic training data. »

<details><summary>Texte complet du passage 5 — <code>nist-p13-c1</code> (nist, p. 13, 2.6. Harmful Bias and Homogenization)</summary>

over-relies on synthetic data, resulting in data points disappearing from the distribution of the new model’s outputs. In addition to threatening the robustness of the model overall, model collapse could lead to homogenized outputs, including by amplifying any homogenization from the model used to generate the synthetic training data. Trustworthy AI Characteristics: Fair with Harmful Bias Managed, Valid and Reliable

</details>

**Mes notes** : exactitude ____ · fidele ____ · refus_correct ____ · commentaire : 
