<img src="./network.svg" width="100%" alt="Jayesh Nikam · Networks and distributed systems. Packets move through three network layers." />

नमस्कार! I’m Jayesh, a **Software Engineer II** working on network infrastructure. I write C for the data plane and use Java and Python to build and operate the services around it.

### What I’m building

**[Court Edge](https://github.com/jnikam1/court-edge)** puts live sports scores and prediction market prices on the same screen. One tricky bug came from two updates arriving in the wrong order.

<details>
<summary><b>Why keep a 26¢ quote when an 86¢ quote arrives next?</b></summary>

The 86¢ quote was ten minutes older. A slow response could overwrite the current price and make a loss look like a gain. Court Edge now compares timestamps before accepting an update.

<img src="./quotes.svg" width="100%" alt="Example showing that the 12:10 quote of 26 cents stays on screen when a 12:00 quote of 86 cents arrives later." />

[See the timestamp check](https://github.com/jnikam1/court-edge/blob/60980b8fbe184212cf1e980084c4ea8f04c5ab6d/assets/app.js#L333-L349) · [Read the regression test](https://github.com/jnikam1/court-edge/blob/60980b8fbe184212cf1e980084c4ea8f04c5ab6d/scripts/audit-checks.js#L69-L80)

</details>

**[Har Paisa](https://github.com/jnikam1/usd-rs-tracking)** compares how many rupees reach someone in India for the same dollar amount. If a provider leaves out the fee, the app [keeps that quote out of the rankings](https://github.com/jnikam1/usd-rs-tracking/blob/49327ee6dfae4e26756432889378395e4245d4df/tests/quotes.test.ts#L111-L115).

**[Advisory Board](https://github.com/jnikam1/advisory-board)** lets me pitch an idea to [six AI personas](https://github.com/jnikam1/advisory-board/blob/main/lib/board.ts) and compare what a CTO, a CFO and a skeptic would challenge.

---

[LinkedIn](https://www.linkedin.com/in/jayesh-nikam/) · [All repositories](https://github.com/jnikam1?tab=repositories) · [Banner source](https://github.com/jnikam1/jnikam1/blob/main/network.svg?plain=1) · He/him
