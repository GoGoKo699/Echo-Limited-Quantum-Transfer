# Thirty milestones for echo-limited transfer

The first ten steps connect a local port to a delayed link. The next twenty follow the argument from a single reflection to optimal control at a specified deadline. The split gives the two optimization proofs room to share a common physical picture. For the reading selections, see the [guide to Clerk et al.](README.md).

## Background and preliminaries

| ID | Central question | Understanding target and connection | Needs | Source |
|---|---|---|---|---|
| M01 | What travels between the nodes? | Track a normalized single-excitation envelope and interpret the integral of its squared magnitude as probability. | Start | [Appendix C.1](README.md) |
| M02 | How can a field both enter and leave a port? | Add the incident and emitted amplitudes before computing output power. Explain how interference permits cancellation. | M01 | [Appendix E.2](README.md) |
| M03 | Which decay rate is capped? | Derive amplitude decay at half the population rate and identify the factor of two in a lifetime. | M02 | [One port](README.md#translate-one-port) |
| M04 | Why does a single excitation describe a qubit? | Use preservation of the vacuum and linearity to carry coherence with a reference. | M01 | [Dynamics](../science/model.md#dynamics-and-units) |
| M05 | What is the correct clock? | Convert lab time to dimensionless time using the common rate cap and identify a one-way transit. | M03 | [Units](../science/model.md#dynamics-and-units) |
| M06 | How much energy is in a port? | Subtract the outgoing flux from the incoming flux to obtain the population derivative. | M02, M03 | [Powers](../science/model.md#an-exact-description-by-powers) |
| M07 | Where is the missing energy? | Account for both traveling directions over the most recent flight to recover total probability. | M05, M06 | [Exposure](../science/model.md#time-spent-in-the-line) |
| M08 | Can an empty receiver absorb everything immediately? | Connect the absence of initial mode amplitude to reflection of the leading edge at bounded rate. | M02, M06 | [Port constraint](../science/model.md#an-exact-description-by-powers) |
| M09 | Why shift the receiver's clock? | Match each outgoing wave to its arrival and distinguish retarded populations from simultaneous ones. | M05, M07 | [Clocks](../science/model.md#retarded-clocks-and-closure) |
| M10 | What counts as perfect transfer? | Combine phase, unit receiver population, sender depletion and vacuum in both directions into one boundary condition. | M04, M07–M09 | [Closure](../science/model.md#retarded-clocks-and-closure) |

## Narrative and innovation

| ID | Central question | Understanding target and connection | Needs | Source |
|---|---|---|---|---|
| M11 | Why do three flights fall short? | Propagate the final zero backwards and compare it with the first possible return. Separate this inherited bound from the new problem. | M10 | [Prior result](../references/RELATED_WORK.md#deng) |
| M12 | Which phases matter for feasibility? | Derive the square-root power inequality and reconstruct a signed coupling that realizes the prescribed flux. | M06, M08 | [Realization](../science/model.md#an-exact-description-by-powers) |
| M13 | Can a port cross zero safely? | Use the amplitude regularity bound to justify reconstruction even when the formal quotient is undefined. | M12 | [Realization](../science/model.md#an-exact-description-by-powers) |
| M14 | Why can one assume symmetry? | Reverse the delay relations, exchange ports and average powers using convexity. Explain why averaging field amplitudes would change the problem. | M09, M12, M13 | [Reversal](../science/model.md#reversal-and-averaging) |
| M15 | Why does five flights define a regime? | Locate the disjoint windows for launching and receiving an echo, including the touching case. | M11, M14 | [Timeline](../science/speed.md#why-two-ends-matter) |
| M16 | How much must the receiver have stored already? | Integrate its fastest allowed exponential growth backwards from the midpoint to a required seed population. | M15 | [Midpoint](../science/speed.md#why-two-ends-matter) |
| M17 | Why fold the first interval? | Identify the shared return power at two different retarded times. Use it to couple the early and late receiver constraints. | M14–M16 | [Folding](../science/speed.md#bounding-both-halves-of-the-first-interval) |
| M18 | How is the early field generated? | Integrate the receiver amplitude backwards from zero and use the result to construct the early forward field. | M17 | [First interval](../science/pulses.md#first-interval) |
| M19 | When should the receiver ease off? | Relate the switch to the sign of the weight multiplying its constraint. Explain why keeping both rates maximal can cost time. | M17, M18 | [Weights](../science/speed.md#a-weighted-bound-that-the-pulse-attains) |
| M20 | How does the bound remove the unknown populations? | Differentiate the weighted difference and track the two cancellations and the sign of each remaining term. | M17, M19 | [Certificate](../science/speed.md#a-weighted-bound-that-the-pulse-attains) |
| M21 | Why does the apparent singularity disappear? | Compare the linear zero of the trial amplitude with the quadratic zero of a competitor's population. | M13, M20 | [Endpoint](../science/speed.md#a-weighted-bound-that-the-pulse-attains) |
| M22 | What makes the bound sharp? | Check equality in each active constraint and join the edge to the middle and the time-reversed final interval. | M16, M18–M21 | [Joining](../science/pulses.md#middle-and-final-intervals) |
| M23 | Where does the threshold come from? | Invert the strictly decreasing deadline relation and evaluate it at a vanishing middle interval. | M22 | [Threshold](../science/speed.md#inversion-and-threshold) |
| M24 | How large is the last delay at strong coupling? | Convert a small initial amplitude to population before using exponential growth. Recover the half exponent and leading constant. | M16, M23 | [Asymptotics](../science/speed.md#large-rates) |
| M25 | How much does an echo cost? | Show that every reflected unit adds two traversals and recover the integrated occupation from returned energy. | M07, M15 | [Occupation](../science/model.md#time-spent-in-the-line) |
| M26 | What shape minimizes reflection with spare sender capacity? | Symmetrize the growth kernel, find the equality case of Cauchy–Schwarz and check its terminal cap. | M16, M25 | [Closed form](../science/residence.md#a-closed-form-when-the-emitter-has-spare-capacity) |
| M27 | What happens when that shape exceeds the cap? | Assemble the rising, saturated and reduced-rate pieces. Identify the role of the price on reflected energy. | M18, M19, M26 | [Three pieces](../science/residence.md#compute-the-pulse) |
| M28 | How is a fixed deadline selected? | Separate the scalar join condition from the target ratio. Understand why longer windows need a positive starting price. | M23, M27 | [Longer windows](../science/longer.md) |
| M29 | How can every competing pulse be bounded? | Apply the weighted inequality with the correct receiver fraction on the rising piece, then restore unit initial energy. | M20, M21, M27, M28 | [Minimum](../science/residence.md#a-bound-for-every-competing-pulse) |
| M30 | What can a network designer infer? | Given a flight time and peak rate, decide feasibility, reconstruct a pulse, calculate exposure and identify what changes with loss, finite bandwidth or multiple returns. | M22–M29 | [Example](../science/pulses.md#the-five-flight-example) · [Checks](../verification/README.md) |

For a final self-check, use a rate times flight time of one. Explain why a deadline of 3.7 flights fails, why four works, and how a fifth flight reduces the required return. Check the values with the [deadline solver](../verification/README.md#try-a-deadline).
