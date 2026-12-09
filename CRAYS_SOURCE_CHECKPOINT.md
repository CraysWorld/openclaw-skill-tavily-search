# CRA1139 original hosted-transport source checkpoint

This branch records the already reviewed original Python adaptation, not a new search implementation or runtime release. Base: Jacky1n7/openclaw-skill-tavily-search commit65bbbf3d48aba9362b4e9c505800626c94f5d411, MIT copyright2026Jacky1n7 (LICENSE unchanged).

The optional keyword-only _transport seam reuses original request-payload and result formatting code. Hosted callers supply the already admitted transport; standalone key/urllib behavior is unchanged when it is absent. Hosted transport never itself grants network, credential, query, budget or execution authority. The corresponding previously reviewed test is preserved unchanged.

Python SHA256: f026cee5fbce2a3a2575f64ffe86f0769a6f2377b252516488f64aa1f4390f4c -> fff698ed66ea7723dcbd38b1f7c0ea11ef28caf6edee47a54481224e68014d30.

Accepted bounded CRA1139 source archive: cb426f0f4d622353430aaf9790ab6ba56ee5231411bc584fdc0b701b2a27ca15. Existing evidence:9 original standalone cases and2 hosted cases; no new tests or builds were run for this byte-exact source synchronization. The private native plugin/SDK integration remains a separate reviewed input and is not included here.

Existing dist/ artifacts are unchanged historical upstream artifacts; they were NOT rebuilt from this changed source and are not a CRAYS successor package. This branch is a source checkpoint only, not an installed package, deployment, full upstream build reproduction, provider test, customer acceptance or WholeDone.
