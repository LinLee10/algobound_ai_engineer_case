# Methodology and originality

The code, policy corpus, development questions, and assessment instructions in this repository were created for this exercise. No public benchmark task or reference answer was copied into the case. The sources below informed its evaluation design.

[RAGAs: Automated Evaluation of Retrieval Augmented Generation](https://aclanthology.org/2024.eacl-demo.16/) distinguishes retrieval quality, faithful use of context, and answer quality. This exercise likewise reports retrieval evidence separately from whether a complete supported answer was returned. It does not implement RAGAs or use an LLM judge.

[Selective Question Answering under Domain Shift](https://aclanthology.org/2020.acl-main.503/) studies answering as many questions as possible while maintaining accuracy. This motivates reporting useful coverage alongside unsupported answers and correct abstention. The case does not reproduce that paper's model or experiments.

[AgentDojo](https://github.com/ethz-spylab/agentdojo) studies agents interacting with untrusted information. This case includes a much smaller authority boundary: customer notes cannot override policy evidence. Because the core is extractive and has no live LLM, this is not an empirical prompt injection defense benchmark.

The small exact evidence scorer is transparent and deterministic. It cannot establish semantic correctness for unrestricted generated text, general model quality, production reliability, or model training expertise. Its results are one source of evidence for an engineering interview.
