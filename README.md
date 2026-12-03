# The Universal Quantum Divergence Synchronization Dichotomy: Hurwitz–Dyson $\beta$-Kähler–Monge–Birkhoff Identities, Petz $f$-Divergences, Pure-State Power-Fidelity Thresholds, and Real-vs-Complex Separation

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Code & Lean 4 formalization under MIT; manuscript under CC-BY-4.0.

## Overview

We establish a sharp, universal nonconvex optimization dichotomy for synchronizing quantum states across isospectral orbits $\mathcal{O}_\lambda(\mathrm{U}_d(\mathbb{F})) \subset \mathcal{H}_d(\mathbb{F})$ over the three associative Hurwitz division algebras $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}, \mathbb{H}\}$ (Dyson indices $\beta \in \{1, 2, 4\}$) under **arbitrary quantum information divergences**—going far beyond Euclidean Hilbert–Schmidt inner products to encompass **all Petz quantum $f$-divergences**, **Umegaki / Jeffreys quantum relative entropy**, **all Petz–Rényi divergences ($\forall \alpha > 0$)**, **pure-state power fidelities**, **Bures–Wasserstein fidelity**, and **Quantum Jensen–Shannon divergence**:

1. **Theorem 1 (Master Hurwitz–Dyson $\beta$-Kähler–Monge–Birkhoff Identity & Universal Petz $f$-Divergence Benignness for $\beta \in \{2, 4\}$):**  
   For any $\beta \in \{1, 2, 4\}$, any isospectral orbit $\mathcal{O}_\lambda(\mathrm{U}_d(\mathbb{F}))$, and any spectral payoff $\Phi_M(\rho_1, \rho_2) = \sum_{i,q} M_{iq} P_{iq}$ ($P_{iq} = \|U_{iq}\|_{\mathbb{F}}^2$ doubly stochastic), the conformal second-variation trace under the canonical KKS tangent field $K_a(\rho) = \operatorname{sgn}(\lambda_i - \lambda_j)(V^\dagger H_a V)_{ij}$ satisfies the exact identity
   $$T_{M, \beta}^{\mathrm{KKS}}(\rho_1, \rho_2) = 4\beta \sum_{\substack{i < j,\, r < s \\ \lambda_i > \lambda_j,\, \lambda_r > \lambda_s}} \Delta_{ij; rs}(M)\, P_{is} P_{jr} \;+\; 4(\beta - 2) \sum_{\substack{i < j \\ \lambda_i > \lambda_j}} \sum_{k=1}^{d-1} \Delta_{ij;\, k, k+1}(M)\,\bigl\|(Q_k)_{ji}\bigr\|_{\mathbb{F}}^2,$$
   where $\Delta_{ij; rs}(M) := M_{ir} - M_{is} - M_{jr} + M_{js}$ is the Monge mixed difference and $Q_k := \sum_{r=1}^k \Pi_r(\rho_2)$ is the cumulative rank-$k$ spectral projector of $\rho_2$. For **every** Petz quantum $f$-divergence $D_\varphi(\rho_1\|\rho_2)$ with strictly convex $\varphi \in C^2((0,\infty))$ ($\varphi'' > 0$), $\Delta_{ij; rs}(-K_\varphi) = \int_{\lambda_j}^{\lambda_i}\!\int_{\lambda_s}^{\lambda_r} \frac{a}{b^2}\varphi''(a/b)\,da\,db > 0$ strictly! Hence both **complex quantum mechanics ($\beta = 2$, $\mathrm{SU}(d)$)** and **quaternionic quantum mechanics ($\beta = 4$, $\mathrm{Sp}(d)$)** are **universally benign** ($\mu_c = 0$, zero spurious local minima on every connected weighted graph, even for asymmetric/directed $D_\varphi(\rho_i\|\rho_j)$!).

2. **Theorem 2 (Exact Pure-State Hurwitz Power-Fidelity Threshold Law on $\mathbb{FP}^{d-1}$):**  
   For pure states $P_1, P_2 \in \mathbb{FP}^{d-1}$ ($\beta \in \{1, 2, 4\}$, $d \ge 2$) with fidelity $u = \operatorname{Tr}_{\mathbb{F}}(P_1 P_2) \in (0, 1)$ and any $C^2$ interaction $\phi(u)$,
   $$T_{\mathbb{FP}^{d-1}, \phi}^{\mathrm{KKS}}(u) = 4(1 - u)\Bigl[(\beta - 2u)\,\phi'(u) + 2u(1 - u)\,\phi''(u)\Bigr].$$
   For power fidelities $\phi(u) = u^p$, this yields $4p u^{p-1}(1-u)[(\beta + 2p - 2) - 2pu]$ and exact benignness thresholds:
   - **Complex $\mathbb{CP}^{d-1}$ ($\beta = 2$):** benign ($\mu_c = 0$) for **every $p > 0$** (including **Bures–Wasserstein $p = \frac{1}{2}$** despite strict concavity!), with exact critical threshold at log-fidelity $\phi(u) = \log u$ ($T \equiv 0$);
   - **Quaternionic $\mathbb{HP}^{d-1}$ ($\beta = 4$):** benign ($\mu_c = 0$) for **every $p > -1$**, including **log-fidelity $\log u$** ($T = 8(1-u)/u > 0$) and negative powers $-u^{-q}$ ($0 < q < 1$);
   - **Real $\mathbb{RP}^{d-1}$ ($\beta = 1$):** fails for **every $p > 0$** as $u \to 1^-$ (and is strictly negative everywhere on $(0, 1)$ for Bures $p = \frac{1}{2}$!).

3. **Theorem 3 (Mixed-State Qubit Bures–Wasserstein & Quantum Jensen–Shannon Universal Benignness):**  
   For mixed qubits ($d = 2$, arbitrary purity $r \in (0, 1]$), despite strict concavity in $\operatorname{Tr}(\rho_1\rho_2)$, both the Bures–Wasserstein root-fidelity $\sqrt{F(\rho_1, \rho_2)}$ and the Quantum Jensen–Shannon divergence $-D_{\mathrm{JS}}(\rho_1, \rho_2)$ satisfy strictly positive $S^2$ conformal traces, proving $\mu_c = 0$ universally across all connected weighted graphs.

4. **Theorem 4 (Universal Real-Rebit Obstruction Theorem: $\mu_c(\mathcal{O}_\lambda(\mathrm{SO}(d)), D_\varphi) \ge \frac{3}{5}$):**  
   In real quantum mechanics ($\beta = 1$, $\mathrm{SO}(d)$), for **every** $d \ge 2$, **every** non-scalar spectrum $\lambda$, and **every** strictly convex Petz $f$-divergence $D_\varphi$ ($\varphi'' > 0$), placing the $C_5[K_m]$ rotation in the top adjacent spectral plane $(1, p+1)$ yields strict Morse–Bott spurious local minima certified by exact $2 \times 2$ anti-periodic Fourier blocks over $\mathbb{Q}(\sqrt{5})[A, B, D]$, proving $\mu_c(\mathcal{O}_\lambda(\mathrm{SO}(d)), D_\varphi) \ge \frac{3}{5}$—establishing a sharp, observable optimization separation between complex ($\mu_c = 0$) and real ($\mu_c \ge \frac{3}{5}$) quantum theory.

## Four-Layer Verification Architecture

1. **Layer 1 — Standalone Zero-Mathlib Lean 4.36.0 (`lean/QuantumDivergenceSynchronization.lean`, `lean/AuditAxioms.lean`):** 25 constructive integer-ring lemmas compiled under `-DwarningAsError=true` with pure `[propext, Quot.sound]` (`0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`).
2. **Layer 2 — AST-Pure Zero-Float Exact SymPy Verifier (`scripts/verify_quantum_divergence_sync.py`, `tests/test_quantum_divergence_sync.py`):** Self-audited `ZERO_FLOAT_AST_CLEAN`, exact rational Cayley-transform matrices over $\mathbb{Q}$ and $\mathbb{Q}(i)$, exact Lie-algebraic derivatives (zero finite differences).
3. **Layer 3 — Complete Analytic Proofs (`paper/main.tex`):** Self-contained proofs of all four main theorems.
4. **Layer 4 — Segregated Exploratory Numerics (`scripts/exploratory_mixed_bures_jsd.py`, seed `20261203`):** Strictly separated probes for Open Problems on mixed-state $d \ge 3$ Bures–Uhlmann, Quantum Jensen–Shannon, and Sandwiched Rényi divergences.
